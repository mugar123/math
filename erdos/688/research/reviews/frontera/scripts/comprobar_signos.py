"""Confirma con dos mutaciones puntuales que el juego detecta signos incorrectos."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys

source = Path(__file__).resolve().parents[3] / "packets" / "precios" / "verificar.py"
text = source.read_text()
for which, term in [("G", "G[j] *= 1+delta*"), ("F", "F[t] *= 1+delta*")]:
    if text.count(term) != 1:
        raise SystemExit("No se reconoce la actualización " + which)
    with TemporaryDirectory() as work:
        script = Path(work) / "control.py"
        script.write_text(text.replace(term, term.replace("+", "-")))
        test = subprocess.run([sys.executable, "-I", "-O", script], timeout=10,
                              text=True, capture_output=True, cwd=work)
        if test.returncode != 10 or "VIOLATION: potencial" not in test.stdout:
            raise SystemExit("No se detectó el signo en " + which)
        print(which, test.returncode, test.stdout.strip())
print("CONTROL_SIGNOS_OK")
