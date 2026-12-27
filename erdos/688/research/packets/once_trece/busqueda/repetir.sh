#!/usr/bin/env bash
# El cotejo usa un directorio temporal independiente.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
src=$(cd "$(dirname "$0")" && pwd)
d=$(mktemp -d)
printf 'Directorio de candidatos %s\n' "$d"
cd "$d"
python3 "$src/adaptar.py" >adaptado.cpp
g++ -std=c++17 -O3 -march=native -Wall adaptado.cpp -o dual
python3 "$src/buscar.py" 13,1789,1870,17 13,1871,1970,17 13,1971,2038,17 13,2039,2128,19 13,2129,2190,19 13,2191,2238,19 13,2239,2280,19 13,2281,2310,19 13,2311,2340,19 13,2341,2360,19
mkdir redo
(
 cd redo
 cp ../dual .
 python3 "$src/rapido.py" 11,953,1008,13,35 11,1009,1062,13,18 11,1063,1116,17,65 11,1117,1180,17,76 11,1181,1228,17,60 11,1229,1258,17,18 11,1259,1276,17,12 11,1277,1282,17,8 11,1283,1290,17,5
 python3 "$src/rapido.py" 13,2361,2380,19,23 13,2381,2398,19,13 13,2399,2410,19,9
)
python3 "$src/mezcla.py" 11,1321,17 13,2477,19
python3 "$src/reunir.py"
cp "$src/../verificar.py" .
python3 verificar.py --detalle
cmp datos.json.xz "$src/../datos.json.xz"
printf 'REPRODUCIDO\n'
