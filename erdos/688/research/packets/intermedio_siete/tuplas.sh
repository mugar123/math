#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(mktemp -d)
trap 'rm -f "$d/tuplas" "$d/log" && rmdir "$d"' EXIT
g++ -std=c++17 -O3 -Wextra -Wall -Werror tuplas.cpp -o "$d/tuplas"
xz -dc precios.xz | "$d/tuplas" > "$d/log"
tail -1 "$d/log"
python3 -B verificar.py --tuplas "$d/log"
