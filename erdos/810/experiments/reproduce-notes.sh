#!/usr/bin/env bash
# Checks cited in the technical notes following the original paper.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p outputs/scratch
python3 -B review/blocks-check.py > outputs/scratch/blocks-review.txt
diff -u outputs/blocks-review.txt outputs/scratch/blocks-review.txt
python3 -B review/octahedra-check.py > outputs/scratch/octahedra-review.txt
diff -u outputs/octahedra-review.txt outputs/scratch/octahedra-review.txt
python3 -B review/unbalanced-check.py > outputs/scratch/unbalanced-review.txt
diff -u outputs/unbalanced-review.txt outputs/scratch/unbalanced-review.txt
python3 -B review/swap-lists-check.py > outputs/scratch/swap-lists-review.txt
diff -u outputs/swap-lists-review.txt outputs/scratch/swap-lists-review.txt
for program in block_iteration commutators dual_neighbours metric_lifts orientations pivots swap_entropy swap_lists tensor_rank tournament_spectrum unbalanced_octahedra
do
    log="${program//_/-}.txt"
    python3 -B "experiments/$program.py" > "outputs/scratch/$log"
    diff -u "outputs/$log" "outputs/scratch/$log"
done
python3 -B experiments/check_tournament.py
echo 'The outputs of the technical note checks agree with the archived runs.'
