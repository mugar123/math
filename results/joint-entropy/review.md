# Review and verification

[Result](README.md) · [Paper](paper/joint.pdf) · [Source checks](sources.md) · [Tracking issue](https://github.com/mugar123/math/issues/8)

## Scope of the review on 29 December 2026

Several OpenAI Codex agents worked independently of the proof authors on the mathematical review. The construction, the differential estimate, and the sharp bounds were checked separately. Another reviewer read the assembled paper against the primary sources without using the earlier reports. Two additional reviewers compared the formal definitions with the physics of the example. All found the simultaneous counterexample valid. The final paper review also passed both general theorems.

### Checks of the construction and the two theorems

1. **Statement and convention.** The source asks about one state and two particular inequalities. The reviewers matched the signs, factors of two, Gaussian correction, logarithm base and quadrature normalization with Eqs. (22) and (25) of Hertz, Jabbour and Cerf. The individual violations and the weighted route to the revised bound are credited in the paper.
2. **Positivity and tails.** The two-level determinant is positive. Completing the square and splitting at squared radius 72 give a strictly positive lower bound of 53341/1500000 on the seed Wigner ratio at the stated parameter. The cubic entropy minorant holds on the entire positive half-line after shifting the variable by one. No small-perturbation assumption in the tails is needed.
3. **Moments.** Independent radial integration gives 0, 6, 244, 173392 and 372 for the five moments of the radial polynomial listed in Section 1. The angular averages remove the odd powers. A separate [Cartesian calculation](check.py) uses one-dimensional Gaussian moments through total degree 18. Both methods give the same rational lower bounds, greater than 0.00000099957 and 0.22221 nats. The script checks the arithmetic, with the functional inequalities justified in the proof.
4. **Covariances.** The determinant boundary forces a displaced squeezed vacuum, and zero correlation invokes the usual entropy inequality. In the converse direction both choices of the internal covariance leave a nonzero positive rank-one residual. The displaced extra vacuum has a nonzero one-photon component after undoing the common transformation. The mixture therefore has rank exactly three. The entropy cost tends to zero faster than the seed deficit.
5. **Upper bound.** The two probability currents have opposite signs in their respective representations. With these signs both yield the required cross moment. The Gaussian component controls the logarithms when differentiating, and the kinetic energy bounds the current and Fisher terms. Each estimate was checked after subtracting the linear part. Above the comparison function the derivative is strictly smaller. For general states the spectral truncation converges in the energy form norm, and the uniform density and tail estimates justify convergence of marginal entropies. The alternative derivation from Lian gives the same bound.
6. **Energy.** The derivative numerator has a unique admissible maximizing zero. The low-energy expansion is uniform on the allowed correlation range. In the matching lower bound the photon level stays fixed during dominated convergence. The supremum over levels is taken only after the lower limit in energy. The constructed states are centered and have the specified energy exactly.

### Check of the observable definitions

A reviewer independently re-elaborated the existence proof from sources. Another verified the extra observable identities, checked equality of the two witness definitions, and recovered the covariance determinant and mean energy from the measured moments. These comparisons used Lean 4.37.1 and Mathlib `58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf`. The shared package uses its own pinned versions below. The version adjustment in the rank proof cancels a nonzero denominator by multiplying by the inverse.

* [The state](../../lean/Conjectures/JointEntropy/QuantumWave.lean) is a sum of rank-one operators on complex Lebesgue L². The diagonal sum equals one in every Hilbert basis. The integral kernel represents that same operator. The two seed amplitudes give the prescribed two-by-two matrix in the orthonormal Hermite pair. [Displacement](../../lean/Conjectures/JointEntropy/QuantumUnitary.lean) is a complex linear isometric equivalence. [Rank three](../../lean/Conjectures/JointEntropy/QuantumRank.lean) follows from independence at two zeros of the Hermite polynomial.
* The [Wigner integral](../../lean/Conjectures/JointEntropy/QuantumWigner.lean) has the paper’s sign and normalization. [Fourier inversion and the marginal identities](../../lean/Conjectures/JointEntropy/QuantumMarginals.lean) give the position and momentum laws. The relative-coordinate substitution has Jacobian factor one half. Differentiating the inverse transform at zero gives the [symmetrized moment](../../lean/Conjectures/JointEntropy/QuantumCovariance.lean). [The domain proof](../../lean/Conjectures/JointEntropy/QuantumDomain.lean) puts both transformed vectors in L² and identifies the real inner product. The example uses the oscillator quadratic form. A general spectral theory of unbounded operators is unnecessary here.
* [The phase-space theorem](../../lean/Conjectures/JointEntropy/Resolution.lean) and [the measured-observable theorem](../../lean/Conjectures/JointEntropy/QuantumObservables.lean) use the same normalized state. Both yield the strict margins with all required moment and entropy integrability. Neither theorem has a free hypothesis.

### General construction

An additional independent reader checked the [fixed-covariance theorem](../../lean/Conjectures/JointEntropy/MetaLimit.lean) by rebuilding the imported sources and restating its conclusions in terms of measured quantities. The first variance is positive, the signed cross moment is nonzero and the determinant is strictly greater than 1/4. The second variance is then positive automatically. For any requested deficit strictly below the expression in Theorem 1 the construction gives a physical state exceeding that target and zero, while its Wigner deficit is positive. Both signs of the cross moment are covered.

The [matrix decomposition](../../lean/Conjectures/JointEntropy/CovMatrix.lean) uses a lower triangular determinant-one factor. A [unitary dilation and quadratic phase](../../lean/Conjectures/JointEntropy/MetaUnitary.lean) implement it on complex L². The [operator identity](../../lean/Conjectures/JointEntropy/MetaIntertwine.lean) recovers the order of transformations in the paper. [Moment and Born identities](../../lean/Conjectures/JointEntropy/MetaMeasured.lean) hold for the same state, with rank three and the required domains. Equal variances of 1/2 plus the requested positive energy and a cross moment equal to that energy yield the exact-energy result. The theorems assert approximation to the marginal supremum and do not require its attainment.

## Formal scope and reproducible checks

The [38 Lean modules](../../lean/Conjectures/JointEntropy/) cover the explicit example and the construction for arbitrary admissible covariances. [EntropyLimit](../../lean/Conjectures/JointEntropy/EntropyLimit.lean) also proves the three-photon asymptotic after arbitrary translations with the specified mixing weights. [Comparison](../../lean/Conjectures/JointEntropy/Comparison.lean) proves the scalar comparison from stated differential hypotheses and the cubic maximum. The necessity direction, the all-state differential and approximation arguments and the general sharp optimization are established by the written paper. This distinction determines the catalogue symbol.

The [reproduction commands](README.md#verification-and-reproduction) use Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. The local [axiom audit](../../lean/ProofAudit.lean) covered 1126 theorems and 355 other declarations across the shared package. The only logical axioms allowed are `propext`, `Classical.choice` and `Quot.sound`. The [kernel replay](../../scripts/verify_lean.sh) checked all 46 registered proof modules. The independent Python check passed. The PDF compiled twice with pdfLaTeX, and all eight pages were inspected.

The initial explicit example and unchanged paper were checked in [the Lean run](https://github.com/mugar123/math/actions/runs/52495609677), [the arithmetic run](https://github.com/mugar123/math/actions/runs/52495609640) and [the documentation and catalogue run](https://github.com/mugar123/math/actions/runs/52495609675) at revision `1e909e7`. The [checks for the final revision](https://github.com/mugar123/math/pull/9/checks) include the additional general construction. The [tracking issue](https://github.com/mugar123/math/issues/8) records the merge and run links.

## SHA-256 digests

| Item | Digest |
| --- | --- |
| [LaTeX](paper/joint.tex) | `ed518415dd516ae1fb17f506a2f385e44e928326e20b0c232a2290b38f10021b` |
| [PDF](paper/joint.pdf) | `2f6ac32f5b77bab9d4934efcf6c4c08f360c4c88c77e7cacaf81266190492190` |
| [Python](check.py) | `919da5a4a4a4738ef6155e7dafd497af9c32c67a9480f2c7102ac2a25e9ec0d2` |
| Lean source list | `64b5d44dbcccc9aac72dad3b8fb8f4ee4b15ca0fc5f1559443b7260b8e9afe51` |

Recompute from the repository root with GNU coreutils.

```bash
export LC_ALL=C
sha256sum results/joint-entropy/paper/joint.tex results/joint-entropy/paper/joint.pdf results/joint-entropy/check.py
sha256sum lean/Conjectures/JointEntropy/*.lean | sha256sum
```
