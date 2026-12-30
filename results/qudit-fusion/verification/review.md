# Verification of the qudit-fusion gap

[Result](../) · [Paper](../paper/fusion.pdf) · [LaTeX](../paper/fusion.tex) · [Sources](sources.md) · [Lean modules](../../../lean/Conjectures/FusionGap/)

**The written proof resolves the sharpness question. The Lean formalization is partial.** This report summarizes independent internal checks by OpenAI Codex agents on 29–30 December 2026. Three parallel proof investigations examined the residual inequalities, geometry and determinant estimates. Separate reviewers checked the optical model, constants and matrix arguments. Further reviewers checked the strengthened bounds. Fresh readers then reviewed the assembled manuscript and its attributions independently, and a separate reviewer audited the formal statements and proofs.

## Mathematical reviews

### Optical model and normalization

The optical reviewer and the final mathematical reader checked the reduction against the source conventions. The two input pair normalizations give the unnormalized parent matrix $`C_n/d`$. A repeated output mode leaves fewer than $`d`$ rank-one summands, so the least singular value vanishes. The proof retains repeated occupations in the norm sums, including the square roots of the falling factorials.

For a positive-probability record the smallest normalized Schmidt coefficient is $`s=\sigma_{\min}(C_n)/\lVert C_n\rVert_F`$. Removing that term leaves rank at most $`d-1`$ under each product Kraus operator. Projecting a successful branch perpendicular to the remaining left support tests at least a fraction $`1/d`$ of its weight against the removed term. Trace nonincrease bounds conversion by $`ds^2`$ and the Schmidt filter attains it. Zero records contribute zero. A mixture giving a pure successful output must give that same ray on each contributing component, by positivity. The proof does not require observing a mixture label.

The corrected contribution is thus $`\sigma_{\min}(C_n)^2/d`$. Counting only scalar multiples of unitaries gives direct success. At two rails four records contribute $`1/8`$ each.

### Completion, projection and exchange

The residual test uses a common orthogonal direction for each incomplete record, with a conjugated input vector because the expansion uses ordinary transposes. The reviewers checked both signal orders. For $`D=d(d-1)`$, each nonzero completed weight occurs $`N=D(d-2)`$ times in the marked sum. Annihilation norms give the same multiplicities on repeated modes. At $`d=3`$ the residual is empty.

The three-dimensional complement exists for every residual. Zero projected weight allows a null test. Otherwise the projected test may depend on the completing index, since the upper factor in Eq. (6) does not. Commuting annihilators through the creator leaves a vanishing cross term on a full row. On a weighted square the exchange term is **twice a squared norm**. This sign and the factor two in Eq. (8) were both checked.

### Two projected planes

The matrix and geometric reviews checked the opposite signs of the determinant factors in the two test images. Compressing the positive form then yields Eq. (9), including its complex phase. The centered projector Gram matrix kills the weight vector. The minimum kernel in Lemma 5 is another Gram matrix, of weighted interval indicators, with zero rows for zero weights. Their trace pairing controls the discrepancy.

Equal totals give a one-sided discrepancy estimate on **every** subset. This justifies reversing the fixed index in Lemma 6 without assuming that the bad-index relation is symmetric. The near and far costs give $`(3+6/a)e`$ before reversal and $`(8+12/a)E_A`$ after it.

The two sampled caps admit thinning to marginal inclusion probability $`1/36`$ on the doubly good indices. The argument needs no independence between retained indices. Cramer's rule gives $`r_j f_{ij}\le16a`$ when the volume is positive. A zero volume makes the estimate immediate. Splitting the retained groups at $`P_C=\beta`$ and summing gives Eq. (14).

```math
2M\le (72a+324\beta/d)H+\frac{25+24/a}{d}E_A+\frac{9}{2\beta}E_B.
```

At $`a=1/(144D)`$ and $`\beta=1/[648(d-1)]`$ the first coefficient is $`1/D`$. The other two sum to $`6372(d-1)+25/d<6400(d-1)`$. This gives a fixed positive loss for each dimension, independent of the number of modes. Passing to suprema preserves the weak upper bound.

### Independent cap estimate and low dimensions

