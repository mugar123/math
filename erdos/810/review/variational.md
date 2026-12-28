# Independent review of the variational bound

28 December 2026. Reviewed by `/root/review_variational`.

**Verdict.** I accept the proposition in [the revised note](../notes/variational-bound.md), including the explicit choice $c=2^{-52}$ for all sufficiently large $n$. I found no remaining mathematical objection. This is a partial result on Erdős problem 810. The review consists of an independent mathematical argument and finite checks. It does not certify a Lean proof or establish priority.

## Comparison with the full question

The [Lean statement](../sources/ErdosProblems/810.lean) asks for one real $\epsilon>0$ and witnesses at every sufficiently large natural order $n$. The witnesses are a simple graph on $\mathrm{Fin}\ n$ and a total function on ordered vertex pairs taking values in $\mathrm{Fin}\ n$. On edges the function is symmetric. Every cyclically ordered quadruple of different vertices with the required adjacencies must have all six pairwise colour inequalities. Chords are allowed. There is no global properness condition.

Occupy both directed copies of each edge and ignore the function on nonedges. If rows $x,u$ and columns $y,v$ give a full rectangle, the missing diagonal forces the two index sets to be disjoint. The cycle $x,y,u,v,x$ uses exactly these four cells, after reversing two edges. Thus the hypothesis of the proposition holds even when incident edges have equal colours elsewhere. Taking both sets to be all vertices yields

$$
2|E(G)| \le (1/2+\exp(-cL))n^2.
$$

This rules out every fixed $\epsilon>1/4$. The whole interval $0<\epsilon\le1/4$ is left open by this result. In particular no dense construction, or sequence along which the maximum edge density goes to zero, follows here. The file containing the question ends in `sorry`.

## Objections and resolutions

### The feasible set in (4)

The [input](versions/variational-bound-input.md) says to set inactive coordinates to zero. Read as a restriction on trial vectors, this could invalidate the constant trial vector, the use of parent weights on children and the convexity argument. The revised wording explicitly permits every nonnegative trial vector and applies this convention only when choosing a maximizer. I checked the change. Erasing an inactive coordinate keeps its reward zero and weakly decreases every cost. Hence parent weights and the same weights at scale $2a$ remain legitimate.

On active coordinates $p_y>1/2$. The quadratic lower bound on the cost in the largest coordinate dominates the linear reward, so a maximizer exists. Increasing a zero coordinate by $h$ adds at most $h^2\sum_z\sqrt{X_{zy}}$ to the cost, which proves strict positivity on every active coordinate. There, every term involving that coordinate has $B_z>0$ and differentiation is valid. For $B_z=0$ all summands $X_{zy}q_y^4$ vanish. This handles both zero denominators and the entirely inactive problem. Summing (5) gives the two expressions for $F$. For a largest positive coordinate $q_y$, properness gives $B_z\le q_y^4$, so $q_y\le t_y^2/p_y\le1$. In particular the normalized potential stays at most one.

For fixed nonnegative $q$, the squared positive parts are convex in $X$ and the negatives of square roots of linear costs are convex on the nonnegative domain. Maximization preserves convexity and Jensen's inequality uses the child sizes as weights. No uniqueness or smooth dependence of the optimizer is required.

### Initial mass, scale endpoints and strict inequalities

Failure of (3) means excess at least $n^2/K$. On $S\times U$, subtracting $a=1/(2K)$ costs at most $n^2/(2K)$, even if some resulting summands are negative. Positive parts on the whole square thus have normalized first moment at least $1/(2K)$ and second moment at least $1/(4K^2)$. The trial cost at value $v$ is at most $v^2\sqrt C$ after normalization, by Cauchy over the at most $Cn$ colours in each part. Hence $aF\ge1/(32K^5\sqrt C)\ge b$. Empty rectangles cannot violate (3). For $K=1$ the premise is impossible.

When $2a\le1/2$ it belongs to the dyadic grid, including equality. Above that endpoint the doubled-scale objective has maximum zero. Columns at $s_y=a$ carry no mass, while $s_y=16a$ qualifies for the high tail. The fraction in that tail is at most $(3/4)(15/14)^2=675/784<7/8$. Thus the open eligibility interval retains at least $F/8$, with no generic-position assumption.

### Refining with old weights

