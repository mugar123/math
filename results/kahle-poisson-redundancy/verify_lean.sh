#!/usr/bin/env bash
# Recompile the Kahle import closure, audit all declarations, replay it and
# save the elaborated theorem statements, proof terms and axiom read-back.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
export LEAN_NUM_THREADS=1
root=Conjectures.Kahle.PoissonOptimal
out="$PWD/.local/kahle"
mkdir -p "$out"
mapfile -t names < <(awk '/^#print axioms Kahle\./ {print $3}' lean/Conjectures/Kahle/{Cutoffs,PoissonOptimal}.lean)
required=()
for name in "${names[@]}"; do
  required+=(--require "$name")
done
python3 scripts/verify_lean_target.py --root "$root" "${required[@]}" --out "$out"

cd lean
for mode in signatures proofs axioms; do
  {
    echo "import $root"
    for name in "${names[@]}"; do
      case "$mode" in
        signatures) echo "#check $name" ;;
        proofs) echo "#print $name" ;;
        axioms) echo "#print axioms $name" ;;
      esac
    done
  } > "$out/$mode.lean"
  lake env lean -j1 -DwarningAsError=true "$out/$mode.lean" > "$out/$mode.log"
done
cat "$out/axioms.log"
