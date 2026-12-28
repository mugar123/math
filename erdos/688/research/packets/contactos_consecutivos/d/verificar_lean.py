"""Reproducir aisladamente el bloque de Lean del informe D desde la raíz del #688."""
import hashlib
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path.cwd()
CODE = Path(__file__).with_name("lean.md")
SHA = "0f81ea087d9ff2c99605d9f4c77dc9164d99ca3fec3bfb3eb8dc705202ef0b7c"
MODULE = "ContactTest"
NAMES = ["Erdos688.Contact." + s for s in (
    "point", "square_sum", "unmarked_bound", "signed_loss", "center_bound",
    "jump_identity", "link_point", "chain_bound", "sum_unmarked", "lift_bound",
)]
AUDIT = ROOT / "tools/verification/lean/GateAudit.lean"


def check(ok, err):
    if not ok:
        raise SystemExit(err)


def run(args, cwd=ROOT, env=None):
    p = subprocess.run(args, cwd=cwd, env=env, text=True, capture_output=True, timeout=360)
    if p.returncode:
        raise SystemExit(p.stdout + p.stderr)
    return p.stdout + p.stderr


def verify():
    text = CODE.read_text(encoding="utf-8")
    check(text.count("~~~lean\n") == 1, "Bloque no único")
    b = text.split("~~~lean\n")[1].split("~~~")[0].encode("utf-8")
    check(hashlib.sha256(b).hexdigest() == SHA, "Revisar el código Lean")
    check(AUDIT.is_file(), "Ejecutar desde la raíz del proyecto 688")
    prefix = Path(run(["lake", "env", "lean", "--print-prefix"]).strip()) / "bin"
    lean = prefix / "lean"
    chk = prefix / "leanchecker"
    version = run([lean, "--version"])
    check("version 4.36.0," in version, "Usar el compilador fijado en lean-toolchain")
    paths = run(["lake", "env", "printenv", "LEAN_PATH"]).strip()
    print("Lean 4.36.0", MODULE, SHA, flush=True)
    with tempfile.TemporaryDirectory(prefix="sesion-688-") as temp:
        (Path(temp) / (MODULE + ".lean")).write_bytes(b)
        paths = temp + os.pathsep + paths
        env = dict(os.environ, LEAN_PATH=paths)
        out = run([lean, "-DwarningAsError=true", "-o", MODULE + ".olean",
                   MODULE + ".lean"], temp, env)
        for t in NAMES:
            check("'" + t + "' depends on axioms:" in out, t)
        check("sorry" not in out, "Prueba incompleta")
        replay = run([chk, "-v", MODULE], temp, env)
        check(("replaying " + MODULE) in replay.splitlines(), "Falta reproducción")
        print("Reproducción del núcleo OK", flush=True)
        plain = dict(os.environ)
        plain.pop("LEAN_PATH", None)
        out = run([lean, "--run", AUDIT, "--nonce", "b379", "--path", paths,
                   "--modules", MODULE, "--theorems", ",".join(NAMES)], temp, plain)
        rows = [line.split("\t")[1:] for line in out.splitlines() if line.startswith("b379\t")]
        for t in NAMES:
            check(["KIND", t, "theorem"] in rows, t)
            ax = [row[2] for row in rows if row[:2] == ["AXIOMS", t]]
            check(len(ax) == 1 and set(ax[0].split(",")) <=
                  {"propext", "Classical.choice", "Quot.sound"}, t + " axiomas")
            print(t, "OK", ",".join(sorted(ax[0].split(","))))
    print("CONTROL_OK", len(NAMES), "teoremas. Sin comprobación automática de fidelidad al enunciado.")


if __name__ == "__main__":
    verify()
