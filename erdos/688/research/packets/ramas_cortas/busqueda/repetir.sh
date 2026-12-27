#!/usr/bin/env bash
# No modifica las pruebas guardadas.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
src=$(cd "$(dirname "$0")" && pwd)
d=$(mktemp -d)
printf 'Directorio de candidatos %s\n' "$d"
cd "$d"
g++ -std=c++17 -O3 -march=native -Wall "$src/../../tabla_fija/busqueda/dual.cpp" -o dual
python3 "$src/tree.py" 599,600 601,606 607,612 613,616 617,618 619,630
python3 "$src/emitir.py"
cp "$src/../verificar.py" .
python3 verificar.py --detalle
cmp datos.json.xz "$src/../datos.json.xz"
printf 'REPRODUCIDO\n'
