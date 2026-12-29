# Kiefer–Wolfowitz and the Poisson corner design

**At order two it is necessary and sufficient to test the triples.** This is a statement about maximizing the Fisher information determinant over every probability vector on the binary cube. It holds when each nonempty regression coefficient is nonpositive, including zero, with any real intercept. For two predictors there are no triples, and every setting is on the support.

The Lean proofs cover two separate questions.

- [Kiefer–Wolfowitz](../../lean/Conjectures/Kahle/KieferWolfowitz.lean) relates determinant maximization, maximum variance and pointwise sensitivity. It applies to general information matrices.
- [The Poisson application](../../lean/Conjectures/Kahle/PoissonOptimal.lean) identifies the test for the actual corner design and proves its sharp cutoff. The [polynomial cutoffs](formalization.md) are independent of the optimality argument.

## What the criteria compare

Let $`X`$ be the space of settings and let each $`x`$ contribute a real positive semidefinite $`p\times p`$ matrix $`A(x)`$, with $`p>0`$. For regression, $`A(x)=\lambda(x)f(x)f(x)^\top`$. All weights are real. For finite settings the constraints are exactly $`w_x\ge0`$ and $`\sum_x w_x=1`$. For continuous information on a compact experimental space with measurable opens, every probability measure is allowed.

`Kahle.Optimal.feasible` is the convex hull of the point matrices. The information matrix is $`M=\sum_x w_x A(x)`$ or, for a probability measure, $`M=\int A\,d\nu`$. The Lean theorems below prove that the sets of attainable matrices have these descriptions. Feasibility of the candidate is explicit in the equivalence theorems.

For a nonsingular candidate the following conditions are equivalent in both settings.

1. **D-optimality.** Every feasible $`N`$ satisfies $`\det N\le\det M`$. This includes every singular competitor.
2. **G-optimality.** The candidate minimizes the maximum of $`v_M(x)=\mathop{\mathrm{tr}}(M^{-1}A(x))`$ over nonsingular designs.
3. **Exact maximum.** The largest value of $`v_M`$ is $`p`$, and some point attains it.
4. **Pointwise bound.** For every setting, $`v_M(x)\le p`$.

The G predicates require candidate invertibility. The determinant comparison uses no inverse. If at least one feasible matrix is nonsingular, `kieferWolfowitz_all` and `kieferWolfowitz_G_all` exclude singular candidates and give the corresponding equivalences for every feasible matrix. For the Poisson corner this invertibility is proved from positive intensities. No extra rank premise appears in the application.

### From the determinant to the bound and back

The following names are in `Kahle.Optimal`.

| Result | Reason |
| --- | --- |
| [`trace_le_of_max`](../../lean/Conjectures/Kahle/DetDirection.lean) | Move from M towards one point matrix B along a line segment. The exact determinant expansion gives the linear term $`\mathop{\mathrm{tr}}(M^{-1}B)-p`$ after division by $`\det M`$. The remaining term is $`t^2`$ times a polynomial. A maximum at zero bounds the right derivative by zero. |
| [`dispersion_le`](../../lean/Conjectures/Kahle/KieferWolfowitz.lean) | A bound on the point matrices extends to their entire convex hull by linearity in B. |
| [`det_le_of_trace_le`](../../lean/Conjectures/Kahle/DetBound.lean) | Put $`S=(M^{-1})^{1/2}`$. The positive semidefinite matrix $`SNS`$ has trace at most p and determinant $`\det N/\det M`$. AM–GM on its nonnegative eigenvalues bounds this ratio by one. |
| [`kieferWolfowitz`](../../lean/Conjectures/Kahle/KieferWolfowitz.lean) | These two implications give D-optimality exactly when all sensitivities are at most p. This part allows an arbitrary setting space and all finite mixtures, with no compactness hypothesis. |
| [`card_le_worst` and `kieferWolfowitz_G`](../../lean/Conjectures/Kahle/KieferWolfowitz.lean) | Every nonsingular design has maximum at least p because $`\mathop{\mathrm{tr}}(M^{-1}M)=p`$. Compactness gives a determinant maximizer attaining p. Thus the G optimum has the same value p, and both criteria select the same designs. |

The compactness argument in [`compact_hull`](../../lean/Conjectures/Kahle/CompactHull.lean) uses Carathéodory's theorem. For each allowed mixture size the image of the weight simplex times the product of the compact point set is compact. Only finitely many sizes are needed.

### Designs and support equality

- [FiniteDesign.lean](../../lean/Conjectures/Kahle/FiniteDesign.lean) proves `feasible_iff`, `finite_kieferWolfowitz`, `finite_equivalence` and `exists_finite_optimum`. The weighted average sensitivity is p by `dispersion_mean`. A smaller value at any positive weight would contradict this identity at an optimum. This gives `equality_on_support`.
- [DesignMeasure.lean](../../lean/Conjectures/Kahle/DesignMeasure.lean) proves that mixing probability measures mixes their means, that point masses realize every setting, and that the integral stays in the closed convex hull. [ProbabilityDesign.lean](../../lean/Conjectures/Kahle/ProbabilityDesign.lean) combines this with compactness to prove `feasible_measure_iff`, `measure_kieferWolfowitz` and `exists_measure_optimum`. In `equality_on_measure_support` the mean identity gives equality almost everywhere. Continuity extends it to every point of the topological support.
- [WeightedRegression.lean](../../lean/Conjectures/Kahle/WeightedRegression.lean) proves `dispersion_pointInfo`, which identifies the trace with $`\lambda(x) f(x)^\top M^{-1} f(x)`$. The regression statements are `regression_kieferWolfowitz`, `finite_regression` and `compact_regression`. Unit intensity recovers classical linear regression.

