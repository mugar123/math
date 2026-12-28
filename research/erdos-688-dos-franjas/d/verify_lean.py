"""Replay the independent Lean 4.36 candidate without modifying a lakefile."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[2] / "erdos/688"
MODULES = ("HalfEnergy", "Transfer")
PREFIX = "Erdos688.HalfEnergy."
REQUIRED = {"HalfEnergy": {"stability", "local_energy", "budget", "exp_split", "move"},
            "Transfer": {"boundary", "scaled_bound", "increment_nonneg", "increment"}}
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def execute(cmd, directory, env=None):
    p = subprocess.run(cmd, cwd=directory, env=env, text=True, timeout=420,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    require(p.returncode == 0, p.stdout)
    return p.stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=PROJECT,
                        help="Existing 688 project with matching manifest and mathlib")
    args = parser.parse_args()
    base = args.project.resolve()
    for name in ("lean-toolchain", "lakefile.toml", "lake-manifest.json"):
        require((base / name).read_bytes() == (PROJECT / name).read_bytes(), "Version " + name)
    audit = PROJECT / "tools/verification/lean/GateAudit.lean"
    for module in MODULES:
        verify_module(module, base, audit)


def verify_module(module, base, audit):
    src = HERE / (module + ".lean")
    source = src.read_text()
    names = re.findall(r"^theorem (\w+)", source, re.M)
    require(REQUIRED[module].issubset(names) and len(names) == len(set(names)), "Theorems")
    names = [PREFIX + name for name in names]
    clean = dict(os.environ)
    clean.pop("LEAN_PATH", None)
    root = Path(execute(["lake", "env", "lean", "--print-prefix"], base, clean).strip())
    lean = root / "bin/lean"
    checker = root / "bin/leanchecker"
    version = execute([lean, "--version"], base, clean)
    require("version 4.36.0," in version, version)
    print("Lean 4.36.0", module, hashlib.sha256(src.read_bytes()).hexdigest(), flush=True)
    envpath = execute(["lake", "env", "printenv", "LEAN_PATH"], base, clean).strip()
    envpath = os.pathsep.join(str((base / p).resolve()) for p in envpath.split(os.pathsep) if p)
    with tempfile.TemporaryDirectory(prefix="half-energy-") as target:
        shutil.copyfile(src, Path(target) / src.name)
        paths = target + os.pathsep + envpath
        env = dict(clean, LEAN_PATH=paths)
        execute([lean, "-DwarningAsError=true", "-o", module + ".olean", src.name], target, env)
        out = execute([checker, "-v", module], target, env)
        require(("replaying " + module) in out.splitlines(), "No replay")
        report = execute([lean, "--run", audit, "--nonce", "halves", "--path", paths,
                          "--modules", module, "--theorems", ",".join(names)], target, clean)
        rows = [s.split("\t")[1:] for s in report.splitlines() if s.startswith("halves\t")]
        for name in names:
            require(["KIND", name, "theorem"] in rows, "Missing " + name)
            axioms = [row[2] for row in rows if row[:2] == ["AXIOMS", name]]
            require(len(axioms) == 1 and set(filter(None, axioms[0].split(","))) <= ALLOWED,
                    "Unexpected axioms " + name)
            print(name, "OK", axioms[0])
    print("CONTROL_OK", len(names), "theorems. Kernel replay and axiom audit.")


if __name__ == "__main__":
    main()
