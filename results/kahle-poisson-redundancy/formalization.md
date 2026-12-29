# Three sharp cutoffs for the Poisson corner-design inequalities

The least cutoff at interaction order two depends on the expression being tested. The [Lean results](../../lean/Conjectures/Kahle/Cutoffs.lean) prove the following for **both** nonempty parameter domains, $`(0,1]`$ and $`(0,1)`$.

| System | Formal value on a test set | Least cutoff | Theorem in `Kahle` |
| --- | --- | ---: | --- |
| Normalized printed polynomial F | `value (.printed 1) d μ C` | **5** | `normalized_sharp` |
| Corrected intensity ratio H | `value .ratio d μ C` | **3** | `ratio_sharp` |
| Literal printed polynomial G | `value (.printed r) d μ C` | **7** uniformly over $`0<r<1`$ | `literal_sharp` |

For **every** $`d\ge 1`$, `finite_cutoffs` gives one finite cutoff for all six predicates at once. The result gives no least value for higher orders. Seven is the least uniform bound for G. The proof of necessity uses a particular intercept.

## The exact statements

The identifiers below are in the namespace `Kahle`. The following signatures are from [Cutoffs.lean](../../lean/Conjectures/Kahle/Cutoffs.lean), with the implicit interaction order displayed.

**Lean excerpt**

```lean
theorem finite_cutoffs {d : ℕ} (hd : 1 ≤ d) :
    ∃ c : ℕ, d + 1 ≤ c ∧
      NormalizedCutoff d c ∧ RatioCutoff d c ∧ LiteralCutoff d c ∧
      StrictNormalizedCutoff d c ∧ StrictRatioCutoff d c ∧ StrictLiteralCutoff d c

theorem normalized_sharp :
    IsLeast {c | NormalizedCutoff 2 c} 5 ∧ IsLeast {c | StrictNormalizedCutoff 2 c} 5

theorem ratio_sharp :
    IsLeast {c | RatioCutoff 2 c} 3 ∧ IsLeast {c | StrictRatioCutoff 2 c} 3

theorem literal_sharp :
    IsLeast {c | LiteralCutoff 2 c} 7 ∧ IsLeast {c | StrictLiteralCutoff 2 c} 7
```

[Basic.lean](../../lean/Conjectures/Kahle/Basic.lean) uses `Finset (Fin k)` and a real function on those sets. `Admissible` restricts only nonempty indices of size at most d. `Strict` changes their upper bound to a strict inequality. `P` multiplies every eligible nonempty factor, including on small sets, and `P_empty` proves the empty product equals one. In `value` the summation indices include the empty set. When $`m>d\ge j`$, the natural subtractions in `W` give the intended arguments of the binomial coefficient. The result is cast to the reals before squaring.

`Sufficient` quantifies over all $`k\ge d`$ and all admissible assignments. It assumes the weak inequality for each set with $`d<|C|\le c`$ and concludes it for each set with $`|C|>d`$. `StrictSufficient` keeps both comparisons weak and changes only the parameter domain. Neither predicate restricts c. `LiteralCutoff` and `StrictLiteralCutoff` quantify over the entire open unit interval inside the predicate. `normalized_finite`, `ratio_finite` and `literal_finite` give the individual existence theorems.

## Reading the source

