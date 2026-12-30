# Joint entropy verification

[Paper](../paper/joint.pdf) · [Source](../paper/joint.tex) · [Claim-by-claim map](../formalization.md) · [Independent reviews](independent-reviews.md) · [Attribution and search](sources.md)

## Scope

Both theorems, the universal covariance-sensitive marginal inequality, the exact marginal optimization and the explicit counterexample have unconditional Lean proofs on their stated physical domains. The [proof map](../formalization.md) traces the supporting arguments. On the full oscillator Hilbert space, positivity, trace one and finite mean number are properties of the operator. The proof of the revised marginal inequality allows Wigner negativity. The joint entropy results require nonnegative Wigner densities. All witnesses for strict coexistence have zero means, rank three and everywhere positive Wigner density.

The comparison with Lian is a separate implication about the three actual measurement laws. [WeightedLawReduction](../../../lean/Conjectures/JointEntropy/WeightedLawReduction.lean) takes the cited weighted inequality as an explicit premise there. The main proof uses the differential comparison and a proved sharp ordinary Fourier uncertainty inequality. Neither [PathRevised](../../../lean/Conjectures/JointEntropy/PathRevised.lean) nor [PhysicalTheorems](../../../lean/Conjectures/JointEntropy/PhysicalTheorems.lean) imports the weighted comparison. There is no claim to verify the full generality of any cited paper or historical priority.

## Local verification record · 29 December 2026

The clean run used an archive of the proof sources with a fresh project build directory and a cached pinned dependency checkout. The release contains the same proof tree, registrations, manifest, checker and rational verification code. Lean was 4.35.0 with Mathlib at `56a005855ea17e0b0958f73ec801ae140b0a1679`. The [kernel replay](../../../scripts/replay_lean.py) and [project audit](../../../lean/ProofAudit.lean) are separate checks.

| Operation | Observed result |
| --- | --- |
| [Exact Python verifier](../check.py) | Hermite and Wigner kernel polynomials, Cartesian Gaussian moments through degree 18 and both rational comparisons passed |
| [Shared verifier](../../../scripts/verify_lean.sh) | 12 serial prebuild shards, then a complete build and proof audit. All 4,573 project theorems and 946 other project declarations passed |
| Pinned Lean kernel replay | All 261 selected proof modules replayed exactly once, including 222 in this result |
| Joint Entropy module audit | 4,361 declarations including private and generated constants, of which 3,674 are theorem entries and 687 are other entries |
| Explicit `#print axioms` | 2,897 printable public names. The independent enumeration uses `collectAxioms` on all 4,361 local declarations |
| [Declaration links](../verify_exports.py) | 67 claim rows with 358 references resolving to 351 distinct names in 147 files |
| Full export | 71,506 distinct kernel names including dependencies. All 4,361 local roots present |
| Lean4Lean | Checked 69132 declarations on the full export |
| Nanoda | Checked 71501 declarations with no errors. No missing retained roots |

The exporter and independent checkers count different objects. The first figure counts kernel names recovered from the JSON Lines file, including names grouped in inductive declarations. Each checker’s summary is reported separately. The Lean4Lean input is the full export. Nanoda rejects five compiler-generated partial recursion helpers named `_unsafe_rec`. Its input was freshly exported from the kernel with those five helpers omitted as roots. Their parent declarations are `High.laguerre`, `High.phi`, `Path.spatial`, `gm` and the private `rising`. All mathematical definitions and theorems remain. The [comparison](../verify_exports.py) requires precisely those five names as the difference between the exports. No exported proof was edited. The original pinned replay covers all modules.

### Transitive axioms

For each of the following endpoints, the reported set was exactly `propext`, `Classical.choice`, `Quot.sound`. Names are relative to `JointEntropy`.

| Claim | Declarations |
| --- | --- |
| One physical example | `simultaneous_violation`, `Quantum.simultaneous_measured`, `Physical.example_operator` |
| Every finite-energy density, both approximation routes | `Quantum.IsDensity.revised`, `Quantum.IsDensity.revised_by_projection` |
| Covariance region and sharp marginal value | `Physical.joint_region`, `Physical.joint_region_three`, `Physical.sharp_covariance` |
| Every positive energy and exact marginal optimum | `Physical.joint_every_energy`, `Physical.sharp_energy` |
| Leading joint coefficient in both classes | `Physical.sharp_joint_rates`, `Physical.sharp_joint_low_energy` |
| Comparison of the two optimization scales | `Physical.scale_separation` |

Over the 4,361 local declarations, 3,743 use all three, 65 use only `propext` and `Quot.sound`, 513 use only `propext` and 40 use no axioms. The source review found no admissions, added axioms or native computation shortcuts.

### Numerical certificate

The following are the lower estimates printed by the [rational verifier](../check.py). The strict comparisons use fractions before decimal formatting.

```text
Wigner deficit >= 0.000000999659335100 > 9996593/10000000000000 nats.
HJC deficit >= 0.293885732365393469 > 2938857323/10000000000 nats.
```

