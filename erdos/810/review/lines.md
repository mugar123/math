# Independent review of selections on lines over finite fields

28 December 2026. Internal AI reviewer `/root/review_lines`. I received the notes without the research conversation or a suggested verdict.

**Verdict.** I accept the local translation lemma and theorem in [affine-extensions](../notes/affine-extensions.md) and the proposition in [affine-high](../notes/affine-high.md) at the hashes below. I checked the one clarification since the [initial version](versions/affine-high-input.md). I have no outstanding objections.

The [formal problem 810](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean) asks for one $\epsilon>0$ and examples at **every sufficiently large** $n$, with at least $\epsilon n^2$ edges and at most $n$ colors. It allows arbitrary simple graphs and requires all four-cycles, including those with chords, to be rainbow. The theorem reviewed here gives $o(q^2)$ occupied cells in an $F_q\times F_q$ table with $O(q)$ symbols supported individually on affine lines in the same coordinates. Supports can be arbitrary subsets and both field parameters may vary. There is no reduction of general colorings to these coordinates. This is a restricted result. I make no finding on priority or formal verification.

## From dense lines to mixing

The four faces use the two row expressions $-s_3-s_4,s_1+s_2$ and the two column expressions $-s_2-s_4,s_1+s_3$. At $t=0$ any face determines the missing vertex. These copies therefore certify the edge-disjoint hypothesis in [Solymosi, Theorem 3](https://arxiv.org/abs/1309.0133v1), with total vertex count comparable to $m$ by small doubling. The argument localizes the method of Theorem 5. Even in characteristic two, $t\ne0$ gives four distinct cells. The bounds depend only on doubling and density, so a sequence with $m/|G|\to0$ is allowed.

Each horizontal symbol contributes $\binom{s}{2}$ different column pairs for its $s$ cells. These contributions are disjoint, giving $O(q^{3/2})$ cells by Cauchy–Schwarz. Transpose for vertical symbols. Discarding light symbols and retaining one dense symbol per remaining line leaves $\asymp q$ maps. A parameter line $b=ma+c$ becomes a dilation family after shifting the row by $m$ and the column by $-c$. A fixed slope becomes translations by rescaling rows. Both dense concentrations contradict the local lemma with the whole group. Balog–Szemerédi–Gowers also excludes cubic additive energy in **any** diverging sublist at one slope, since every retained intercept still has $\delta q$ marks.

I rechecked the [spectral calculation](../notes/affine-spectrum.md) over extensions. Even paths act by reciprocal diagonal entries determined by their nonzero frequency endpoints. Trace characters work because the trace pairing is nondegenerate. For bounded multiplicity, [Tao, Theorem 5.4](https://arxiv.org/abs/math/0601431v3) applied to the affine list and its inverse gives the claimed approximate group under positive normalized energy. A nontrivial commutator yields $\gg q$ translations by conjugation and then $\gg q^2$ elements in $H^7$. In the commuting case the common fixed point forces a parameter line. The hyperbola sum argument uses a quadratic with at most two roots even in characteristic two. The axes require the two coordinate identity counts separately.

After diagonal extraction of multiplicity proportions, any persistent norm must occur on a positive part of diverging minimum multiplicity. On the common superlevel set, a slope with $w_a\asymp1/N$ and total contribution $\gg1$ gives $\gg N$ distinct large arguments. Orthogonality yields energy $\gg N|B_a|^4/q\gg |B_a|^3$. This proves mixing on every positive restriction. Further positive restrictions retain $\asymp q$ maps and positive density in their own masks. Passing to fixed or diverging characteristic is exhaustive on subsequences. The [fixed-characteristic sublist result](../notes/affine-limits.md) applies directly in the first case.

## Growing characteristic

The proposition assumes $\asymp q$ distinct affine bijections, at least $\delta q$ marks on each with disjoint marked cells, vanishing maximum slope mass and mixing off the translation invariants on every positive sublist. These are precisely the inputs obtained under the hypothetical failure of the line theorem.

The [invariant pairing](../notes/affine-invariants.md) uses $at$ after transposition and evenness. Positive definiteness gives energy at least $\tau^4 |Y|^4/q$ for every subset $Y$ of a threshold set. Thus boundedly many large pieces suffice. A positive mass of good dilates supplies unboundedly many ratios since the largest slope mass vanishes.

I checked [Green–Ruzsa, Theorem 1.1](https://arxiv.org/abs/math/0505198v2) and [Tao–Vu, Corollary 1.18](https://arxiv.org/abs/math/0701005v2). Minimizing rank over subsequences as in [the scalar lemma](../notes/scalar-stabilizers.md) allows properness at each needed **fixed** dilation, including after the covering constant is known. A cyclic subgroup of order $p$ in the image of $\lambda U$ modulo $U$ would have generators in $8P$ of bounded word diameter $D$. Coordinate uniqueness in $16DP$ would embed that subgroup additively into $\mathbb Z^d$. Once $\lambda U=U$, the difference of distinct preserving scalars also preserves $U$ by invertibility and cardinality. The longest-step argument therefore identifies each scalar from bounded data. The remaining subgroup has order exactly $q$ because adjacent powers of $p$ have unbounded ratio. The fibre cap $1/\tau$ forces surjection to the first coordinate, giving the required graph.

The [rank bounds](../notes/affine-rank.md) tend to zero even at rank one as $p$ grows. The two second-moment exponents $-1/40$ and $-3/40$ absorb the $1/1000$ loss. Each proper subfield restriction at least halves the logarithm of field size, whereas a fixed number of positive restrictions keeps $\gg k^c$ slopes. In the exceptional argument exact matching makes the nonzero image of $M$ an $E$-space of size $p^R$. This gives $|E|\le p^R$ without any factor depending on $p$.

## Limits and the possible singularity

Only finitely many rational identities are used at a time. Their denominators are eventually invertible. Limiting labels lie in the compact dual by the countably many integer relations. Nonzero frequencies have cut norm at most $p^{-1/2}$, so row and column cylinder tests give Haar independence. Grids avoid zero and nonzero representatives have continuous circle laws. The same estimate for nonmatching mixed forms works against separate endpoint tests even given a fixed finite-board map. Recording the endpoint law preserves conditional independence by continuity of its integrals. The two crossed mask replacements follow from detection along a diagonal sequence and uniform single crossed marginals.

**Clarification checked.** I requested an explicit version of the projection for a varying subgroup. The added annihilator argument is valid. Its Fourier coefficients are measurable membership indicators, which determine integrals of continuous functions by uniform approximation. Translation then gives a jointly measurable Borel kernel.

A board-almost-everywhere upper bound alone could fail on a prescribed low label. For $K\cap J=0$, a term indexed by $n$ can leave only $n+j\in K$ for a unique possible $j\in J$. The calculation works on every low fibre since restriction to $J$ there is Haar. The resulting polynomial is continuous, so its bound by $D$ almost everywhere implies the bound by $D_*$ everywhere on each good row and column fibre. Those fibres suffice conditionally on $\alpha$. The two [Doob inequalities](../notes/conditional-return.md) apply to countably many representatives of the chain intersections. Only the aggregate full endpoint density needs an $L^2$ bound, provided by $\sum m^2\le rq+r(r-1)$ for line multiplicities.

On a finite-dimensional torus quotient, subtracting the endpoint identity from the mixed one gives the announced distance inequality. The first normalized ball preserves the mass of one marked sample after reciprocal weighting. Enlarging the second radius costs at most two. The truncation bound $C/(b v(\rho))$ is uniform in row depth at fixed radius and stage. Thus one may first choose the stage by martingale convergence, then the radius by continuity in $L^1$, and only then the row depth. Coincident finite-board pairs cost at most $1/q$.

## Reproduction and attempts at falsification

I inspected and reproduced the [author's script](../experiments/affine_high.py) and wrote [separate integer tests](lines-check.py) using Python 3.12.14 and the standard library. Both commands reproduced their outputs byte for byte.

```sh
python3 -B experiments/affine_high.py | cmp - outputs/affine-high.txt
python3 -B review/lines-check.py | cmp - outputs/lines-review.txt
```

* The [independent run](../outputs/lines-review.txt) compares every coefficient of the tetrahedron and rectangle counts as multilinear polynomials in the allowed marks for all 781 nonempty subsets of three noncyclic groups.
* Over fields of orders $4,9,25$, it checks 1,306 fourth moments and 684 invariant pairings exactly at roots of unity. Substituting $t/a$ for $at$ fails 538 times. In orders $4,9$ it enumerates all linear maps and slopes, tests mixed ranks and checks 475,464 corrected identities.
* In the finite projection model 74 nonzero outputs require a later stage than the input. On a $29\times29$ grid 8,640 of 208,440 weighted trials fail with equal radii. All pass after enlargement, including the pointwise marginal bound with factor two. Finite tests do not establish the limiting assertions.

## SHA-256

```text
6d7f87cad03511504ccc3ec48907a2dc6db6a0ea103c9106e121fb4cb1d7ac85  notes/affine-extensions.md
4c028e0989ea5b1a5a9e5b5671e7a64002285e2739fe55e818119037f565853a  review/versions/affine-high-input.md
a19777fd3ff3680d7a0459cffe568cb4af44b72e6254c45e6d78b73381cc6330  notes/affine-high.md
e4254b474fe218b23d390cde9bd3018c5c50e51517a867288b184ad0eea61fa2  experiments/affine_high.py
385eb1540308395dceb906e07cc83c797a01bc887891a7c779739926530d6642  outputs/affine-high.txt
97a14fba4e90f55aa0c99ab7bcc6024686f6cd8be112149696556bb5335a0edb  review/lines-check.py
d26b30c06625e5408c843723d9fbfbea75f1c4561bdf689e01a93d44aa7136aa  outputs/lines-review.txt
```