For a fixed parent and colour write $r=\sqrt{B_z}$ and $r'=\sqrt{B'_z}$. If $r>0$, expansion gives

$$
r-\mathbb E' r' = \mathbb E' (r'-r)^2/(2r).
$$

If $r=0$, every positive-size child has $r'=0$. The linear part of the expansion in $p_y$ averages to zero. For $t_y>0$, an upward change of size $d$ has remainder $d^2$. A downward change has the same remainder through $d=t_y$, then $2t_yd-t_y^2\ge t_yd$. These are exactly the bounds needed for (6). In (7) the two groups cost at most $16a\sqrt{F\Delta/2}$ and $16a\Delta/2$, using $m_y=q_yt_y^2$.

The child filter is charged against the same old weights. For $r'>2r$ one has $(r')^2/r\le 8(r'-r)^2/(2r)$. Equality at the cutoff would also be harmless. The tiny-colour filter costs at most $C\eta=b/64\le F/64$, and the residual filter costs at most $F/64$ even if many whole parent-colour blocks disappear. As $8\Delta<F/64$, at least $5F/64$ remains. These upper bounds can overcount discarded mass safely. Each new comparison with $Q$ starts with the original weights.

### Dependence on the partition and the binary split

Within a nonempty retained block, the ratio of a child row mean to the parent mean is at most $4\cdot64=256$. Also $\sum_z c_z(y)\le |I|m_y$ by (5) before discarding. This proves (9) for the sum projected to $Q$, with the original $m_y$. The projected pairing is justified because $A_Q-A_P$ is constant on each child in each column, independently of how the retained marks were chosen.

Distinct marks of one colour occupy different rows and columns. If both crosses were occupied, their full rectangle would repeat the colour. Expanding the pairing counts each diagonal weight square and at most one product per unordered pair, giving the upper bound $(M_z^2+\sum w^2)/(2M_z)$. The diagonal correction uses $w\le1/\eta$ on retained marks and at most $Cnk$ blocks. Dividing by $n^2$ gives $Ck/(2\eta n)\le b/64$ under (10). The relative loss in replacing $A_P$ by $A_Q$ is at most

$$
4096(\sqrt{2^{-43}}+2^{-43}) < 1/64
$$

in units of $aF$. The two losses leave $1/16-2/64=1/32$ in those units.

One colour has correlation at least $bn/(32C)$. The same height $h$ works across all its parent blocks by integrating their sum. Properness bounds both row and column masses of a single colour by $1/\eta$, so the indicator indeed has mean $\eta r_z(x)$ and the squared test norm is at most $64k/\eta^4$. On the split partition the columnwise test is constant on parts. Orthogonal projection and Cauchy give normalized energy gain at least

$$
\frac{(b/(32C))^2}{64k/\eta^4}=\frac{2}{Hk}.
$$

Here $k$ counts the original parent parts throughout the round. Dependence of the test on each current refinement is harmless. The energy remains at most one and $H$ is an integer. Consequently the round ends within $Hk$ splits.

### Growth, deletion and asymptotic inversion

The new value of $v=2Hk$ is at most $v2^{v/2}\le2^v$ since $v$ is even and at least four. Also $2H\ge32C/(\eta b)$. The initial partition has at most two nonempty parts. Induction therefore ensures (10) at the start of every required round. The chosen scale at the start gives the factor $1+2^{-42}$ at the end even if the maximizing scale changes. For $d=2^{-42}$, $\log(1+d)\ge d/(1+d)>2^{-43}$. The prescribed $J$ forces a final potential greater than one.

The second wording change makes explicit that a **fixed pair of rows** can match in at most one column. Two matches would fill a rectangle repeating a colour within one of those columns, irrespective of the other colour. I checked this change and its transpose. Thus each sum of multiplicity squares is at most $n^2+2\binom n2$. Deletion above $D=4K^2$ loses at most $4n^2/D$. Row and column occurrence indices give a proper colouring with at most $CD^2 n$ labels. A repeated new colour would imply a repeated original colour on the same surviving rectangle.

For positive area $A=|S||U|$, an excess at least $n\sqrt A/K$ implies $A/2\ge n\sqrt A/K$, hence excess at least $2n^2/K^2$. At least $n^2/K^2$ survives, contradicting the strict inequality (3) with parameters $(16CK^4,K^2)$. For zero area the proposition is equality.

With $C=K=\lceil\exp(cL)\rceil$ the transformed reciprocal $1/b$ is $512CK^{14}$. Thus $J/L\to15\cdot2^{43}c=15/512$ at the proposed $c$. The transformed $4H$ is at most $\exp(O(L))$, so $\log^*(4H)=o(L)$. For $x>1$ the stated tower convention gives $\log^*T_J(x)=J+\log^*x$. Strict comparison with $L$ yields the threshold even at integer jumps of $\log^*$. Finally $1/K\le\exp(-cL)$ and the rounded palette covers the claimed one. The earlier [clipping note](../notes/clipped-frequencies.md) has height proportional to $\log(2CK)\log_2(2K)$, confirming the claimed comparison of rates.

## Reproducible checks and limits

Run these commands at the project root. For the checksum of the external statement, restore the pinned [source cache](../sources/README.md) with `bash sources/fetch.sh` first. The two test programs run without that cache.

```sh
python3 -B review/variational-check.py | diff -u outputs/variational-review.txt -
python3 -B experiments/variational_bound.py | diff -u outputs/variational-bound.txt -
grep -E '^[0-9a-f]{64}  ' review/variational.md | sha256sum --check
```

The [independent program](variational-check.py) uses integers and fractions throughout. The [recorded run](../outputs/variational-review.txt) on Python 3.12.14 covers the following cases.

* All 115,975 partial three-by-three tables up to colour relabelling give 10,601 legal tables. It checks both multiplicity counts and 31,803 filters at cutoffs 1 through 3, deliberately exercising deletions on small examples.
* All 877 masks and edge partitions on four labelled vertices include 855 with at most four colours. The direct cyclic test agrees with the adjacency rectangle test, including 24 legal cases with a four-cycle and one chord at the allowed palette. My first test incorrectly expected a full legal $K_4$ with four colours. Every pair of edges of $K_4$ lies on a common four-cycle, so six colours are necessary. The corrected test finds exactly one legal full case up to relabelling, with six colours.
* A 90-row example uses disjoint blocks of sizes 16, 25 and 49. One colour repeats across all three blocks, each with a nine-vertex regular tournament on its first nine indices. Within each tested part of the row partition, the columns carrying a given colour have equal optimizing weights. Cauchy gives $\sqrt{\sum_y X_{zy}q_y^4}\ge\sum_y X_{zy}q_y^2/\sqrt{\sum_y X_{zy}}$ on nonempty supports. Maximizing the resulting separable upper bound and checking equality independently certifies the exact optima. All eight choices of refining the three blocks test the Jensen remainders, clipping, projection and weighted pair count. Exact integration across distinct global heights checks 20 nonzero layers, including 17 with positive correlation.
* A separate 64-row table forces 41 strictly positive costs below $\eta$. A scalar example leaves only one of 81 equal marks after child clipping, testing the rationale for the residual filter. The checks of parameters include the strict loss inequalities, tower coefficients and substitutions.

The author's program also reproduced its saved output. Its optimizer checks use floating point. The claimed log-coordinate contraction follows since a change bounded by $h$ changes each relevant $\log B_z$ by at most $4h$, the log reciprocal square root by $2h$, and the log cube-root update by $2h/3$. Neither program reaches the tower threshold or tests the asymptotic conclusion by enumeration. The proof above supplies those steps.

## SHA256 manifest

```text
37e57bea6780dbb8b0a678cc724541c3e88cb6c80398ca977180a09eed74f81d  notes/variational-bound.md
af7e4266a7d365649573a0a23a8daba8088a216a88755fea024ad4189824529f  review/versions/variational-bound-input.md
68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f  sources/ErdosProblems/810.lean
0aef582374aad9855a911df78da949c1960325462e8ce0db1c9a39c510b4dab1  notes/clipped-frequencies.md
33808b172d3bf023fd0bf7a8c9db974da6984db5a0706b6ed86dbe4d082f795d  experiments/variational_bound.py
a530b666a449976186512565b22e11b6efbf2c3407ef7df98f16fb2a9858ecd7  outputs/variational-bound.txt
7c6a3df7f11e07ed027b1af44c90f9277e77c2868c5f50836c469ca66d314e16  review/variational-check.py
b20a594b1f0bd65ff8af44b56e912967906926e84f2b7412e6a4e44d5b821d10  outputs/variational-review.txt
```
