#!/usr/bin/env bash
# Regeneración opcional del bloque final sin modificar el paquete.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
src=$(cd "$(dirname "$0")" && pwd)
d=$(mktemp -d)
printf 'Directorio de candidatos %s\n' "$d"
cd "$d"
python3 "$src/adaptar.py" >adaptado.cpp
g++ -std=c++17 -O3 -march=native -Wall adaptado.cpp -o dual
python3 "$src/buscar.py" 13,2411,2477,23,104
python3 "$src/reunir.py"
cp "$src/../verificar.py" .
python3 verificar.py --detalle
cmp datos.json.xz "$src/../datos.json.xz"
printf 'REPRODUCIDO\n'
