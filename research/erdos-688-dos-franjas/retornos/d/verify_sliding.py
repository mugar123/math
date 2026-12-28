"""Check both the sliding-window proof and the imported tree proof in isolation."""
import argparse
import hashlib
import importlib.util
import os
from pathlib import Path
import re
import shutil
import tempfile


HERE = Path(__file__).resolve().parent
PARENT = HERE.parents[1] / "d"
SPEC = importlib.util.spec_from_file_location("tree_checker", PARENT / "verify_lean.py")
tree = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tree)
require, execute = tree.require, tree.execute
EXPECTED = {"phi_nonneg", "two", "crop", "step", "all_starts", "quadratic",
            "single", "criterion", "mean_length", "subscales"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=tree.PROJECT)
    base = parser.parse_args().project.resolve()
    for name in ("lean-toolchain", "lakefile.toml", "lake-manifest.json"):
        require((base / name).read_bytes() == (tree.PROJECT / name).read_bytes(), name)
    audit = tree.PROJECT / "tools/verification/lean/GateAudit.lean"
    clean = dict(os.environ)
    clean.pop("LEAN_PATH", None)
    root = Path(execute(["lake", "env", "lean", "--print-prefix"], base, clean).strip())
    lean, checker = root / "bin/lean", root / "bin/leanchecker"
    version = execute([lean, "--version"], base, clean)
    require("version 4.36.0," in version, version)
    envpath = execute(["lake", "env", "printenv", "LEAN_PATH"], base, clean).strip()
    with tempfile.TemporaryDirectory(prefix="sliding-") as target:
        deps = [str((base / p).resolve()) for p in envpath.split(os.pathsep) if p]
        paths = os.pathsep.join([target] + deps)
        env = dict(clean, LEAN_PATH=paths)
        for src in (PARENT / "HalfEnergy.lean", HERE / "Sliding.lean"):
            module = src.stem
            print(module, hashlib.sha256(src.read_bytes()).hexdigest(), flush=True)
            shutil.copyfile(src, Path(target) / src.name)
            execute([lean, "-DwarningAsError=true", "-o", module + ".olean", src.name],
                    target, env)
            out = execute([checker, "-v", module], target, env)
            require(("replaying " + module) in out.splitlines(), "No replay " + module)
        names = re.findall(r"^theorem (\w+)", (HERE / "Sliding.lean").read_text(), re.M)
        require(EXPECTED == set(names) and len(names) == len(EXPECTED), "Theorems")
        names = [tree.PREFIX + "Sliding." + n for n in names]
        report = execute([lean, "--run", audit, "--nonce", "sliding", "--path", paths,
                          "--modules", "Sliding", "--theorems", ",".join(names)], target, clean)
        rows = [s.split("\t")[1:] for s in report.splitlines() if s.startswith("sliding\t")]
        for name in names:
            require(["KIND", name, "theorem"] in rows, "Missing " + name)
            axioms = [row[2] for row in rows if row[:2] == ["AXIOMS", name]]
            require(len(axioms) == 1 and set(filter(None, axioms[0].split(","))) <= tree.ALLOWED,
                    "Unexpected axioms " + name)
            print(name, "OK", axioms[0])
        print("CONTROL_OK", len(names), "theorems. Kernel replay and axiom audit.")


if __name__ == "__main__":
    main()
