# Simultaneous violations of Wigner and quadrature entropy bounds

[Paper](paper/joint.pdf) · [LaTeX](paper/joint.tex) · [Lean](../../lean/Conjectures/JointEntropy/) · [Exact check](check.py) · [Review and verification](review.md) · [Sources](sources.md) · [Issue 8](https://github.com/mugar123/math/issues/8)

**Can a single Wigner-positive state violate both proposed entropy bounds? Yes.** [Walborn and Cerf, Sec. V, p. 9](https://arxiv.org/pdf/2612.43831v1#page=9) explicitly leave this possibility open. The two inequalities had separate counterexamples. Here the same positive trace-one operator violates both, even with a strictly positive Wigner density.

## What fails and by how much

Take ℏ = 1 and use natural logarithms. Write γ for the symmetrized covariance of position and momentum. Let W be the Wigner density and h differential entropy. The deficits for [Hertz, Jabbour and Cerf, Eqs. (22) and (25)](https://arxiv.org/abs/1702.07286v2) are

```math
D_{\mathrm W}=\log(\pi e)-h(W),\qquad
D_3=\log(\pi e)+\frac12\log\frac{\gamma_{11}\gamma_{22}}{\det\gamma}-h(X)-h(P).
```

The subscript 3 refers to the original marginal bound in Eq. (3) of Walborn and Cerf. Their revised Eq. (29) is consistent with the example.

* **One state.** Section 1 gives a centered rank-three state with a Wigner deficit above 0.0000009 nats and a marginal deficit above 0.2 nats.
* **All covariances.** For a positive definite one-mode covariance, both deficits can be positive precisely when its off-diagonal entry is nonzero and its determinant exceeds 1/4. Theorem 1 gives the exact supremum of the marginal deficit under these restrictions and simultaneous violation.
* **Low energy.** Simultaneous failure occurs at every positive mean photon number. Theorem 2 gives the best leading constant for the smaller of the two deficits under an energy cap.

```math
\sup_{W\ge 0,\ \langle\mathcal N\rangle\le E}
\min(D_{\mathrm W},D_3)\sim\frac{8}{3\sqrt{3}}E^{3/2}
\qquad(E\downarrow 0).
```

The state uses coherence between the vacuum and the three-photon level to reduce joint entropy. A displaced vacuum component with probability one in a trillion then changes second moments by a fixed amount, at very small cost in entropy. This example has a large displacement conditional on that rare outcome. The energy constraint in the theorem bounds the mean.

## Verification and reproduction

The proof is analytical. The [measured-observable theorem](../../lean/Conjectures/JointEntropy/QuantumObservables.lean) and [phase-space theorem](../../lean/Conjectures/JointEntropy/Resolution.lean) each prove the existence claim with no hypotheses. The [general construction](../../lean/Conjectures/JointEntropy/MetaLimit.lean) gives such states at every admissible covariance and at every positive mean energy. It approaches the predicted marginal supremum. The necessity and optimality arguments and the full energy asymptotic have written proofs, so the catalogue marks the paper as partially formalized. [Independent internal reviews](review.md) cover both theorems.

Use Python 3 and the [shared Lean setup](../../docs/setup.md) from the repository root.

```bash
python3 -I -B results/joint-entropy/check.py
scripts/compute.sh cache
scripts/compute.sh lean
```

The Python check uses exact rational arithmetic and only the standard library. The Lean commands fetch the pinned Mathlib cache, build the shared package, audit transitive axioms and replay the proof modules. Compile [joint.tex](paper/joint.tex) twice with pdfLaTeX in the paper directory.

This is a result of the mathematics project of Nicolás Muñoz García. OpenAI Codex performed the source search, mathematical work, formalization, independent agent reviews and writing.