The paper and Lean state the strict right-hand thresholds. The [previous version](https://github.com/mugar123/math/tree/83042796f42772e02f63dc73fa9e2cfa443e1b2e/results/joint-entropy) gave 0.0000009 and 0.2. Exact checks of the finite sums and error budgets appear in the [independent mathematical review](independent-reviews.md). Python is a cross-check. It supplies no proof terms.

## Reproduction

From the repository root, with the [shared environment](../../../docs/setup.md) and the pinned toolchain’s binaries on the search path, use a fresh checkout and a new output directory. To reproduce the serial prebuild, use the following commands. The ordinary Lean verification workflow also runs the full shared verifier without prebuild sharding.

```bash
python3 -I -B results/joint-entropy/check.py
scripts/compute.sh cache
for shard in {0..11}
do
  nice -n 19 ionice -c3 bash scripts/verify_lean.sh --prebuild-shard "$shard" 12
done
scripts/compute.sh lean
mkdir -p .local
bash results/joint-entropy/audit.sh .local/joint-entropy
```

[The extra check](../audit.sh) uses `leanexport`, `lean4lean` and `nanoda_bin`. Its outputs include the per-declaration `audit.log`, all explicit axiom prints in `print.log`, the export name checks and the checker summaries in `l4l.log` and `nanoda/nano.log`. It stops on unexpected axioms, missing roots, mismatched declaration references and checker failures. Nanoda’s configuration rejects unpermitted axioms. The complete procedure was run locally. [Hosted Lean verification](https://github.com/mugar123/math/actions/workflows/lean.yml) uses the shared verifier. The [reproducible checks workflow](https://github.com/mugar123/math/actions/workflows/verify.yml) runs the exact example check. The [documentation workflow](https://github.com/mugar123/math/actions/workflows/lean-docs.yml) covers the catalogue and rendering.

The PDF was built with pdfTeX 1.40.26 and shell escape disabled. Three passes resolved the cross-references. From the paper directory use

```bash
export SOURCE_DATE_EPOCH=1798545600 FORCE_SOURCE_DATE=1
for pass in 1 2 3
do
  pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode joint.tex
done
```

## Evidence digests

The Git tree object of the proof directory is `814a234136d41669878cce808bb12eb448a4577f`. The following SHA-256 values identify the checked files and local verification outputs. The shared [audit](https://github.com/mugar123/math/blob/2bdd43084c246941688d27f303c9d9b014f6e1aa/lean/ProofAudit.lean) and [verifier](https://github.com/mugar123/math/blob/2bdd43084c246941688d27f303c9d9b014f6e1aa/scripts/verify_lean.sh) hashes refer to the revision before registration of qudit fusion. Build logs may vary with time, paths or ordering. Full local logs and declaration inventories are regenerated by the commands above.

| Material | SHA-256 |
| --- | --- |
| [LaTeX](../paper/joint.tex) | `c3b488321e0d4298685531b7c3eeb49cbecd0003e14b2ebe9547aed69dc64116` |
| [PDF](../paper/joint.pdf) | `754436970b215e31275c61fb7b9d3efd728312913bfb0a3d1cdbf2ab7440ec27` |
| [Python](../check.py) | `6a549f23c0004d101731cd0d7880529346ac8cb70df80be5908d8acb512d140a` |
| Lean source list | `78f6ed4d8004f14f754ec2ad5a5f2bc6e2bfce2030da542b0f58d0301d85369f` |
| [Manifest](../../../lean/lake-manifest.json) | `02e7d705d4ea86c9cfdc22f5eceb2b5bbe5a2c14806c1f3b0f6f1c251c6f2953` |
| [Project axiom audit](../../../lean/ProofAudit.lean) | `10aa242abe3ab7969a6dba77fe89f154b7f9b0946eed8116761391abeb0ed5ca` |
| [Shared verifier](../../../scripts/verify_lean.sh) | `26dff167a9fac50592fb7309567be9a0028229acbb858bbd880ce0d16205f350` |
| Shared build and kernel replay log | `89f51ddd3792deff649b75e9b703e02ebc4cc7a96b8e271e3193dd1957f5a4dd` |
| All declaration axiom checks | `c0c483529eebf29a24b302496af1bf8cea2a70d09ac9614ba6d4a373950f29b4` |
| Explicit axiom output | `d6021f3bc886ff08ef8add53d54bfa9b97c1e3f9cbceb21b9832d292e818d4ed` |
| Lean4Lean log | `ceb619a659f9d2999851db7639ed2451ae2dcc9130652a73c57ae53037a04f0a` |
| Nanoda log | `f31c87e111250867709cef8dd1d6df43922f47660da0d736637607c9584e0d50` |

Recompute the Lean source digest from the repository root with GNU coreutils.

```bash
export LC_ALL=C
sha256sum lean/Conjectures/JointEntropy/*.lean | sha256sum
```