The reference is [Kahle, Oelbermann and Schwabe, arXiv:1510.05261v1](https://arxiv.org/pdf/1510.05261v1), equations (2.3), (2.4) and (3.1), Remark 2.6, Example 3.4 and Conjecture 3.5. The [original manuscript](https://github.com/mugar123/math/blob/5538afc0dc7c5aea3506a651d60ba91a1a1dbac0/results/kahle-poisson-redundancy/paper/redundancy.tex) proves the normalized case. The [revised paper](paper/redundancy.pdf) includes the two additional sharp cutoffs and the proof of the D-optimality criterion.

- [Source.lean](../../lean/Conjectures/Kahle/Source.lean) defines `equation31` as the product with exactly B erased. `printed_factor` and `equation31_eq` prove that erasing the empty index gives $`P(C)`$, while erasing a nonempty index gives $`rP(C)/\mu_B`$. Example 3.4 takes $`r=1`$.
- [Regression.lean](../../lean/Conjectures/Kahle/Regression.lean) states `printedBeta` directly in the regression coefficients. The exponential and logarithm substitutions in `betaCutoff_iff` work in both directions. `normalized_beta_sharp` sets the log intercept to zero as in Remark 2.6. `literal_beta_sharp` allows every negative log intercept, the literal all-negative reading of Conjecture 3.5. These yield five and seven respectively. `beta_finite` covers every positive interaction order.
- In the model the intensity at B is $`rP(B)`$. `exp_intensity`, `intensity_eq`, `intensity_cancel` and `ratio_eq_intensities` establish the full product and the cancellation of r. At a pair the support diagonal needs both singleton factors as well as the pair parameter. The diagonal using individual parameters in the proof of Theorem 3.3 does not in general give the asserted equality on support. The matrix proof below uses the intensities in (2.4).

## Proof map

### All orders

[Blocks.lean](../../lean/Conjectures/Kahle/Blocks.lean) uses a common block size $`d+2`$. The empty summand has weight $`(d+1)^2\ge4`$, so a constrained block has product at most one quarter. `index_product_le` bounds each term after cancellation by the product on the complement of B, before applying the binomial weight. Successive set differences pack disjoint blocks there. The nonempty factor families are disjoint, and the unused factors are at most one. Grouping by index size gives `blocks_bound`.

```math
\mathrm{value}(C)\le (d+1)m^{2d}
\left(\frac14\right)^{\lfloor(m-d)/(d+2)\rfloor}.
```

[BlocksDecay.lean](../../lean/Conjectures/Kahle/BlocksDecay.lean) proves eventual decay in the block count. `uniform_finite` chooses a cutoff at least $`d+2`$ before the form, intercept, predictor count and assignment.

### Order two

[Deletion.lean](../../lean/Conjectures/Kahle/Deletion.lean) proves `P_two`, `P_pair`, `value_printed` and `value_ratio` by splitting into empty, singleton and unordered-pair layers. `Z_mono` compares a deletion ratio in a subset with the same ratio in the ambient set. `Z_prod` telescopes these ratios to control the reciprocal product. [Products.lean](../../lean/Conjectures/Kahle/Products.lean) identifies every factor incident to a vertex and proves the precise multiplicities in the product of all deletions.

**H.** [Ratio.lean](../../lean/Conjectures/Kahle/Ratio.lean) applies the triple test to the opposite pair for each deleted vertex. On a triple, the sum of reciprocal ambient deletion ratios is at most one. Summing $`z\ge6-9/z`$ gives a sum of ratios at least nine. The second opposite-pair estimate controls the full triple expression. Summing over deletions counts a vertex $`m-1`$ times and a triple $`m-3`$ times. The final signed polynomial in $`m-4`$, $`X-m`$ and $`Y-\binom m2`$ has nonnegative coefficients and constant eight. This includes the exceptional constant coefficients at four and five. `ratio_deletion` proves strict domination by the mean, `ratio_strict` proves the strict bound above three, and `ratio_upper` gives the implication.

**F and G.** [PrintedEstimate.lean](../../lean/Conjectures/Kahle/PrintedEstimate.lean) proves estimate (3) of Section 6 with the actual roots in `Printed.estimate_roots` and the size-six surplus $`101/15`$ in `Printed.six_surplus`. [Thresholds.lean](../../lean/Conjectures/Kahle/Thresholds.lean) proves the discrete decreasing-power comparison by Bernoulli's inequality. [Manuscript.lean](../../lean/Conjectures/Kahle/Manuscript.lean) derives (4) in `Printed.thresholds` and proves `manuscript_deletion` and `manuscript_local` using only tests within the given set.

The upper-bound endpoints also have a shorter derivation. [PrintedBounds.lean](../../lean/Conjectures/Kahle/PrintedBounds.lean) and [Printed.lean](../../lean/Conjectures/Kahle/Printed.lean) use AM–GM on four-point subsets for F and five-point subsets for G. The lower means $`7/3`$ and $`2`$ propagate by averaging over deletions. The weaker fixed mean still leaves a surplus of at least $`4/3`$ at six points for F. Strong induction gives `normalized_upper` and `literal_upper`.

### Sharpness and the distinction between tests

[Symmetry.lean](../../lean/Conjectures/Kahle/Symmetry.lean) reduces the witness values on **each** set to its cardinality. `scalar_num` and `scalar_unnum` prove the denominator identities for the [original integer checks](../../lean/Conjectures/Kahle/Constants.lean). [Witnesses.lean](../../lean/Conjectures/Kahle/Witnesses.lean) proves positivity, strict upper bounds on all parameters, strict success on all tested proper subsets, and failure on the full set. [Table.lean](../../lean/Conjectures/Kahle/Table.lean) also proves both rows of the table in Section 7 as exact floors of one million times the real values.

| Theorem | Predictors | Intercept factor | Singleton | Pair | Sizes passing strictly | Size failing |
| --- | ---: | --- | --- | --- | --- | ---: |
| `normalized_witness` | 5 | 1 | 9/25 | 499/500 | 3, 4 | 5 |
| `ratio_witness` | 3 | cancels | 2/3 | 2/3 | no smaller tests | 3 |
| `six_witness` | 6 | 1/1000 | 480/1000 | 990/1000 | 3, 4, 5 | 6 |
| `seven_witness` | 7 | 1/1000 | 464/1000 | 999/1000 | 3, 4, 5, 6 | 7 |

`triple_distinction` gives **640/729** for F and **1000/729** for H on the same triple. `Witness.excludes` covers every smaller natural cutoff, including zero. The resulting lower bounds hold on the strict domain and hence also on the larger domain. Symmetry is absent from the upper bounds.

### Statistical meaning

[MatrixSupport.lean](../../lean/Conjectures/Kahle/MatrixSupport.lean) uses row and column indices of size at most two. `support_det` gives determinant one. `coordinates_solve` solves the transposed system. On support `coordinates_support` gives a basis vector. Off support `coordinates_off` gives zero outside the test set and the signed values $`1,2-m,\binom{m-1}{2}`$ for pairs, singletons and the empty set.

[Matrix.lean](../../lean/Conjectures/Kahle/Matrix.lean) starts at the stated uniform corner information matrix. `information_isUnit` proves invertibility, `sensitivity_sum` computes the normalized quadratic form, `sensitivity_support` proves equality to one and `sensitivity_off` identifies H. `sensitivity_test` gives the unscaled comparison with the support size. `sensitivity_triples` in [Cutoffs.lean](../../lean/Conjectures/Kahle/Cutoffs.lean) reduces the universal sensitivity test to the triples, for every positive intercept.

The [Kiefer–Wolfowitz proof and application](optimality.md) establish the connection with determinant maximization in Lean. In [PoissonOptimal.lean](../../lean/Conjectures/Kahle/PoissonOptimal.lean), `corner_information` identifies the original order-two matrix with the information of the actual probability vector. `dOptimal_iff_triples` and `dOptimal_sharp` prove the triple criterion and its minimality. The general ratio formula and finite D-optimality cutoff also hold at arbitrary positive order on the specified parameter domain. The polynomial proofs are independent of this step.

## Reproducing the checks

Use the [shared package](../../docs/formalization.md) from the repository root with its pinned Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Run the jobs sequentially.

```bash
python3 -I -B results/kahle-poisson-redundancy/check.py
scripts/compute.sh cache
scripts/compute.sh lean
flock "$(git rev-parse --git-common-dir)/math-compute.lock" nice -n 19 ionice -c3 \
  results/kahle-poisson-redundancy/verify_lean.sh
```

The [last command](verify_lean.sh) runs `scripts/verify_lean_target.py` on `Conjectures.Kahle.PoissonOptimal`. Every theorem in the explicit `#print axioms` checks in `Cutoffs.lean` and `PoissonOptimal.lean` is a required declaration. It recompiles the entire local import closure with warnings treated as errors, checks every declaration including private ones, and replays the closure with the pinned `leanchecker`. It writes `signatures.log`, `proofs.log`, `axioms.log`, `audit.log`, `replay.log` and `receipt.json` under `.local/kahle/`. The shared check separately validates the package roots, [axiom requirements](../../lean/ProofAudit.lean) and [full kernel replay registry](../../scripts/verify_lean.sh).
