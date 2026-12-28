"""Ejecuta los siete controles de la sesión y exige que detecten su alteración."""
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent
CASES = (
    "a/control.py", "a/control_d.py", "b/control.py", "b/lectura_c/control.py",
    "c/control.py", "c/lectura_b/control.py", "d/control.py",
)


def test_one(name, negative, optimize):
    expected = (10, "VIOLATION") if negative else (0, "CONTROL_OK")
    command = [sys.executable, "-I", "-B"]
    if optimize:
        command.append("-O")
    command.append(str(BASE / name))
    if negative:
        command.append("--self-test")
    result = subprocess.run(command, cwd=BASE, capture_output=True, timeout=180, text=True)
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
