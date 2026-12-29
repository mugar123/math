# Mathematical and computational review

## Original manuscript review at 5538afc

Three parallel native OpenAI assistant subagents developed separate approaches to the source problem: disjoint-block bounds and AM–GM coefficient comparisons; a deletion-product comparison by concavity; and a deletion comparison based on constraints on subsets of three and five. The final paper uses the first route and an exact rational witness. Two separate reviewers, not the proof authors, independently checked the original statement, quantifiers, disjoint-block proof, coefficient bounds, exceptional size-six argument, induction, and exact rational witness. Both passed the full normalized result. They also checked the intercept issue and the difference between the printed polynomial and the actual intensity ratios. No unresolved gap was found in the written normalized statement.

The scope is internal mathematical review, not external journal peer review. That manuscript distinguished the ratio polynomial and left its least cutoff open. The new [formalization](../formalization.md) covers the supplementary proofs.

## Arithmetic checks at 5538afc

- `python3 -I -B results/kahle-poisson-redundancy/check.py`: exact rational computations and integer bounds.
- Lean 4.35.0, commit `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`: `lean lean/Conjectures/Kahle/Constants.lean` exited 0 locally. All 24 declarations printed by the axiom audit depend on no axioms. Source SHA256: `6125a4a39e3b1c2a54edc43b4a8b4136da8bfaff02aa726c759f50e37a497f80`. The finite checks cover the rational witnesses, coefficient constants and formula distinction. At this revision the induction was written only.
- Manuscript uses the existing project paper template and is compiled to PDF.

The discovery and separate reviews used native assistant subagents, with no external proof submission. See [prior-art record](sources.md) for limitations.

## Independent checks of the three sharp results

