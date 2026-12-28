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
python3 -B review/box-check.py > outputs/scratch/box-review.txt
diff -u outputs/box-review.txt outputs/scratch/box-review.txt
OPENBLAS_NUM_THREADS=1 python3 -B team/810/orquestador/verifica_descomposicion.py > outputs/scratch/descomposicion.out
diff -u team/810/orquestador/verifica_descomposicion.out outputs/scratch/descomposicion.out
python3 -B review/cycles-check.py > outputs/scratch/cycles-review.txt
diff -u outputs/cycles-review.txt outputs/scratch/cycles-review.txt
python3 -B review/gap-check.py > outputs/scratch/gap-review.txt
diff -u outputs/gap-review.txt outputs/scratch/gap-review.txt
OPENBLAS_NUM_THREADS=1 python3 -B review/product-check.py > outputs/scratch/product-review.txt
diff -u outputs/product-review.txt outputs/scratch/product-review.txt
OPENBLAS_NUM_THREADS=1 python3 -B experiments/product_sampling.py > outputs/scratch/product-sampling.txt
diff -u outputs/product-sampling.txt outputs/scratch/product-sampling.txt
python3 -B review/entropy-check.py > outputs/scratch/entropy-review.txt
diff -u outputs/entropy-review.txt outputs/scratch/entropy-review.txt
python3 -B review/marked-check.py > outputs/scratch/marked-review.txt
diff -u outputs/marked-review.txt outputs/scratch/marked-review.txt
OPENBLAS_NUM_THREADS=1 python3 -B review/bilinear-check.py > outputs/scratch/bilinear-review.txt
diff -u outputs/bilinear-review.txt outputs/scratch/bilinear-review.txt
OPENBLAS_NUM_THREADS=1 python3 -B review/defect-check.py > outputs/scratch/defect-review.txt
diff -u outputs/defect-review.txt outputs/scratch/defect-review.txt
OPENBLAS_NUM_THREADS=1 python3 -B review/simple-check.py > outputs/scratch/simple-review.txt
diff -u outputs/simple-review.txt outputs/scratch/simple-review.txt
python3 -B review/turns-check.py > outputs/scratch/turns-review.txt
diff -u outputs/turns-review.txt outputs/scratch/turns-review.txt
python3 -B review/five-check.py > outputs/scratch/five-review.txt
diff -u outputs/five-review.txt outputs/scratch/five-review.txt
python3 -B review/linear-check.py > outputs/scratch/linear-review.txt
diff -u outputs/linear-review.txt outputs/scratch/linear-review.txt
python3 -B review/layers-check.py > outputs/scratch/layers-review.txt
diff -u outputs/layers-review.txt outputs/scratch/layers-review.txt
python3 -B review/fields-check.py > outputs/scratch/fields-review.txt
diff -u outputs/fields-review.txt outputs/scratch/fields-review.txt
python3 -B review/two-swaps-check.py > outputs/scratch/two-swaps-review.txt
diff -u outputs/two-swaps-review.txt outputs/scratch/two-swaps-review.txt
python3 -B review/tiles-check.py > outputs/scratch/tiles-review.txt
diff -u outputs/tiles-review.txt outputs/scratch/tiles-review.txt
python3 -B review/projective-swaps-check.py > outputs/scratch/projective-swaps-review.txt
diff -u outputs/projective-swaps-review.txt outputs/scratch/projective-swaps-review.txt
python3 -B review/modes-check.py > outputs/scratch/modes-review.txt
diff -u outputs/modes-review.txt outputs/scratch/modes-review.txt
python3 -B review/returns-check.py > outputs/scratch/returns-review.txt
diff -u outputs/returns-review.txt outputs/scratch/returns-review.txt
python3 -B review/energy-check.py > outputs/scratch/energy-review.txt
diff -u outputs/energy-review.txt outputs/scratch/energy-review.txt
python3 -B review/conditional-check.py > outputs/scratch/conditional-review.txt
diff -u outputs/conditional-review.txt outputs/scratch/conditional-review.txt
python3 -B review/rotations-check.py > outputs/scratch/rotations-review.txt
diff -u outputs/rotations-review.txt outputs/scratch/rotations-review.txt
python3 -B review/lines-check.py > outputs/scratch/lines-review.txt
diff -u outputs/lines-review.txt outputs/scratch/lines-review.txt
python3 -B review/signs-check.py > outputs/scratch/signs-review.txt
diff -u outputs/signs-review.txt outputs/scratch/signs-review.txt
python3 -B review/extensions-check.py > outputs/scratch/extensions-review.txt
diff -u outputs/extensions-review.txt outputs/scratch/extensions-review.txt
python3 -B review/readings-check.py > outputs/scratch/readings-review.txt
diff -u outputs/readings-review.txt outputs/scratch/readings-review.txt
python3 -B review/dispersion-check.py > outputs/scratch/dispersion-review.txt
diff -u outputs/dispersion-review.txt outputs/scratch/dispersion-review.txt
python3 -B review/ternary-check.py > outputs/scratch/ternary-review.txt
diff -u outputs/ternary-review.txt outputs/scratch/ternary-review.txt
python3 -B review/potential-check.py > outputs/scratch/potential-review.txt
diff -u outputs/potential-review.txt outputs/scratch/potential-review.txt
python3 -B review/windows-check.py > outputs/scratch/windows-review.txt
diff -u outputs/windows-review.txt outputs/scratch/windows-review.txt
python3 -B review/clipping-check.py > outputs/scratch/clipping-review.txt
diff -u outputs/clipping-review.txt outputs/scratch/clipping-review.txt
python3 -B team/810/construccion/verifica_rectangulos.py > outputs/scratch/rectangulos.txt
diff -u team/810/construccion/verifica_rectangulos.txt outputs/scratch/rectangulos.txt
python3 -B review/variational-check.py > outputs/scratch/variational-review.txt
diff -u outputs/variational-review.txt outputs/scratch/variational-review.txt
for testname in energia_cocientes dispersion_colores lecturas entropia_triangular energia_hamming entropia_vecino bosque lateral dispersion intercambios prismas siete siete_completas rango_huecos retorno
do
    python3 -B "team/810/orquestador/verifica_$testname.py" > "outputs/scratch/$testname.out"
    diff -u "team/810/orquestador/verifica_$testname.out" "outputs/scratch/$testname.out"
