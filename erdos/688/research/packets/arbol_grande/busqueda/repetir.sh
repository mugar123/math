#!/usr/bin/env bash
# Regenera las dos búsquedas de B-312 en un directorio temporal.
# Las coberturas del 5 usan B-307. La del 7 se coteja con la fuente B-306.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
src=$(cd "$(dirname "$0")" && pwd)
base="$src/../../tabla_fija/busqueda"
d=$(mktemp -d)
printf 'Directorio temporal %s\n' "$d"
cd "$d"
g++ -std=c++17 -O3 -march=native -Wall -Wextra -pedantic "$src/precios.cpp" -o precios
g++ -std=c++17 -O3 -march=native -Wall "$base/local.cpp" -o local
PYTHONPATH="$base" python3 - "$src" <<'PY'
from pathlib import Path
from mezcla import mixture
import json
import subprocess
import sys

packet = Path(sys.argv[1]).parent
covers = []
for r in (640, 642, 646, 652, 658, 660, 672, 676, 682, 690, 700, 708, 718, 726, 732, 738):
    text = subprocess.check_output(["./local", str(r), "5", "200", "100000", "312"])
    n, q, *A = map(int, text.split())
    covers.append(dict(n=n, q=q, residuos=A))
source = packet.parent / "testigos_siete" / "testigos.json"
if not source.exists():
    print("B-306 no está en esta copia. Se conserva el testigo de 733 entregado.")
    source = packet / "coberturas.json"
rows = json.loads(source.read_bytes())
record, = [t for t in rows if t["q"] == 7 and t["n"] == 733]
covers.append(dict(n=733, q=7, residuos=record["residuos"]))
mixes = [mixture(n, center, k) for n, k, center in ((719, 103, 373), (727, 97, 364))]
for name, data in [("coberturas.json", covers), ("mezclas.json", mixes)]:
    Path(name).write_text(json.dumps(data, separators=(",", ":")) + "\n")
PY
cmp coberturas.json "$src/../coberturas.json"
cmp mezclas.json "$src/../mezclas.json"
python3 "$src/generar.py"
cmp precios.xz "$src/../precios.xz"
cp "$src/../verificar.py" .
python3 verificar.py --completo --detalle
printf 'REPRODUCIDO\n'
