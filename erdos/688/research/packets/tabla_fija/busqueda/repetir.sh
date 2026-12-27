#!/usr/bin/env bash
# Solo regenera candidatos en un directorio temporal y compara. No altera los datos.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
src=$(cd "$(dirname "$0")" && pwd)
d=$(mktemp -d)
printf 'Directorio de candidatos %s\n' "$d"
cd "$d"
mkdir -p origin pos early
g++ -std=c++17 -O3 -march=native -Wall "$src/local.cpp" -o local
g++ -std=c++17 -O3 -march=native -Wall "$src/dual.cpp" -o dual
./local 240 5 400 110000 42 140 41 >origin/p240
./local 250 5 400 110000 42 120 41 >origin/p250
for n in 256 262 268 270 276 280 282 292; do
  ./local "$n" 5 240 110000 42 >"origin/p$n"
done
for n in $(python3 -c 'from math import isqrt; print(*(r-1 for r in range(307,690) if all(r%d for d in range(2,isqrt(r)+1))))'); do
  ./local "$n" 5 200 100000 42 >"pos/p$n"
done
(cd early && python3 "$src/lp.py" 11 292)
python3 "$src/lp.py" 293 448
python3 "$src/lp2.py" 449 520
python3 "$src/gradiente.py"
PYTHONPATH="$src" python3 - <<'PY'
from gradiente import anchors,proc,store
t=anchors(593,598,13,3,steps=34,target=.45,trace=True)
if not t: raise ValueError(593)
store('nogo3',593,t)
proc.stdin.close()
proc.wait()
PY
python3 "$src/mezcla.py"
python3 "$src/reunir.py"
cp "$src/../verificar.py" .
python3 verificar.py --detalle
for name in coberturas exclusiones barrera; do
  cmp "$name.json" "$src/../$name.json"
done
printf 'REPRODUCIDO\n'
