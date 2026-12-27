#!/usr/bin/env bash
# Run from any directory. The referee checker uses the Python standard library.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p outputs/scratch
python3 -B review/referee-1-check.py > outputs/scratch/referee-1.txt
diff -u outputs/referee-1.txt outputs/scratch/referee-1.txt
python3 -B experiments/cyclic.py > outputs/scratch/cyclic.txt
diff -u outputs/cyclic.txt outputs/scratch/cyclic.txt
python3 -B experiments/crosses.py > outputs/scratch/crosses.txt
head -n 4 outputs/scratch/crosses.txt | diff -u <(head -n 4 outputs/crosses.txt) -
echo 'All exact checks passed. The floating-point spectrum is in outputs/scratch/crosses.txt.'