## The Poisson model at arbitrary order

The source is [Kahle, Oelbermann and Schwabe, arXiv:1510.05261v1](https://arxiv.org/pdf/1510.05261v1), Sections 2 and 3. The next steps connect the determinant definition to the ratio polynomial. The matrix names are in `Kahle.Design`.

1. A setting is a subset C of the predictors. The feature at index A is the indicator of $`A\subseteq C`$ for $`|A|\le d`$, including the empty index. `Kahle.poisson_eq` evaluates the exponential of the regression dot product from (2.1)–(2.3) as $`\lambda(C)=rP(C)`$, where $`r=\exp(\beta_\varnothing)>0`$.
2. In [CornerOptimal.lean](../../lean/Conjectures/Kahle/CornerOptimal.lean), `mass_mem` verifies Definition 3.1. Each of the p support points gets mass $`1/p`$ and every other point gets zero. `fisher_eq` gives (2.4) for arbitrary weights. At the corner, `fisher_mass` proves the factorization $`\displaystyle M=\frac1p H^\top\mathop{\mathrm{diag}}\big(\lambda(B)\big)H`$. Here H is the inclusion matrix on subsets of cardinality at most d. [CornerMatrix.lean](../../lean/Conjectures/Kahle/CornerMatrix.lean) proves $`\det H=1`$ by block triangularity. It follows that M is invertible.
3. `corner_iff_leverage` applies the finite equivalence theorem. The bound becomes one after division by p. On support `leverage_on` gives equality. Off support, [Inclusion.lean](../../lean/Conjectures/Kahle/Inclusion.lean) and `back_solve` solve $`H^\top q=f(C)`$ by alternating sums on inclusion intervals. The coordinates vanish outside C. For $`B\subseteq C`$ they equal $`(-1)^{d-|B|}\binom{|C|-|B|-1}{d-|B|}`$.
4. `leverage_sum` and `leverage_off` now give the normalized quadratic form $`\sum_B q_B^2\,\lambda(C)/\lambda(B)`$. This uses every factor in the support intensity, including both singleton factors for a pair. The intercept cancels. In [PoissonOptimal.lean](../../lean/Conjectures/Kahle/PoissonOptimal.lean), `Kahle.poisson_dOptimal_iff` gives the exact equivalence with the corrected ratio inequalities for arbitrary real coefficients.

### Cutoff and counterexample

The following results are in `Kahle`. The [Lean source](../../lean/Conjectures/Kahle/PoissonOptimal.lean) gives each predicate and proof. The first two signatures display the implicit parameters.

**Lean excerpt**

```lean
theorem dOptimal_iff_triples {k : ℕ} {r : ℝ} {μ : Finset (Fin k) → ℝ}
    (hk : 2 ≤ k) (hr : 0 < r) (hμ : Admissible 2 μ) :
    CornerDOptimal 2 (intensity r 2 μ) ↔
      ∀ C : Finset (Fin k), C.card = 3 → value .ratio 2 μ C ≤ 1

theorem dOptimal_finite {d : ℕ} (hd : 1 ≤ d) :
    ∃ c, d + 1 ≤ c ∧ DCutoff d c ∧ StrictDCutoff d c

theorem dOptimal_sharp :
    IsLeast {c | DCutoff 2 c} 3 ∧ IsLeast {c | StrictDCutoff 2 c} 3
```

`dOptimal_iff_sensitivity` and `dOptimal_iff_triple_sensitivity` link to the original order-two calculation. `poisson_dOptimal_triples` gives the criterion in the log coefficients. The reduction to triples uses nonpositive coefficients for the nonempty features. The intercept is unrestricted. The more general all-layer characterization does not require the nonpositivity condition.

`DCutoff` and `StrictDCutoff` require equivalence between the full determinant comparison and just the sensitivity tests with $`d<|C|\le c`$. The quantifiers range over all predictor counts at least d, all allowed parameter vectors and all positive intercepts. For every natural c, `dCutoff_iff` and `strictDCutoff_iff` identify these predicates with the respective ratio cutoffs. This transfers both sufficiency and minimality.

The distinction from the printed product matters even on three predictors. With the intercept factor one and all six nonempty factors equal to $`2/3`$, the printed test gives $`640/729`$ and the normalized sensitivity gives $`1000/729`$. In `printed_passes_but_suboptimal` Lean proves that all printed tests pass **and** that another probability vector strictly increases the determinant. Thus the cutoffs five and seven apply to their respective printed systems. Three is the sharp cutoff for the D-optimality test.

Section 3 of the [paper](paper/redundancy.pdf) gives an explicit improving design. It assigns $`19/140`$ to each of the seven support points and $`1/20`$ to the triple. The [arithmetic check](check.py) constructs both Fisher matrices from the settings and verifies the determinant ratio $`980953664731/933120000000>1`$ by rational elimination. The specified weights and ratio are a separate calculation from the Lean existence proof.

See the [verification commands](formalization.md#reproducing-the-checks), [independent reviews](verification/review.md) and [source record](verification/sources.md).
