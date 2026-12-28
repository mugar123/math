"""Ejecuta los seis controles de la sesión y exige que detecten su alteración."""
import hashlib
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent
CASES = (
    "b/revision_c.md", "c/revision_b.md",
    "a/control.py", "b/control.py", "c/control.py", "d/control.py",
)


def test_one(name, negative, optimize):
    expected = (10, "VIOLATION") if negative else (0, "CONTROL_OK")
    command = [sys.executable, "-I", "-B"]
    if optimize:
        command.append("-O")
    block = None
    if name.endswith(".md"):
        expected_sha = {
            "b/revision_c.md": "a71dc48b0a1a6e644e9f6db588367b790c7cf2dd7c64de9c37c7590e645ba15d",
            "c/revision_b.md": "fe527ff7faa1b4c4625816c6e6c310eeaf75e37569883d95665f4c44c025d67b",
        }
        raw = (BASE / name).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected_sha[name]:
            raise SystemExit("Revisar el programa en " + name)
        block = raw.decode("utf-8").split("~~~python\n")[1].split("~~~")[0]
        command.append("-")
    else:
        command.append(str(BASE / name))
    if negative:
        command.append("--self-test")
    result = subprocess.run(command, input=block, cwd=BASE, capture_output=True, timeout=180, text=True)
    if (result.returncode != expected[0] or not result.stdout.startswith(expected[1])
            or result.stderr):
        raise SystemExit(f"Fallo de {name} ({result.returncode})\n{result.stdout}{result.stderr}")
    return result.stdout.strip()


def main():
    for name in CASES:
        for negative in (False, True):
            output = test_one(name, negative, False)
            if output != test_one(name, negative, True):
                raise SystemExit(f"Diferencia con -O en {name}")
            print(name, "alterado" if negative else "normal", output, flush=True)
    print("CONTROL_OK", len(CASES), "programas con y sin -O y con sus controles negativos")


if __name__ == "__main__":
    main()
