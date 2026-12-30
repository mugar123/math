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
  Conjectures.JointEntropy.CovFinite
  Conjectures.JointEntropy.CovConditional
  Conjectures.JointEntropy.CovConverge
  Conjectures.JointEntropy.CovPath
  Conjectures.JointEntropy.CovGeneral
  Conjectures.JointEntropy.Covariance
  Conjectures.JointEntropy.MetaCCR
  Conjectures.JointEntropy.MetaForms
  Conjectures.JointEntropy.MetaVacuum
  Conjectures.JointEntropy.MetaPlancherel
  Conjectures.JointEntropy.MetaKinetic
  Conjectures.JointEntropy.MetaNecessity
  Conjectures.JointEntropy.MetaRegular
  Conjectures.JointEntropy.MetaSaturation
  Conjectures.JointEntropy.EnergyAlgebra
  Conjectures.JointEntropy.EnergyLimit
  Conjectures.JointEntropy.Current
  Conjectures.JointEntropy.HighHermite
  Conjectures.JointEntropy.HighLevels
  Conjectures.JointEntropy.HighKernel
  Conjectures.JointEntropy.HighLaguerre
  Conjectures.JointEntropy.HighSeed
  Conjectures.JointEntropy.HighPolar
  Conjectures.JointEntropy.HighPositive
  Conjectures.JointEntropy.HighAngular
  Conjectures.JointEntropy.HighRadial
  Conjectures.JointEntropy.HighMoments
  Conjectures.JointEntropy.HighEntropy
  Conjectures.JointEntropy.ContinuityTail
  Conjectures.JointEntropy.ContinuityBound
  Conjectures.JointEntropy.Barrier
  Conjectures.JointEntropy.HighRates
  Conjectures.JointEntropy.Continuity
  Conjectures.JointEntropy.BarrierFourier
  Conjectures.JointEntropy.LowPath
  Conjectures.JointEntropy.LowLimit
  Conjectures.JointEntropy.HighIndependence
  Conjectures.JointEntropy.HighWitness
  Conjectures.JointEntropy.HighFamily
  Conjectures.JointEntropy.HighSlices
  Conjectures.JointEntropy.HighPhysical
  Conjectures.JointEntropy.HighMarginal
  Conjectures.JointEntropy.HighBounds
  Conjectures.JointEntropy.HighConstruction
  Conjectures.JointEntropy.LowWitness
  Conjectures.JointEntropy.BarrierFisher
  Conjectures.JointEntropy.BarrierPath
  Conjectures.JointEntropy.BarrierLimit
  Conjectures.JointEntropy.HeParameters
  Conjectures.JointEntropy.EnergyWitness
  Conjectures.JointEntropy.BBMPair
  Conjectures.JointEntropy.BBMPairFlow
  Conjectures.JointEntropy.BBMPairWave
  Conjectures.JointEntropy.FockBasis
  Conjectures.JointEntropy.FockProjection
  Conjectures.JointEntropy.FockForms
  Conjectures.JointEntropy.FockSchwartz
  Conjectures.JointEntropy.FockDomain
  Conjectures.JointEntropy.FockOperators
  Conjectures.JointEntropy.MixedEnsemble
  Conjectures.JointEntropy.MixedEnergy
  Conjectures.JointEntropy.MixedMeasurement
  Conjectures.JointEntropy.MixedBorn
  Conjectures.JointEntropy.MixedApprox
  Conjectures.JointEntropy.MixedLimit
  Conjectures.JointEntropy.MixedBounds
  Conjectures.JointEntropy.MixedMoments
  Conjectures.JointEntropy.MixedRaw
  Conjectures.JointEntropy.MixedEntropy
  Conjectures.JointEntropy.BBMSplit
  Conjectures.JointEntropy.BBMSplitLine
  Conjectures.JointEntropy.BBMSplitJoint
  Conjectures.JointEntropy.MixedUncertainty
  Conjectures.JointEntropy.MixedTraceDual
  Conjectures.JointEntropy.MixedTraceLimit
  Conjectures.JointEntropy.MixedTraceMeasure
  Conjectures.JointEntropy.MixedContinuity
  Conjectures.JointEntropy.MixedReduction
  Conjectures.JointEntropy.MixedWitness
  Conjectures.JointEntropy.MixedWigner
  Conjectures.JointEntropy.BBMSplitFourier
  Conjectures.JointEntropy.BBMSplitEndpoints
  Conjectures.JointEntropy.MixedWignerKernel
  Conjectures.JointEntropy.MixedWignerContinuous
  Conjectures.JointEntropy.MixedWignerWave
  Conjectures.JointEntropy.BBMSplitRows
  Conjectures.JointEntropy.BBMSplitEquation
  Conjectures.JointEntropy.BBMSplitBounds
  Conjectures.JointEntropy.BBMSplitRegular
  Conjectures.JointEntropy.BBMSplitFinite
  Conjectures.JointEntropy.BBMSplitProjection
  Conjectures.JointEntropy.Physical
  Conjectures.JointEntropy.PhysicalUpper
  Conjectures.JointEntropy.MixedSobolev
  Conjectures.JointEntropy.BBMSplitLimit
  Conjectures.JointEntropy.MixedWignerMomentum
  Conjectures.JointEntropy.BBMSplitMixture
  Conjectures.JointEntropy.MixedWignerPosition
  Conjectures.JointEntropy.MixedWignerEntropy
  Conjectures.JointEntropy.MixedWignerShear
  Conjectures.JointEntropy.MixedWignerMoments
  Conjectures.JointEntropy.Transport
  Conjectures.JointEntropy.PhysicalBounds
  Conjectures.JointEntropy.PathUnitaryBasic
  Conjectures.JointEntropy.PathUnitaryFourier
  Conjectures.JointEntropy.PathUnitary
  Conjectures.JointEntropy.PathUnitaryGenerator
  Conjectures.JointEntropy.PathUnitaryJets
  Conjectures.JointEntropy.PathUnitarySmooth
  Conjectures.JointEntropy.PathUnitaryFlow
  Conjectures.JointEntropy.PathTime
  Conjectures.JointEntropy.PathGaussian
  Conjectures.JointEntropy.PathGaussianAffine
  Conjectures.JointEntropy.PathGaussianShift
  Conjectures.JointEntropy.PathGaussianEnsemble
  Conjectures.JointEntropy.PathBalanceForm
  Conjectures.JointEntropy.PathBalanceLaw
  Conjectures.JointEntropy.PathBalanceAction
  Conjectures.JointEntropy.PathBalanceMoments
  Conjectures.JointEntropy.PathBalance
  Conjectures.JointEntropy.PathEvolMoments
  Conjectures.JointEntropy.PathSpatial
  Conjectures.JointEntropy.PathDecay
  Conjectures.JointEntropy.PathEval
  Conjectures.JointEntropy.PathSchrodinger
  Conjectures.JointEntropy.PathRevised
  Conjectures.JointEntropy.EnergyFormula
  Conjectures.JointEntropy.EnergyTaylor
  Conjectures.JointEntropy.EnergyTaylorCubic
  Conjectures.JointEntropy.EnergyTaylorEnvelope
  Conjectures.JointEntropy.PhysicalTheorems
  Conjectures.JointEntropy.MixedSaturationGraph
  Conjectures.JointEntropy.MixedSaturationPure
  Conjectures.JointEntropy.MixedSaturation
  Conjectures.JointEntropy.DisplacedLevel
  Conjectures.JointEntropy.EnergyDifferential
  Conjectures.JointEntropy.EnergyRange
  Conjectures.JointEntropy.FiniteMixture
  Conjectures.JointEntropy.WignerCeiling
  Conjectures.JointEntropy.MixedInformation
  Conjectures.JointEntropy.MixedInformationGaussian
  Conjectures.JointEntropy.MixedInformationBalance
  Conjectures.JointEntropy.MixedProjection
  Conjectures.JointEntropy.MixedProjectionFinite
  Conjectures.JointEntropy.MixedProjectionEnergy
  Conjectures.JointEntropy.MixedProjectionLimit
  Conjectures.JointEntropy.MixedProjectionEntropy
  Conjectures.JointEntropy.ProjectionRevised
  Conjectures.JointEntropy.PathGaussianBounds
  Conjectures.JointEntropy.PathGaussianBoundsCompact
  Conjectures.JointEntropy.PathGaussianBoundsMoments
  Conjectures.JointEntropy.PathGaussianBoundsLaws
  Conjectures.JointEntropy.PathGaussianBoundsEvol
  Conjectures.JointEntropy.PathGaussianBoundsDerivatives
  Conjectures.JointEntropy.PathIdentities
  Conjectures.JointEntropy.PhysicalExample
  Conjectures.JointEntropy.SeedPolar
  Conjectures.JointEntropy.Weighted
  Conjectures.JointEntropy.CovIdentities
  Conjectures.JointEntropy.EnergyUnique
  Conjectures.JointEntropy.ExampleSchwartz
  Conjectures.JointEntropy.LargeShift
  Conjectures.JointEntropy.LargeShiftLimit
  Conjectures.JointEntropy.PathDifferential
  Conjectures.JointEntropy.SymplecticParity
  Conjectures.JointEntropy.SymplecticGenerators
  Conjectures.JointEntropy.SymplecticWigner
  Conjectures.JointEntropy.SymplecticForms
  Conjectures.JointEntropy.SymplecticMoments
  Conjectures.JointEntropy.SymplecticLaws
  Conjectures.JointEntropy.SymplecticDeficits
  Conjectures.JointEntropy.SymplecticBalance
  Conjectures.JointEntropy.GaussPolar
  Conjectures.JointEntropy.GaussPolarAngular
  Conjectures.JointEntropy.LowSupplementRadial
  Conjectures.JointEntropy.LowSupplementAngular
  Conjectures.JointEntropy.CertificateDetails
  Conjectures.JointEntropy.NumberGraph
  Conjectures.JointEntropy.SymplecticRoot
  Conjectures.JointEntropy.LowSupplementPath
  Conjectures.JointEntropy.LowSupplementPhysical
  Conjectures.JointEntropy.LowSupplementWigner
  Conjectures.JointEntropy.WeightedLaw
  Conjectures.JointEntropy.WeightedLawReduction
  Conjectures.FusionGap.Caps
  Conjectures.FusionGap.Split
  Conjectures.FusionGap.Bands
  Conjectures.FusionGap.Terminal
  Conjectures.FusionGap.Gap
  Conjectures.FusionGap.Plane
  Conjectures.FusionGap.Cluster
  Conjectures.FusionGap.Ceiling
  Conjectures.FusionGap.Marked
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
