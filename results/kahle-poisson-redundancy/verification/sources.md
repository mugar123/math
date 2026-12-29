# Prior art and exact target

Checked 29 December 2026 UTC, before attempting the conjecture and again after the proof.

- Primary source: [arXiv:1510.05261v1](https://arxiv.org/pdf/1510.05261), pp. 6–8, Theorem 3.3, equation (3.1), Conjecture 3.5, Remark 2.6. Source journal citation: [Journal of Algebraic Statistics 7 (2016), 29–44](https://doi.org/10.18409/jas.v7i1.43). The IIT repository indexed the journal version and printed formulas; direct PDF access failed. The exact target and numbering in this result are the preprint version.
- [Kahle 2016 conference follow-up](https://arxiv.org/abs/1605.00265) explicitly addresses Question 3.7 on other saturated designs, not Conjecture 3.5.
- [Graßhoff, Holling and Schwabe](https://arxiv.org/abs/1810.03893) treats the no-interaction model and mentions failure of cutoff four for interactions, not the general redundancy or sharp cut-off proof.
- [Freise et al.](https://arxiv.org/abs/2006.04656) concerns continuous predictor regression designs; [Kahle, Röttger and Schwabe](https://arxiv.org/abs/1901.02375) addresses Bradley–Terry designs. These are distinct statements.
- Searches on exact arXiv ID, title, DOI, authors, “Rasch Poisson corner design interaction redundancy”, “c(2)=5 Poisson regression”, and conjecture statement number in GitHub code, issues and PRs, OEIS, arXiv, web and indexed mathematical/AI result registries (including Zenodo, figshare, Hexagon, aiXiv, Palomar, Omega, Open Math Agents, MathDB, Prove2Me, Conjectures.io and EulerSolve) produced no exact prior proof or active claim located. Global code hits on the numerical arXiv ID were unrelated or bibliographic. Source authors' publication lists and an accessible citation index were checked. Direct comprehensive forward-citation and registry APIs were not accessible; non-default/private/unindexed repositories cannot be exhaustively ruled out. This is a bounded novelty check, not a proof of absolute priority.
- Both branches of this repository, catalogue, issues and PRs were inspected. No overlapping exact target found. The result is distinct from the existing OEIS grid-walk entry and the two Erdős investigations.

The source's printed polynomial and intensity-ratio formula are not identical, as explained and exactly checked in the paper. We resolve the normalized printed conjecture in its full stated generality and separately refute the cutoff-five claim if the printed intercept is left strictly below one.

## Lean sources for the verification

The shared package at `5538afc0dc7c5aea3506a651d60ba91a1a1dbac0` and the Kahle review branch had the original [integer checks](../../../lean/Conjectures/Kahle/Constants.lean). The research branch had no general Kahle proof. The checks were retained, including the normalized and literal numerators and the strict comparisons. The [formalization guide](../formalization.md) explains the real-valued reductions.

The direct dependencies come from pinned Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. In particular we reused `Finset.card_powersetCard`, `Finset.card_filter_powersetCard_subset`, `Nat.cast_choose_two`, `Nat.choose_le_pow`, `Finset.prod_le_prod_of_subset_of_le_one₀`, `Real.geom_mean_le_arith_mean`, `one_add_mul_le_pow`, `tendsto_pow_const_mul_const_pow_of_lt_one`, `Matrix.BlockTriangular.det` and `Matrix.mul_nonsing_inv`. No external proof files or extra package dependencies were added.

A bounded code search on 29 December 2026 used the public identifiers `1510.05261`, `Oelbermann` and `Poisson corner design` across Mathlib, TauCeti, Formal Papers, OpenAI Math, CSLib Frontier, Lean Pool, Formal Conjectures, Open Math Agents, Principia Math and Formalpedia. The first two searches returned no matches and the third returned unrelated results. The GitHub issue search was rate-limited. These checks address reuse and make no claim of priority for the extensions.

## Sources for Kiefer–Wolfowitz and the determinant comparison

The classical reference is J. Kiefer and J. Wolfowitz, [The Equivalence of Two Extremum Problems](https://doi.org/10.4153/CJM-1960-030-4), *Canadian Journal of Mathematics* **12** (1960), 363–366. The [guide](../optimality.md) states the exact setting, including the positive semidefinite matrix version. The Poisson definitions follow [arXiv:1510.05261v1](https://arxiv.org/pdf/1510.05261v1), equations (2.1)–(2.4), Definition 3.1 and the inclusion calculation in Section 3.1.

The initial formalization of the cutoffs established the order-two sensitivity identity. A search of the shared package and pinned Mathlib for `KieferWolfowitz` and `DOptimal` found no equivalence proof there. The extension retains the polynomial statements and specializes a common inclusion-matrix proof to order two.

Code searches for `Wolfowitz`, `DOptimal`, `det_one_add_smul` and `trace_eq_sum_eigenvalues` across the collections listed above located two relevant independent formalizations.

- [PaperLib at 829bf655](https://github.com/google-deepmind/formal-papers/blob/829bf655c57354b315b04986a4be2a6d4e7388a4/PaperLib/Statistics/OptimalDesign/KieferWolfowitz.lean), Lean 4.37.0, proves a regression criterion for finite-support designs and uses Carathéodory for existence.
- [CSLib Frontier at bd7b850d](https://github.com/cslib-community/cslib-frontier/blob/bd7b850d4a573d3cf05d996260e8885821e6407d/CslibFrontier/Foundations/LinearAlgebra/Matrix/KieferWolfowitz.lean), Lean 4.38.0-rc2, proves a finite weighted Gram-matrix equivalence including the G criterion and support equality.

We consulted their statements and methods. Both use additional library modules and later Lean versions. The proof here uses the pinned package alone and treats arbitrary positive semidefinite contributions and probability measures directly. For compactness we take a finite union over possible mixture sizes. No code or axioms from either external collection were added.

The Mathlib revision remains `56a005855ea17e0b0958f73ec801ae140b0a1679`. The main reused results are `Matrix.det_one_add_smul`, `CFC.sq_sqrt`, `Matrix.IsHermitian.trace_eq_sum_eigenvalues`, `Matrix.IsHermitian.det_eq_prod_eigenvalues`, `Real.geom_mean_le_arith_mean`, `eq_pos_convex_span_of_mem_convexHull`, `AffineIndependent.card_le_finrank_succ`, `convexHull_range_eq_exists_affineCombination`, `Convex.integral_mem`, `ContinuousLinearMap.integral_comp_comm`, `MeasureTheory.Measure.support_subset_of_isClosed`, `Matrix.trace_vecMulVec` and `Int.alternating_sum_range_choose_eq_choose`.