done
for testname in expansion mixta lista fases_cubos diamantes inversiones torneos_equilibrados
do
    python3 -B "team/810/construccion/verifica_$testname.py" > "outputs/scratch/$testname.txt"
    diff -u "team/810/construccion/verifica_$testname.txt" "outputs/scratch/$testname.txt"
done
for testname in energia_ventanas simetria_ventanas acoplamiento_huecos cubos_de_fila defecto_hereditario desfase entropia_giros giros_completos giros_equilibrados giros_escasos mosaicos potencias_giros marcadas orientaciones_acotadas picos_singulares rango_por_productos tetraedros_orientados
do
    python3 -B "team/810/obstruccion/verifica_$testname.py" > "outputs/scratch/$testname.txt"
    diff -u "team/810/obstruccion/verificacion_$testname.txt" "outputs/scratch/$testname.txt"
done
for program in variational_bound clipped_frequencies color_potential ternary_words projective_extensions affine_high affine_extensions affine_limits bilinear_crossings block_iteration commutators definable_rows dual_neighbours five_letters linear_two marked_defect marked_theta metric_lifts orientations pivots probe_matchings projective_swaps simple_crossings swap_entropy swap_lists tensor_rank tournament_cycles tournament_gap tournament_spectrum two_swaps unbalanced_octahedra
do
    log="${program//_/-}.txt"
    python3 -B "experiments/$program.py" > "outputs/scratch/$log"
    diff -u "outputs/$log" "outputs/scratch/$log"
done
python3 -B experiments/check_tournament.py
echo 'The outputs of the technical note checks agree with the archived runs.'
