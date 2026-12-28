#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../erdos"
(
  cd 688
  for case_name in anclas_rigidas umbral_general_lean denominadores_intervalos umbral_filas reciprocidad_cruces traslado_unico; do
    checker="research/packets/$case_name/verificar.py"
    python3 -B "$checker"
    result=0
    python3 -B -O "$checker" --self-test || result=$?
    [[ "$result" == 10 ]] || { echo "Unexpected self-test result $result" >&2; exit 1; }
  done
)
(cd 810 && python3 -B review/blocks-check.py)
