# A uniform gap for linear-optical qudit fusion with minimal ancillas

**Mathematical physics · Quantum optics** · **Sharpness question resolved** · 🟡 Partial Lean verification

Two photons enter a passive optical network. Each is maximally entangled with a separate system that stays outside. A successful measurement leaves those two systems maximally entangled with each other. Can adding more empty ports make the success probability approach the known upper bound?

**Only in dimension two.** At the minimum auxiliary photon count, every higher dimension has a positive gap, even if a failed direct projection gets a second chance through local filtering.

## Artifacts

- [Paper (PDF)](paper/fusion.pdf) · [LaTeX](paper/fusion.tex)
- [Lean modules](../../lean/Conjectures/FusionGap/) · [Formal scope and independent reviews](verification/review.md)
- [Exact calculations](verify.py) · [Declaration audit](verification/Audit.lean)
- [Primary sources and prior work](verification/sources.md)

## Statement

[Üstün and Gullans, Theorem 1 and conclusion on pp. 5–6](https://arxiv.org/pdf/2612.43102v1#page=5) proved the upper bound $`1/d`$ and left attainability open. Fix a dimension $`d\ge2`$. Each signal is a single photon in a block of $`d`$ modes. The independent auxiliary state has exactly $`d-2`$ photons in other modes and may be entangled across them. Allow any finite number of vacuum inputs, a single fixed passive interferometer and ideal photon counting in every output.

Take suprema over all these choices. Direct success requires a maximally entangled output of Schmidt rank $`d`$ up to known local unitaries. Corrected success allows stochastic local operations and classical communication on the surviving systems, with no additional shared entanglement. The filtering probability counts toward success.

For every fixed $`d\ge3`$ we prove

```math
P_d^{\rm dir}\le P_d^{\rm corr}\le
\frac{1}{d}\left(1-\frac{1}{6400d(d-1)^2}\right)<\frac1d.
```

The first two higher dimensions admit stronger bounds.

```math
P_3^{\rm corr}\le \frac{27\cdot 2^{2/3}}{160},
\qquad
P_4^{\rm corr}\le \frac14\sqrt{\frac56}.
```

At $`d=2`$ a pair of balanced splitters attains $`1/2`$ directly. The exact optima above dimension two and their asymptotic order remain open. The theorem concerns exact targets and fixed networks. Adaptive interferometers, approximate fusion and other photon budgets lie outside its scope.

## Why the gap persists

A near-optimal network would have to make almost every inequality for completing a detection record nearly tight, on average. Marking two positions in the record exposes a three-dimensional space of possible detector directions. In each of two projected planes, near equality forces most of the relevant weight into small groups of close directions. Within such a group the bosonic exchange term is nonnegative, forcing a loss. The proof sums that loss with constants independent of the number of ports. An appendix gives a second, weaker uniform estimate from a single random cap. Determinants give the sharper low-dimensional estimates.

## Reproduction

From the repository root, run the following with the [project environment](../../docs/setup.md).

```bash
python3 -I -B results/qudit-fusion/verify.py
scripts/compute.sh cache
scripts/compute.sh lean
```

The paper gives the complete mathematical proof. Lean verifies the finite inequalities and their combination once the optical and geometric inputs are supplied. The [review](verification/review.md) identifies those inputs and gives the additional audit command.

OpenAI Codex agents carried out the research, writing, formalization and separate internal reviews for the mathematics project. The [source comparison](verification/sources.md) identifies the earlier bounds, constructions and correction rule.

[Publication and check record](https://github.com/mugar123/math/issues/15)
