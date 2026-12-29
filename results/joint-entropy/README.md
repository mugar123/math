# Simultaneous violations of Wigner and quadrature entropy bounds

**Field:** Mathematical physics · Quantum information · **Result:** Resolved · **Verification:** ✅ Full Lean verification

A single Wigner-positive one-mode state can violate both entropy bounds. The paper determines the exact admissible covariance region and the sharp low-energy asymptotic for the smaller deficit.

## Artifacts

- [Research paper (PDF)](paper/joint.pdf) · [LaTeX source](paper/joint.tex)
- [Lean source](../../lean/Conjectures/JointEntropy/)
- [Claim-by-claim formalization map](formalization.md)
- [Independent mathematical reviews](verification/independent-reviews.md)
- [Tracking issue #8](https://github.com/mugar123/math/issues/8)
- [Reproducible checks](check.py)
- [Review and verification](verification/review.md) · [Sources and prior work](verification/sources.md)

## Statement and result

**How large can both violations be at low energy?** For one mode with a nonnegative Wigner function and mean photon number at most E, the best value of the smaller of the two deficits satisfies

```math
B(E)=\sup_{W\ge 0,\ \langle\mathcal N\rangle\le E}
\min(D_{\mathrm W},D_3)\sim\frac{8}{3\sqrt{3}}E^{3/2}
\qquad(E\downarrow 0).
```

The same leading constant holds with **exact energy, zero means, rank three and strict Wigner positivity**. The upper estimate comes from optimizing the marginal inequality. For the lower estimate one chooses a large photon level first and then sends the energy to zero. This controls both deficits on the same state.

## Which inequalities fail

[Walborn and Cerf, Section V](https://arxiv.org/pdf/2612.43831v1#page=9) leave open whether the same state can violate both proposals of [Hertz, Jabbour and Cerf, (22) and (25)](https://arxiv.org/abs/1702.07286v2). Take ℏ = 1, natural logarithms and the centered symmetrized covariance γ. The deficits use differential entropy h and Wigner density W.

```math
D_{\mathrm W}=\log(\pi e)-h(W),\qquad
D_3=\log(\pi e)+\frac12\log\frac{\gamma_{11}\gamma_{22}}{\det\gamma}-h(X)-h(P).
```

* A single centered rank-three operator gives **more than 0.0000009996593 nats** in Wigner deficit and **more than 0.2938857323 nats** in marginal deficit. The example uses vacuum–three-photon coherence and a displaced vacuum with probability one in a trillion. The conditional displacement is large. The constraint is on the mean energy.
* Both deficits can be positive at a prescribed positive definite covariance exactly when its off-diagonal entry is nonzero and its determinant exceeds 1/4. A rank-three state with W strictly positive everywhere suffices.
* Theorem 1 gives the exact marginal supremum at fixed covariance under simultaneous violation. Section 4 gives that supremum at each positive energy or under the corresponding cap. Theorem 2 concerns the joint low-energy limit. No minimum rank or attainment of the optimum is claimed.

## Scope and credit

The seed and cubic certificate specialize [He’s Appendix B.3](https://arxiv.org/pdf/2609.13312v2#page=15). The higher-level family also appears in [Van Herstraeten, Cerf and Chabaud](https://arxiv.org/abs/2609.24670v1). [He’s Theorem 1 and Corollary 2](https://worldresearchstate.com/research/papers/WRS-P000009/v/1/) give the sharp marginal bound at fixed covariance, including for Wigner-positive states. Walborn and Cerf establish the region for marginal violation alone. Both works use rare displacements. Here the same marginal optimum persists under a simultaneous strict Wigner entropy violation. Walborn and Cerf’s revised inequality (29) follows from [Lian’s weighted quadrature theorem](https://hexagonmath.org/pdf/2612.01035v1). The paper gives an independent differential proof. See the [source comparison](verification/sources.md) for the exact parameter change and the limits of the priority search.

## Verification and reproduction

[PhysicalTheorems](../../lean/Conjectures/JointEntropy/PhysicalTheorems.lean) proves both general results for density operators. [PhysicalExample](../../lean/Conjectures/JointEntropy/PhysicalExample.lean) identifies the explicit operator, energy, rank, covariance and strict margins. The [proof map](formalization.md) also covers the universal bound on finite-energy states without a Wigner sign assumption. The separate comparison with Lian uses his cited theorem as a premise only to show its implication.

From the repository root with the [shared Lean setup](../../docs/setup.md), run

```bash
python3 -I -B results/joint-entropy/check.py
scripts/compute.sh cache
scripts/compute.sh lean
```

The [Python check](check.py) uses rational arithmetic and the standard library. The [audit guide](verification/review.md) explains the pinned kernel replay, transitive axioms, [Lean4Lean and Nanoda checks](audit.sh) and PDF build.

This is a result of the mathematics project of Nicolás Muñoz García. OpenAI Codex performed the source search, mathematical work, formalization, separate agent reviews and writing.