The [proof map](../formalization.md) gives the exact statements, source interpretation and commands. The base revision was `5538afc0dc7c5aea3506a651d60ba91a1a1dbac0`. We compared [arXiv:1510.05261v1](https://arxiv.org/pdf/1510.05261v1) with the project manuscript and the supplementary note. The proof authors and reviewers worked independently.

**Mathematical audit.** An independent reviewer checked the disjoint-block contraction, deletion multiplicities, signed coefficients and sharpness examples. The reviewer also checked the alternative AM–GM bounds, verified the numerical tables by exact rational arithmetic and compared the full information matrix with the sensitivity formula at 60 settings using distinct parameters. The small negative constant coefficients in the ratio argument at sizes four and five are covered by the singleton and pair contributions. No gap was found in the three stated cutoff arguments.

**Statement audit.** A second reviewer read back the Lean definitions, endpoints and dependencies against the source. They confirmed that the quantifiers cover every allowed predictor count, assignment and natural cutoff. In the literal case the property being minimized quantifies over all admissible intercepts. The reviewer independently checked the original products on all 158 tested subsets across the four witnesses. They found no additional hypothesis or weakened statement.

**Source distinction.** The normalized sharp result concerns the convention of Example 3.4. Leaving the intercept negative in the printed equation invalidates cutoff five. The proof of Theorem 3.3 uses individual parameters where the matrix calculation requires the full support intensities. A pair brings in the two singleton factors as well. The formalized triple gives opposite decisions for the two tests. The first verification stopped at sensitivity. The [later verification](../optimality.md) proves the equivalence theorem and applies it to the determinant comparison.

## Initial local verification of the cutoff proofs

The toolchain is Lean `4.35.0` at `eb6cafb7290e8bd5f2937522d8d804f58f02bafc` with the unchanged Mathlib revision `56a005855ea17e0b0958f73ec801ae140b0a1679`. The project build directory was set aside before the shared rebuild. External dependencies used their pinned cache.

- The original Python exact arithmetic verifier passed. The original 24 Lean comparisons remain unchanged.
- The shared `scripts/verify_lean.sh` build and audit passed for 778 project theorems and 229 other declarations. The pinned `leanchecker` replayed every one of the 27 registered proof modules, including all 20 Kahle modules. Lake also printed advisory messages about legacy imports of module-system Mathlib files.
- All 70 explicit `#print axioms` checks in [Cutoffs.lean](../../../lean/Conjectures/Kahle/Cutoffs.lean) gave `[propext, Classical.choice, Quot.sound]`, including the three least-cutoff theorems, general finite cutoff, parameter transformations, witness bridges and matrix calculation.
- The [target verifier](../verify_lean.sh) recompiled all 20 Kahle modules with warnings treated as errors and replayed all 20 successfully. Its audit covered all 512 declarations, including 438 theorems and 87 private declarations. The elaborated `#check`, `#print` and `#print axioms` outputs matched all 70 required names. A separate `#print axioms` run covered every public theorem in the sources. The 137 new theorems use only the three permitted axioms. The original 24 use none.
- A third independent reviewer verified the import graph, source hashes, pinned dependencies, registration, theorem readbacks and both replays against the completed logs. The SHA-256 of the local target receipt was `17cea889a6627a8a504931a51deb596873fc2612e3e001e0c39632dd71e5f113`.
- All 55 Python verification-script tests passed.

## Independent reviews of Kiefer–Wolfowitz and D-optimality

The [D-optimality guide](../optimality.md) maps the statements to the statistical model. Parallel proof authors worked on the two determinant implications, the probability-measure construction, inclusion inversion and the application. Reviewers independently examined the argument, its interpretation and the verification.

**Equivalence theorem.** A reviewer checked the right derivative along mixtures, the determinant comparison by AM–GM, the convex hull argument and support equality. The G predicates explicitly require a nonsingular candidate. Given one nonsingular design, `kieferWolfowitz_G_all` covers every feasible candidate. The reviewer also computed the determinant and sensitivity for 992 rational weight vectors across two small regression problems. These included pure designs with singular information and an optimum with a zero weight.

**Poisson application.** A separate reviewer compared the formal definitions with (2.1)–(2.4), Definition 3.1 and the proof in Section 3.1 of the source. They confirmed the quantification over all probability vectors, the all-order inclusion inversion and the equivalences between the determinant and ratio cutoffs. The 161 earlier public theorem signatures and model definitions were preserved.

For an additional check the reviewer inverted information matrices by exact rational elimination. The 42 models included factors above one. All 642 sensitivities agreed with the formulas, including 384 on support and 258 outside it. In the example with six factors equal to $`2/3`$, assigning mass $`19/140`$ to each of the seven support points and $`1/20`$ to the triple gives a determinant ratio of $`980953664731/933120000000>1`$. This specific vector is a supplemental calculation. Lean proves the existence of a strict improvement directly from Kiefer–Wolfowitz.

Both reviews found no unresolved mathematical or statement discrepancy. The example explains why interpreting the printed equation as a determinant test would have given an incorrect conclusion.

## Local verification of the optimality extension

The pinned Lean, Mathlib and dependency revisions, the initial 24 comparisons and the project's instruction files are unchanged. The extension adds 12 proof modules and factors common matrix arguments out of the previous order-two proofs. The original polynomial proof requires no optimality premise.

- After setting aside the project build objects, the [shared verifier](../../../scripts/verify_lean.sh) built the registered sources and checked 899 project theorems and 259 other declarations. It replayed 39 of 39 registered modules with the pinned kernel checker. The shared Lake build gave advisory messages about legacy imports of module-system files.
- The [target verifier](../verify_lean.sh) independently compiled all 32 modules imported by `Conjectures.Kahle.PoissonOptimal`, including the root, with warnings treated as errors. It audited 663 declarations, including 559 theorems and 107 private declarations. All 145 required names were present, including all 75 public theorems added for this extension. No axiom outside `propext`, `Classical.choice` and `Quot.sound` was found.
- The scoped kernel replay passed for all 32 modules. The receipt contains 34 successful command records and 38 matching input digests. Its SHA-256 is `2a191c4ca02ecf0641c8e7311207168b215d954b97f2d58360feb6d712581793`.
- The explicit `#check`, `#print` and `#print axioms` outputs matched all 145 required names. All 70 previously required signatures matched their earlier elaborated output byte for byte. The supplementary axiom readback covered all 236 public theorems. The original 24 use no axioms and the other 212 use only the permitted three.
- The exact arithmetic check and all 55 verification-script tests passed.
- The independent verification reviewer matched both import graphs, all nine dependency revisions, the receipts, the declaration inventory, the printed results and both replays. The SHA-256 of the shared verification log is `9b5253b10b0d34fb2b5739d643364d55676799e4d268e4fba6fb7710a6c4d8d5`.

## Hosted verification

The [checks for PR #10](https://github.com/mugar123/math/pull/10/checks) run the [shared Lean verifier](../../../.github/workflows/lean.yml), the arithmetic checks and the documentation checks. The module counts and hashes above refer to the local runs. After [PR #9](https://github.com/mugar123/math/pull/9) the shared replay includes 77 registered modules.

## Revised paper

The [paper](../paper/redundancy.pdf) now includes all three cutoffs, Kiefer–Wolfowitz and the Poisson application. Its Lean references point to [the verified sources at 6db5e32](https://github.com/mugar123/math/tree/6db5e3289d22159444a081992fd91052d63a3cc6/lean/Conjectures/Kahle). The [hosted replay at that revision](https://github.com/mugar123/math/actions/runs/52498797034) passed for all 77 modules, including the 32 Kahle modules.

Independent internal reviewers compared the revised statements with the preprint and Lean, checked the deletion arguments and both parameter domains, and confirmed the distinction between the determinant test and the printed equation. Direct evaluation verified all 115 eligible subsets in the two examples of Section 7. The review also covered the singular determinant competitors in Theorem 2 and the unrestricted coefficients in the full criterion of Theorem 3.

The [extended arithmetic check](../check.py) passed locally. It verifies both rows of the table, the small-size coefficient bounds and the explicit determinant comparison of Section 3. It computes the determinants by rational elimination on the two information matrices. Lean proves the existence of a strict improvement independently. The [LaTeX source](../paper/redundancy.tex) compiled twice with pdfLaTeX, and all seven pages were visually inspected. See the [reproduction commands](../README.md#reproducing-the-paper).