The appendix uses a random unit vector in complex dimension three. Its cap law has inclusion probability $`t^2/16`$ and squared diameter at most $`t`$. The reviewers checked the band bound, the geometric series and the treatment of zero products at the high threshold. This proof gives relative loss at least $`1/(32768D^3)`$ without the two-plane concentration step.

In three dimensions the symmetric tensor moment bound gives the two overlap averages $`3/5`$ and $`3/4`$. At a maximizer on the simplex the first-slot sums agree on its support. Projecting off that slot yields $`27/80`$ for the ordered volume average. The passage to sets divides by six. The final estimate includes the factor $`2^{2/3}`$ from the hollow determinant.

In four dimensions the pairing quadratic form has eigenvalues $`-1,2,2`$. The normal ordering calculation gives a lower bound of two for the squared two-pair norm. Repeated occupations contribute four times the overlap probability. The resulting bound $`L^2\le5/6`$ holds for complex amplitudes. These low-dimensional estimates are upper bounds only.

### Source and scope review

The source reviewer compared the resource assumptions and success criteria, checked the distinction between the two odd-dimensional constructions, and ran the [exact checker](../verify.py). The final text specifies the parent Schmidt supports and exact target and credits the particle-count observation in Calsamiglia, the conversion formula in Vidal and both Qian submissions. The final mathematical and source reviewers rechecked the edits and reported no outstanding correction. See the [versioned comparisons and search limits](sources.md).

## Lean scope

The main formal endpoint is `FusionGap.Marked.probability`. For arbitrary finite types of modes, outcomes and residuals, it takes a `Marked` structure for each residual and the four totals in Eq. (5). In this application $`P=L/d`$ is the corrected probability for a pure auxiliary input. The same arrays cannot be used with an arbitrarily smaller direct probability in the error identities.

```math
d\ge3,\qquad \sum_R M=d-2,\qquad \sum_R H=N,\qquad \sum_R E_A=\sum_R E_B=N(1-dP).
```

Under these conditions the theorem gives

```math
P\le\frac{1-1/[6400d(d-1)^2]}{d}.
```

The hypothesis that the data satisfy the structure fields is essential.

| Paper | Formal statement and supplied inputs |
| --- | --- |
| Lemmas 5–6 | [Plane](../../../lean/Conjectures/FusionGap/Plane.lean) takes the near and far cost estimates, equal totals and discrepancy bounds. `Plane.bad_mass` and `Plane.bad_transfer` prove the bad mass estimate and reversal. |
| Section 5, omissions | [Marked](../../../lean/Conjectures/FusionGap/Marked.lean) takes symmetry, row bounds, frame weights, determinant sums and group data. `Marked.miss_bound`, `Marked.total_mass` and `Marked.retained` prove the omitted-mass bound, the total $`2M`$ and the lower bound on retained mass. |
| Section 5, averaging | [Cluster](../../../lean/Conjectures/FusionGap/Cluster.lean) takes finite group weights, marginal estimates and the two pointwise inequalities. `Groups.threshold`, `Groups.total` and `Cover.bound` prove the split, the average and Eq. (14). |
| Section 5, conclusion | [Ceiling](../../../lean/Conjectures/FusionGap/Ceiling.lean) supplies `cover_deficit` and `plane_ceiling`. They substitute the parameters and sum over residuals. `Marked.probability` combines these results. |
| Appendix A | [Caps](../../../lean/Conjectures/FusionGap/Caps.lean), [Bands](../../../lean/Conjectures/FusionGap/Bands.lean) and [Split](../../../lean/Conjectures/FusionGap/Split.lean) use the slice inequalities and a finite cap law. They prove cap averaging, the band estimate and the low, high and band decomposition. |
| Appendix A, contradiction | [Terminal](../../../lean/Conjectures/FusionGap/Terminal.lean) and [Gap](../../../lean/Conjectures/FusionGap/Gap.lean) give the terminal scale and the contradiction. `probability_bound` proves the weaker single-cap estimate for each such family. |

The paper supplies the optical model, conversion, collision rank, marked occupation identities, Parseval and exchange calculations, Gram compression, discrepancy inputs, both sampling laws and their geometry. The passage to mixtures and suprema, two-rail construction and determinant estimates are also written proofs.

