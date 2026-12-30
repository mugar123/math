# Project history

Added the shared research infrastructure while keeping the independent packages for Erdős 688 and Erdős 810. No mathematical claim was promoted by this change.

The historical withdrawals mentioned in the imported bibliography belong to [the upstream collection](https://github.com/1337isnot1337/solved-conjectures/blob/1bd45cfaf4303a400273f7f3372e959df70439a0/HISTORY.md).

## 30 December 2026

[Linear-optical qudit fusion](results/qudit-fusion/) settles the attainability question of Üstün and Gullans at the minimum ancillary photon count. A uniform gap above dimension two holds even with optimal stochastic local conversion. The exact higher-dimensional optima remain open. The result enters at rank four, between the sharp redundancy thresholds for Poisson designs and Samberg’s grid walk.

## 29 December 2026

Catalogue maintenance: unified the ranked results and unranked open investigations in one field-labelled index, standardized result landing pages, and grouped check and source documentation under each result’s verification directory. Preserved the mathematical artifacts, instructions, rankings and proof scope.

[Samberg’s grid walk](results/samberg-grid-walk/) is the first ranked resolution. A sharp bound and an explicit construction determine the maximum in all dimensions. The paper corrects both conjectures in revision 68 of A387494. The shared Lean package verifies the result and its equivalence to a step-by-step checker.

[Kahle–Oelbermann–Schwabe redundancy](results/kahle-poisson-redundancy/) resolves the 2015 normalized polynomial conjecture, including the sharp cutoff five. The written proof was independently reviewed and finite arithmetic checked in Lean. Inserted ahead of Samberg because it resolves a decade-old unbounded family of algebraic-statistics inequalities rather than a recently posed walk formula.

[The maximum number of induced paws](results/paw-inducibility/) settles von Brömssen’s multiplicity prediction and the table in A352667. The proof removes the large-order threshold for the extremal structure and gives all equality cases. The entry ranks first for its exact classification over all finite hosts and its quantitative exclusion of even a single triangle in the complement at orders above ten.

[Simultaneous violations of Wigner and quadrature entropy bounds](results/joint-entropy/) answers the one-state question left open by Walborn and Cerf. The proof classifies the covariances and gives the sharp low-energy asymptotic. Lean verifies the explicit witness and the construction throughout the admissible region. The entry ranks second for its scope across all one-mode covariances and its quantitative consequences. The two individual failures were known.

The [Kahle formalization](results/kahle-poisson-redundancy/formalization.md) extends the 24 arithmetic checks to arbitrary finite predictor sets and real parameters. It proves all three sharp cutoffs, uniform finite redundancy at every positive order, and the order-two sensitivity identity. The catalogue retains the existing entry at rank three.

The [D-optimality proof](results/kahle-poisson-redundancy/optimality.md) formalizes Kiefer–Wolfowitz and applies it to the Poisson corner design at every order. The corrected ratio test has sharp cutoff three at order two for nonpositive nonempty log coefficients. A determinant counterexample separates it from the printed equation.

The [revised Poisson corner-design paper](results/kahle-poisson-redundancy/paper/redundancy.pdf) brings the three sharp cutoffs and the Kiefer–Wolfowitz argument together. It gives explicit weights for an improving design on three predictors. The [arithmetic verifier](results/kahle-poisson-redundancy/check.py) now checks the determinant ratio and both rows of the sharpness table.

The [joint entropy revision](results/joint-entropy/) completes the Lean proofs of both theorems, including the sharp low-energy constant for the smaller deficit. It tightens both certified example margins and makes the overlaps with He, Van Herstraeten, Cerf, Chabaud, Walborn and Lian explicit. The [source investigation](results/joint-entropy/verification/sources.md) distinguishes the simultaneous conclusions from earlier single-inequality results. The existing entry stays at rank two.

The [joint entropy paper](results/joint-entropy/paper/joint.pdf) now credits [Zixuan He](https://worldresearchstate.com/research/papers/WRS-P000009/v/1/) for the sharp marginal entropy bound at fixed covariance. The simultaneous result preserves that optimum while requiring strict violation of the Wigner entropy bound.
