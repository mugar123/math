"""Reproduce las siete mezclas adicionales de la frontera y compara sus bytes."""
import json
import os
from pathlib import Path
import sys

for env in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[env] = "1"
sys.dont_write_bytecode = True
packet = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(packet), str(packet.parent / "tabla_fija" / "busqueda")]
from verificar import frontier_cases
from mezcla import mixture


if __name__ == "__main__":
    # El primero de los ocho casos ya está en mezclas.json y en repetir.sh.
    rows = [mixture(n, a, k) for n, k, a in frontier_cases()[1:]]
    data = (json.dumps(rows, separators=(",", ":")) + "\n").encode()
    if data != (packet / "fases.json").read_bytes():
        raise ValueError("diferencia al reproducir las mezclas de la frontera")
    print("REPRODUCIDO", "fases.json")
