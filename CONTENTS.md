# Mathematics at mugar123/math

## Open projects

- [Erdős 688](erdos/688/) studies prime residue coverings. The general improvement remains open.
- [Erdős 810](erdos/810/) studies rainbow four-cycles. The positive-density question remains open.

## Catalogue

### 1. [The maximum number of induced paws](results/paw-inducibility/)

Pontus von Brömssen’s [OEIS A352667](https://oeis.org/A352667). The exact maximum and all extremal graphs are determined at every order. Above ten vertices, there are exactly two optimal isomorphism classes at the predicted orders and one elsewhere. The proof uses rational certificates. Lean verifies the integer multiplicity criterion.

[Paper](results/paw-inducibility/paper/paw.pdf) · [LaTeX](results/paw-inducibility/paper/paw.tex) · [Lean](lean/Conjectures/Paw/) · [Exact checks](results/paw-inducibility/certificates/) · [Review](results/paw-inducibility/verification/review.md)

### 2. [Simultaneous violations of Wigner and quadrature entropy bounds](results/joint-entropy/)

[Walborn and Cerf, Sec. V](https://arxiv.org/pdf/2612.43831v1#page=9) leave open whether the same Wigner-positive state can violate both proposed bounds. The best simultaneous deficit is asymptotic to $`8E^{3/2}/(3\sqrt3)`$ under a mean photon cap E. The same constant holds for centered rank-three states with strictly positive Wigner density at exact energy. Lean proves both general theorems, including the complete covariance characterization and exact marginal suprema. The [fixed-covariance optimum of He](https://worldresearchstate.com/research/papers/WRS-P000009/v/1/) persists under the additional requirement of strict Wigner entropy violation.

[Paper](results/joint-entropy/paper/joint.pdf) · [LaTeX](results/joint-entropy/paper/joint.tex) · [Lean](lean/Conjectures/JointEntropy/) · [Exact check](results/joint-entropy/check.py) · [Proof map](results/joint-entropy/formalization.md) · [Audit](results/joint-entropy/verification/review.md) · [Independent reviews](results/joint-entropy/verification/independent-reviews.md) · [Sources](results/joint-entropy/verification/sources.md)

### 3. [Kahle–Oelbermann–Schwabe redundancy](results/kahle-poisson-redundancy/)

Conjecture 3.5 from arXiv:1510.05261v1. The paper and Lean proofs give a common finite cutoff at every positive interaction order. At order two the least cutoffs are five for the normalized polynomial, three for the model's intensity ratios and seven uniformly for the unnormalized polynomial. Kiefer–Wolfowitz identifies the ratio test with D-optimality at every order. The triple test suffices at order two for nonpositive nonconstant coefficients. A three-predictor example passes the printed test while admitting a strict determinant improvement.

[Paper](results/kahle-poisson-redundancy/paper/redundancy.pdf) · [LaTeX](results/kahle-poisson-redundancy/paper/redundancy.tex) · [Lean theorems](lean/Conjectures/Kahle/PoissonOptimal.lean) · [D-optimality](results/kahle-poisson-redundancy/optimality.md) · [Proof map](results/kahle-poisson-redundancy/formalization.md) · [Independent checks](results/kahle-poisson-redundancy/verification/review.md)

### 4. [A uniform gap for linear-optical qudit fusion with minimal ancillas](results/qudit-fusion/)

[Üstün and Gullans, pp. 5–6](https://arxiv.org/pdf/2612.43102v1#page=5) left open whether their success bound can be attained at the minimum ancillary photon count. For each fixed dimension d above two, success stays uniformly below 1/d even with arbitrarily many vacuum ports and optimal stochastic local correction. The proof gives stronger bounds in dimensions three and four. The exact optimum above dimension two remains open.

[Paper](results/qudit-fusion/paper/fusion.pdf) · [LaTeX](results/qudit-fusion/paper/fusion.tex) · [Partial Lean](lean/Conjectures/FusionGap/) · [Exact checks](results/qudit-fusion/verify.py) · [Review and proof map](results/qudit-fusion/verification/review.md) · [Sources](results/qudit-fusion/verification/sources.md)

### 5. [Samberg’s grid walk](results/samberg-grid-walk/)

[OEIS A387494](https://oeis.org/A387494) asks for the longest corner walk in a grid when every revisit must immediately lead to a new vertex. The exact length in every positive dimension refutes both proposals in revision 68 and proves the earlier dimension-three formula. One entry covers the entire family.

[Paper](results/samberg-grid-walk/paper/grid-walk.pdf) · [LaTeX](results/samberg-grid-walk/paper/grid-walk.tex) · [Lean](lean/Conjectures/Samberg/) · [Independent checks](results/samberg-grid-walk/verification/review.md)

[Complete](docs/lean-status.md) · [Partial](docs/lean-status-partial.md) · [Written](docs/lean-status-written.md) · [Other partial results](docs/partial-results.md)