**Reuse.** Searches for qudit fusion, photonic Bell measurements, Fock operators, spherical caps, Parseval frames, Cauchy–Binet and finite sum estimates covered the shared package, [formal sources](../../../docs/lean-sources.md) and Mathlib. Matches for symmetric Fock operators in PaperLib (829bf65), beam operations in OpenAI math (0364b3e), individual measurements in Lean Pool (cd998d2) and the frame condition in TauCeti (6eb5ff9) address other statements. The proof uses the pinned Mathlib directly, including `Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul`, `pow_unbounded_of_one_lt`, `sum_geometric_two_le` and `Fintype.sum_prod_type`. No external proof code was copied.

## Checks and reproduction

The [Python verifier](../verify.py) checks all ten occupations of the two-rail splitter, the two hollow determinant expansions, scalar moment coefficients, the four-mode pair-creation norm in three expansions, the projected Gram signs and the rational arithmetic of both bounds. Every monomial in the norm identity has balanced occupations on at most four labels, so relabelling suffices. No numerical simulation is needed.

An independent reviewer built the nine modules into an empty project output directory using Lean 4.35.0 and cached Mathlib at `56a005855ea17e0b0958f73ec801ae140b0a1679`. The compiled objects matched byte for byte. Pinned `leanchecker` replayed all nine exactly once. The audit collected transitive axioms on all 256 module declarations and ran `#print axioms` on all 132 theorem entries, including generated and private ones. Of those, 113 used all three allowed axioms, nine used `propext` and `Quot.sound`, eight used only `propext` and two used none.

An additional local import check used the independently rebuilt nine modules with existing objects for the other projects. The shared audit checked 4,705 theorem entries and 1,070 other entries. A second enumeration found all 5,775 declarations including 611 private ones and all 510 required names. The only axioms were `propext`, `Classical.choice` and `Quot.sound`. The [hosted verification](https://github.com/mugar123/math/actions/workflows/lean.yml) separately builds and replays the shared project.

From the repository root with the [pinned setup](../../../docs/setup.md), run

```bash
python3 -I -B results/qudit-fusion/verify.py
scripts/compute.sh cache
scripts/compute.sh lean
cd lean
lake env lean -j1 -M12288 -DmaxRecDepth=65536 -DwarningAsError=true ../results/qudit-fusion/verification/Audit.lean
lake env leanchecker -v Conjectures.FusionGap
```

The [portable audit](Audit.lean) checks module ownership, completeness and axioms. The independent run also checked the resolved object paths. To typeset the paper, run the following in a copy of the [paper directory](../paper/).

```bash
export SOURCE_DATE_EPOCH=1798545600 FORCE_SOURCE_DATE=1
for pass in 1 2 3
do
  pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode fusion.tex
done
```

## SHA-256 receipts

For the Lean list run `export LC_ALL=C` followed by `sha256sum lean/Conjectures/FusionGap/*.lean | sha256sum` from the root. Log digests identify the particular local runs. Paths and tool versions can affect output.

| Item | SHA-256 |
| --- | --- |
| [LaTeX](../paper/fusion.tex) | `10cccf80c783ec909711b201e3ed8243cb0362c981555aa33417b18d6a18a15f` |
| [PDF](../paper/fusion.pdf) | `2e7d3dcf8d6c95c7e498ce8ada9a95f3ed99935af0f96fda0b5b1355d6321b16` |
| [Exact checks](../verify.py) | `f92fd9163e2890b0910274f6bc3909b79781ad30c72ce465a7de7b860312e770` |
| Lean source list | `a0a62e9e3873e9a0dd538a21cfc4d22d3eccaf2ce0899c6f48fbdac3895ad060` |
| [Portable audit](Audit.lean) | `dc50116011445667aa2d3d1ccb8fadb735f7e23d81bc35c02a0846d538c0ff9c` |
| Independent axiom log | `d2c6f1afbf12cfd0d5a8e7e6af5e593068928de19b0783dc59fa5ab07bf5679b` |
| Independent kernel replay log | `6b6ad3ce87af91c66722d442f617b1f115a4818e156c7a260c75be6717179d95` |
| Shared declaration enumeration | `a4331a6bc0208bbfd295c76f6896b6cc2b64ce97d400b06f051417345efba001` |
