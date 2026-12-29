# Finite redundancy in the Poisson corner-design inequalities

**[D-optimality](optimality.md) · [Lean cutoffs](../../lean/Conjectures/Kahle/Cutoffs.lean) · [Proof map and reproduction](formalization.md) · [Manuscript](paper/redundancy.pdf) · [LaTeX](paper/redundancy.tex) · [Review](review.md) · [Prior-art search](sources.md)**

[Conjecture 3.5 of Kahle, Oelbermann and Schwabe](https://arxiv.org/abs/1510.05261v1) asks whether, for fixed interaction order, the small-set tests imply all larger tests independently of the number of predictors. It proposes five at order two.

Lean proves a **finite cutoff for every positive order**. At order two the least cutoff depends on how the summands are formed.

| Expression | Least cutoff | Reason the convention matters |
| --- | ---: | --- |
| Normalized equation (3.1) | **5** | As in Example 3.4, the intercept factor equals one. |
| Corrected intensity ratio | **3** | The intercept cancels along with all factors belonging to the support point. |
| Literal equation (3.1) with a free negative log intercept | **7** | One cutoff must work for all intercept factors strictly between zero and one. |

The three upper bounds allow nonempty parameters equal to one. Each lower bound uses parameters strictly below one. The proof of seven uses one specific intercept to exclude smaller uniform cutoffs.

The [manuscript](paper/redundancy.tex) proves the normalized result and identifies the distinction between the systems. The formalization also covers both supplementary proofs.

## Which test determines D-optimality?

The **intensity ratio** gives the criterion for maximizing the determinant over every probability vector on the full binary cube. For nonpositive nonempty regression coefficients and any real intercept, the order-two corner design is D-optimal if and only if all triple tests pass. Lean also proves a finite cutoff at every positive order.

The [Kiefer–Wolfowitz proof](optimality.md) covers finite settings and probability measures on compact spaces. [PoissonOptimal.lean](../../lean/Conjectures/Kahle/PoissonOptimal.lean) applies it to the model. The same file gives a three-predictor counterexample in which all normalized printed tests pass and another design has a strictly larger determinant.

The research, formalization and separate internal reviews used OpenAI Codex and subagents for Nicolás Muñoz García’s mathematics project. The [verification guide](formalization.md#reproducing-the-checks) includes the original arithmetic checks, the shared audit, and the scoped theorem and kernel checks.
