#!/usr/bin/env bash
# La regeneración es opcional, un directorio temporal conserva los resultados.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
src=$(cd "$(dirname "$0")" && pwd)
base="$src/../../arbol_grande/busqueda"
first="$src/../../tabla_fija/busqueda"
d=$(mktemp -d)
echo "Directorio temporal $d"
cd "$d"
python3 "$src/adaptar.py" "$base/generar.py" > reproducir.py
g++ -std=c++17 -O3 -march=native -Wall -Wextra -pedantic "$base/precios.cpp" -o precios
g++ -std=c++17 -O3 -march=native -Wall "$first/local.cpp" -o local
python3 - <<'PY'
from pathlib import Path
import json,subprocess
covers=[]
for b in (690,700,708,718,726,732,738):
    n,q,*res=map(int,subprocess.check_output(["./local",str(b),"5","200","100000","42"]).split())
    covers.append(dict(n=n,q=q,residuos=res))
Path("cinco.json").write_text(json.dumps(covers,separators=(",",":"))+"\n")
PY
cmp cinco.json "$src/../cinco.json"
python3 reproducir.py
cmp 734.json "$src/../734.json"
cmp precios.xz "$src/../precios.xz"
printf 'REPRODUCIDO\n'
