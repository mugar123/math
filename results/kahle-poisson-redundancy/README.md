# Finite redundancy in the Poisson corner-design inequalities

**[Paper (PDF)](paper/redundancy.pdf) · [LaTeX](paper/redundancy.tex) · [Lean arithmetic checks](../../lean/Conjectures/Kahle/Constants.lean) · [Independent review](review.md) · [Prior-art search](sources.md)**

Conjecture 3.5 of [Kahle, Oelbermann and Schwabe, arXiv:1510.05261v1](https://arxiv.org/abs/1510.05261) asks whether the displayed system (3.1) at fixed interaction order has a cutoff independent of the number of predictors, and specifically whether the least cutoff at order two is five.

We prove the entire normalized polynomial conjecture: for every interaction order a finite cutoff exists, and the sharp cutoff at order two is **five**, with all the nonempty parameters strictly between zero and one in the sharpness witness. The proof uses disjoint blocks and an AM–GM deletion argument. The paper also distinguishes the literal unnormalized printed formula (cutoff five is false there) from the normalized formula, and explains why the statistical intensity-ratio formula differs. It does not claim that five is the least cutoff for the corrected statistical criterion.

The written general proof has passed two separate internal mathematical reviews. Lean 4.35.0 verifies 24 finite exact-arithmetic declarations, not the general symbolic theorem. The research, drafting and review were conducted using OpenAI's assistant and native subagents for Nicolás Muñoz García’s mathematics project.

To reproduce the arithmetic checks:
```bash
python3 -I -B results/kahle-poisson-redundancy/check.py
lean lean/Conjectures/Kahle/Constants.lean
```
