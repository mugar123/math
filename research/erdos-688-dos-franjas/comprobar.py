"""Run the five standalone checks and the independent review checks."""
from pathlib import Path
import hashlib
import subprocess
import sys

BASE = Path(__file__).resolve().parent
CASES = ["a/control.py", "b/control.py", "c/control.py", "c/control_potencial.py", "d/control.py"]


def run(name, source=None, mutate=True):
    for negative in ([False, True] if mutate else [False]):
        outputs = []
        for optimized in (False, True):
            cmd = [sys.executable, "-B", "-I"]
            if optimized:
                cmd.append("-O")
            cmd.append("-" if source else str(BASE / name))
            if negative:
                cmd.append("--self-test")
            result = subprocess.run(cmd, input=source, cwd=BASE, capture_output=True,
                                    text=True, timeout=120)
            code, prefix = (10, "VIOLATION") if negative else (0, "CONTROL_OK")
            if result.returncode != code or result.stderr or not result.stdout.startswith(prefix):
                raise SystemExit(f"{name} ({result.returncode}) {result.stdout} {result.stderr}")
            outputs.append(result.stdout)
        if outputs[0] != outputs[1]:
            raise SystemExit(f"Mismatch under optimization in {name}")
        print(name, "mutación" if negative else "normal", outputs[0].strip(), flush=True)


def main():
    for name in CASES:
        run(name)
    source = (BASE / "c/revision_d.md").read_bytes()
    if hashlib.sha256(source).hexdigest() != "a74b702d775f488ef72d788f38fe1b68a08bf00780b3fbea0bfd8473422747e2":
        raise SystemExit("Revisar el contenido del dictamen de C")
    blocks = source.decode().split("```python\n")[1:]
    if len(blocks) != 2:
        raise SystemExit("Se esperaban dos contrastes")
    for idx, part in enumerate(blocks):
        run(f"c/revision_d.md {idx+1}", part.split("```")[0], mutate=(idx == 0))
    poly = (BASE / "b/potencial.md").read_bytes()
    if hashlib.sha256(poly).hexdigest() != "20f23cab537ecc0083a8f183c4d905122d8cd8104fac55f8dba2e69482dfa95b":
        raise SystemExit("Revisar el contenido del potencial de B")
    run("b/potencial.md", poly.decode().split("```python\n")[1].split("```")[0], False)
    review = (BASE / "c/revision_potencial_b.md").read_bytes()
    if hashlib.sha256(review).hexdigest() != "b66a393bf605d1504e683606131bc6203ab93d883aa754047e16431f5464090f":
        raise SystemExit("Revisar el contraste del potencial de B")
    run("c/revision_potencial_b.md", review.decode().split("```python\n")[1].split("```")[0], False)
    print("CONTROL_OK 9 programas, 2 modos, 6 mutaciones")


if __name__ == "__main__":
    main()
