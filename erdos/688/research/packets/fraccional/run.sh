#!/bin/bash
# Desde la carpeta del certificado. Ejemplo: bash run.sh b107repite genera.py 3840 2 3
set -eu
export SWARM_TOOLS=/workspace/mining-science-erdos-swarm/tools
export JOBS_ROOT="$PWD/.jobs"
job=$1
shift
TMPDIR="$PWD" g++ -std=c++17 -O3 -march=native -shared -fPIC precio.cpp -o precio.so
python3 "$SWARM_TOOLS/jobs.py" submit "$job" --cpus 1 --mem 6G --wall 1800 -- python3 -u "$@"
python3 "$SWARM_TOOLS/jobs.py" wait "$job" --every 5 --timeout 1810
