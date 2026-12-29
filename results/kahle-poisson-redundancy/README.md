# Finite redundancy in the Poisson corner-design inequalities

**Field:** Algebraic statistics · Optimal design · **Result:** Resolved · **Verification:** ✅ Full Lean verification

The corner-design inequalities admit a finite cutoff at every positive interaction order. At order two, the sharp cutoffs are five for the normalized polynomial, three for the intensity ratios and seven for the free negative log intercept.

## Artifacts

- [Research paper (PDF)](paper/redundancy.pdf) · [LaTeX source](paper/redundancy.tex)
- [Lean source](../../lean/Conjectures/Kahle/)
- [Claim-by-claim formalization map](formalization.md)
- [D-optimality supplement](optimality.md)
- [Reproducible checks](check.py)
- [Review and verification](verification/review.md) · [Sources and prior work](verification/sources.md)

## Statement and result

[Conjecture 3.5 of Kahle, Oelbermann and Schwabe](https://arxiv.org/abs/1510.05261v1) asks whether, for fixed interaction order, the small-set tests imply all larger tests independently of the number of predictors. It proposes five at order two.

Lean proves a **finite cutoff for every positive order**. At order two the least cutoff depends on how the summands are formed.

| Expression | Least cutoff | Reason the convention matters |
| --- | ---: | --- |
| Normalized equation (3.1) | **5** | As in Example 3.4, the intercept factor equals one. |
| Corrected intensity ratio | **3** | The intercept cancels along with all factors belonging to the support point. |
| Literal equation (3.1) with a free negative log intercept | **7** | One cutoff must work for all intercept factors strictly between zero and one. |

The three upper bounds allow nonempty parameters equal to one. Each lower bound uses parameters strictly below one. The proof of seven uses one specific intercept to exclude smaller uniform cutoffs.

The [paper](paper/redundancy.pdf) proves all three results. Sections 2–3 derive the statistical criterion and give an explicit design with a larger determinant. Section 4 proves the common finite bound. Sections 5–7 give the two deletion arguments and exact witnesses for sharpness.

## Which test determines D-optimality?

The **intensity ratio** gives the criterion for maximizing the determinant over every probability vector on the full binary cube. For nonpositive nonempty regression coefficients and any real intercept, the order-two corner design is D-optimal if and only if all triple tests pass. Lean also proves a finite cutoff at every positive order.

The [Kiefer–Wolfowitz proof](optimality.md) covers finite settings and probability measures on compact spaces. [PoissonOptimal.lean](../../lean/Conjectures/Kahle/PoissonOptimal.lean) applies it to the model. The same file gives a three-predictor counterexample in which all normalized printed tests pass and another design has a strictly larger determinant.

The research, formalization and separate internal reviews used OpenAI Codex and subagents for Nicolás Muñoz García’s mathematics project. The [verification guide](formalization.md#reproducing-the-checks) includes the original arithmetic checks, the shared audit, and the scoped theorem and kernel checks.

## Reproducing the paper

From the repository root, run the [exact arithmetic check](check.py) and compile the paper twice to resolve cross-references. The commands below put the output in a temporary directory.

```bash
python3 -I -B results/kahle-poisson-redundancy/check.py
cd results/kahle-poisson-redundancy/paper
out=$(mktemp -d)
pdflatex -halt-on-error -output-directory="$out" redundancy.tex
pdflatex -halt-on-error -output-directory="$out" redundancy.tex
printf '%s\n' "$out/redundancy.pdf"
```
