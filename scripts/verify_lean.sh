#!/usr/bin/env bash
# Rebuild sources, audit every project theorem's axioms, then replay the kernel.
set -euo pipefail
export LEAN_NUM_THREADS=1
cd "$(dirname "${BASH_SOURCE[0]}")/../lean"
# Keep frozen campaign configurations intact; the full audit needs more headroom.
verification_config=$(mktemp "$PWD/lakefile.verification.XXXXXX.toml")
trap 'rm -f "$verification_config"' EXIT
python3 - "$verification_config" <<'PY'
from pathlib import Path
import sys

source = Path("lakefile.toml").read_text()
old = 'moreLeanArgs = ["-j1", "-M4500"]'
if source.count(old) != 1:
    raise SystemExit("Unexpected Lean memory configuration; review the full-audit override")
audit = 'name = "ProofAudit"\n'
if source.count(audit) != 1:
    raise SystemExit("Unexpected ProofAudit configuration; review the full-audit override")
source = source.replace(old, 'moreLeanArgs = ["-j1", "-M12288"]')
source = source.replace(audit, audit +
                        'moreLeanArgs = ["-j1", "-M12288", "-DmaxRecDepth=65536"]\n')
Path(sys.argv[1]).write_text(source)
PY
lake() { command lake -f "$verification_config" "$@"; }
modules=(
  Conjectures.Smoke
  Conjectures.Samberg.Grid
  Conjectures.Samberg.Raw
  Conjectures.Kahle.Constants
  Conjectures.Kahle.Basic
  Conjectures.Kahle.Source
  Conjectures.Kahle.Regression
  Conjectures.Kahle.BlocksDecay
  Conjectures.Kahle.Blocks
  Conjectures.Kahle.Deletion
  Conjectures.Kahle.Products
  Conjectures.Kahle.PrintedBounds
  Conjectures.Kahle.Printed
  Conjectures.Kahle.PrintedEstimate
  Conjectures.Kahle.Thresholds
  Conjectures.Kahle.Manuscript
  Conjectures.Kahle.Ratio
  Conjectures.Kahle.Symmetry
  Conjectures.Kahle.Witnesses
  Conjectures.Kahle.Table
  Conjectures.Kahle.CornerMatrix
  Conjectures.Kahle.MatrixSupport
  Conjectures.Kahle.Matrix
  Conjectures.Kahle.Cutoffs
  Conjectures.Kahle.DetBound
  Conjectures.Kahle.DetDirection
  Conjectures.Kahle.CompactHull
  Conjectures.Kahle.KieferWolfowitz
  Conjectures.Kahle.FiniteDesign
  Conjectures.Kahle.DesignMeasure
  Conjectures.Kahle.ProbabilityDesign
  Conjectures.Kahle.WeightedRegression
  Conjectures.Kahle.Inclusion
  Conjectures.Kahle.CornerOptimal
  Conjectures.Kahle.PoissonOptimal
  Conjectures.Paw.PawOdd
  Conjectures.Paw.PawEven
  Conjectures.Paw.PawFamily
  Conjectures.Paw.PawTuples
  Conjectures.JointEntropy.Certificate
  Conjectures.JointEntropy.Comparison
  Conjectures.JointEntropy.Gauss
  Conjectures.JointEntropy.GaussSeed
  Conjectures.JointEntropy.GaussMoments
  Conjectures.JointEntropy.GaussShift
  Conjectures.JointEntropy.Entropy
  Conjectures.JointEntropy.EntropyVacuum
  Conjectures.JointEntropy.EntropySeed
  Conjectures.JointEntropy.EntropyMarginal
  Conjectures.JointEntropy.Joint
  Conjectures.JointEntropy.QuantumMoments
  Conjectures.JointEntropy.QuantumWave
  Conjectures.JointEntropy.QuantumHermite
  Conjectures.JointEntropy.QuantumWigner
  Conjectures.JointEntropy.Quantum
  Conjectures.JointEntropy.QuantumRank
  Conjectures.JointEntropy.QuantumMomentum
  Conjectures.JointEntropy.QuantumMarginals
  Conjectures.JointEntropy.Violation
  Conjectures.JointEntropy.Resolution
  Conjectures.JointEntropy.EntropyLimit
  Conjectures.JointEntropy.QuantumCovariance
  Conjectures.JointEntropy.QuantumDomain
  Conjectures.JointEntropy.QuantumUnitary
  Conjectures.JointEntropy.QuantumObservables
  Conjectures.JointEntropy.CovMatrix
  Conjectures.JointEntropy.CovTransform
  Conjectures.JointEntropy.CovMoments
  Conjectures.JointEntropy.CovQuantum
  Conjectures.JointEntropy.CovMarginal
  Conjectures.JointEntropy.CovBounds
  Conjectures.JointEntropy.CovLimit
  Conjectures.JointEntropy.MetaUnitary
  Conjectures.JointEntropy.MetaDomain
  Conjectures.JointEntropy.MetaIntertwine
  Conjectures.JointEntropy.MetaMeasured
  Conjectures.JointEntropy.MetaLimit
)
# Build proof modules one at a time so independent certificate reductions do
# not compete for memory. The final package build checks root imports too.
# CI prebuild shards are checkpoints, not verification. Finalization always
# checks the complete roots, axiom audit and kernel replay.
prebuilds=("${modules[@]}")
prebuild_only=false
if [[ "${1:-}" == --prebuild-group ]]; then
  if (( $# != 3 )); then
    echo 'Usage: --prebuild-group INDEX COUNT (zero-based)' >&2
    exit 2
  fi
  # Capture the exit status before mapfile. A failed plan must stop the job.
  group=$(python3 ../scripts/plan_lean_prebuild.py "$2" "$3" "${modules[@]}")
  [[ -n "$group" ]] || exit 1
  mapfile -t prebuilds <<< "$group"
  prebuild_only=true
elif [[ "${1:-}" == --prebuild-shard ]]; then
  if (( $# != 3 )) || [[ ! "$2" =~ ^[0-9]{1,6}$ || ! "$3" =~ ^[0-9]{1,6}$ ]]; then
    echo 'Usage: --prebuild-shard INDEX COUNT (zero-based)' >&2
    exit 2
  fi
  index=$((10#$2))
  count=$((10#$3))
  if (( count < 1 || count > ${#modules[@]} || index >= count )); then
    echo 'Invalid prebuild shard range' >&2
    exit 2
  fi
  start=$(( ${#modules[@]} * index / count ))
  end=$(( ${#modules[@]} * (index + 1) / count ))
  prebuilds=("${modules[@]:start:end-start}")
  prebuild_only=true
elif [[ "${1:-}" == --replay-group ]]; then
  if (( $# != 3 )); then
    echo 'Usage: --replay-group INDEX COUNT (zero-based)' >&2
    exit 2
  fi
  # Replay the objects that --prebuild-group built with the same arguments.
  lake env python3 ../scripts/replay_lean.py --group "$2" "$3" "${modules[@]}"
  exit 0
elif [[ "${1:-}" == --finalize ]]; then
  # COUNT build groups, each already built and replayed, are in place.
  if (( $# != 2 )) || [[ ! "$2" =~ ^[1-9][0-9]{0,5}$ ]]; then
    echo 'Usage: --finalize COUNT' >&2
    exit 2
  fi
  prebuilds=()
elif (( $# > 0 )); then
  prebuilds=("$@")
  for requested in "${prebuilds[@]}"; do
    found=false
    for module in "${modules[@]}"; do
      if [[ "$module" == "$requested" ]]; then found=true; break; fi
    done
    if [[ "$found" != true ]]; then
      printf 'Unregistered prebuild target: %s\n' "$requested" >&2
      exit 2
    fi
  done
fi
# Lake loads the package and checks every Mathlib trace on each call, so name
# many modules per call. LEAN_NUM_THREADS=1 still runs one Lean process at a
# time, and the first failed batch stops the run.
batch=100
for ((start = 0; start < ${#prebuilds[@]}; start += batch)); do
  lake build "${prebuilds[@]:start:batch}"
done
if [[ "$prebuild_only" == true ]]; then
  echo 'Prebuild checkpoint complete; full verification is still required.'
  exit 0
fi
lake build
lake env lean -j1 -M12288 -DmaxRecDepth=65536 -DwarningAsError=true ProofAudit.lean
# Stage exactly the accepted objects, then run the unchanged pinned checker on
# each build group. Hosted groups have done this already; check that they cover
# every accepted module.
if [[ "${1:-}" == --finalize ]]; then
  lake env python3 ../scripts/replay_lean.py --covered-by "$2" "${modules[@]}"
else
  lake env python3 ../scripts/replay_lean.py --group 0 1 "${modules[@]}"
fi
