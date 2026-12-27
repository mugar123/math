"""Reproduce the full Mining Science check with one official leanchecker process per module.

In Lean 4.36 the batch mode crashes with SIGSEGV on e.g. Overlap Blueprint.
Every target is mandatory. Builds, pins, source rules and the out-of-process
axiom check come from the pinned unmodified toolkit. No cached replay results.
"""
from pathlib import Path
import hashlib
import os
import sys
import time

root = Path(__file__).resolve().parents[2] / "tools" / "verification"
digest = hashlib.sha256((root / "lean_gate.py").read_bytes()).hexdigest()
if digest != "b8b0ae182322271b1455371ee8a2f9807de5b766e001cc236442be9a63272e3e":
    raise SystemExit("Revisar la versión del comprobador antes de ejecutar la adaptación.")
sys.path.insert(0, str(root))
import lean_gate as gate

original = gate.run
verified = []


def separate_processes(cmd, cwd, timeout, env=None):
    if Path(cmd[0]).name != "leanchecker":
        return original(cmd, cwd, timeout, env=env)
    wanted = list(cmd[1:])
    if not wanted or len(set(wanted)) != len(wanted):
        raise SystemExit("Lista vacía o con duplicados.")
    expected = {p.stem for p in Path(cwd).glob("*.lean")}
    expected.update(".".join(p.relative_to(cwd).with_suffix("").parts)
                    for p in (Path(cwd)/"concentracion").rglob("*.lean"))
    if set(wanted) != expected:
        raise SystemExit("Revisar cobertura de módulos " + repr(sorted(set(wanted)^expected)))
    until = time.monotonic() + timeout
    for name in wanted:
        left = int(until-time.monotonic())
        if left <= 0:
            return 124, "Límite de tiempo agotado"
        rc, log = original([cmd[0], "-v", name], cwd, left, env=env)
        if rc != 0 or f"replaying {name}" not in log.splitlines():
            return rc or 1, f"leanchecker {name} exit={rc}\n" + log[-2000:]
        verified.append(name)
        print(f"leanchecker {name} OK ({len(verified)}/{len(wanted)})", flush=True)
    if verified != wanted:
        raise SystemExit("Faltan módulos por verificar.")
    return 0, "Verificación individual de todos los módulos completada."


if __name__ == "__main__":
    print("Adaptación local de Mining Science 8eedcf0. Un proceso de leanchecker por módulo.", flush=True)
    if "--no-build" in sys.argv or "--accept-flagged" in sys.argv:
        raise SystemExit("Se necesita el control completo sin excepciones.")
    gate.run = separate_processes
    status = gate.main()
    if not verified:
        raise SystemExit(status or 1)
    raise SystemExit(status)
