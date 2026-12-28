# Conditional affine return in growing characteristic

28 December 2026. A second ingredient for [the theorem on lines](affine-extensions.md).

**Proposition.** Let $F$ range over fields of order $q$ and characteristic $p\to\infty$. Take $r\asymp q$ distinct maps $p_z x=ax+b$ with $a\ne0$, with largest slope mass $o(1)$. On each map mark at least $\delta q$ cells for a fixed $\delta>0$, with marked cells distinct across the list. Assume $\|T(1-\Pi)\|_{\rm op}=o(1)$ on every sublist of positive proportion, where $T$ averages simultaneous swaps on pairs of cells and $\Pi$ averages simultaneous translations as in [conditional return](affine-limits.md). Then the marks cannot form a rainbow selection along such a sequence.

We give the changes from the fixed characteristic proof. In particular we need to address both the unbounded exponent in the small doubling argument and the continuous limit of the phase labels. Use $\psi(t)=\exp(2\pi i\operatorname{Tr}_{F/\mathbb F_p}(t)/p)$.

## Detection despite unbounded exponent

The statement (3) of [conditional return](affine-limits.md) holds with
$$
          \sigma(B)=\sup_L\|B(x,y)\psi((Lx)y)\|_\square,
$$
where $L:F\to F$ is linear over $\mathbb F_p$. Here it matters that the slope law has largest mass $o(1)$.

Indeed, for $|B|,|C|\le1$ real, assume that $\sigma(B)=o(1)$ but $\langle F_B,TF_C\rangle$ is bounded below by a positive constant. Use [the pairing of the invariant frequencies](affine-invariants.md) with orders $q$ in place of prime orders and trace characters. We recall the exact input needed. Define
$$
              c_B(d,t)=\mathbb E_x\left|\mathbb E_y
                        B(x,y)B(x+d,y)\psi(-ty)\right|^2 .
$$
It is positive definite with $\sum_t c_B(d,t)\le1$ and $\mathbb E_d c_B(d,Ld)\le\sigma(B)$ by the box estimate for any linear $L$. By the spectral hypothesis, the pairing is
$$
           \mathbb E_{a\sim\nu,d}
                     \sum_t c_B(d,t)c_{C^\top}(ad,at)+o(1),
$$
where $\nu$ is the slope law. The calculation uses that scalar multiplication is self-adjoint in the trace pairing. Thresholding and Cauchy–Schwarz as in that proof now supply a bounded doubling set $X\subset F^2$ of size $\asymp q$ inside $\{c_B\ge\tau\}$ for a fixed $\tau>0$, with
$$
                   |X+\lambda X|\le C_0 |X|                     \tag{1}
$$
for a number of distinct scalars $\lambda$ tending to infinity along a subsequence. To recall why, the threshold sets $D,D'$ have size $O(q)$ and $\mathbb E_a|aD\cap D'|\gg q$. Every subset of $D$ of size $\gg q$ has energy $\gg q^3$ by positive definiteness. Remove boundedly many bounded doubling pieces by Balog–Szemerédi–Gowers until the remainder is small compared with the last lower bound. One piece $X$ retains the bound. Comparing two independent dilates inside $D'$ gives $\mathbb E_{a,b}|aX\cap bX|\gg q$. Fixing one $b$ and using the Ruzsa triangle inequality through large intersections gives (1) with $\lambda=a/b$ for slopes of positive total mass.

By the [coset progression argument in Lemma 2](scalar-stabilizers.md), after translation and passage to a subsequence enclose $X$ in
$$
                P=U+\sum_{j=1}^d[-L_j,L_j]v_j
$$
of size $O(q)$, where $U$ is an additive subgroup of $F^2$, $d$ is bounded and every fixed dilation is eventually proper modulo $U$. The existence and subsequence argument use [Green and Ruzsa](https://arxiv.org/abs/math/0505198) and [Tao and Vu, Corollary 1.18](https://arxiv.org/abs/math/0701005v2) for arbitrary finite abelian groups. Take the smallest possible rank on any subsequence with the size bound as there. By the covering argument of the same lemma, for each nonzero scalar in (1),
$$
                           \lambda P\subseteq T_\lambda+4P,
                         \qquad |T_\lambda|\le B_0               \tag{2}
$$
for a fixed integer $B_0$.

First $\lambda U=U$ for large indices. Otherwise in the quotient by $U$ the image of $\lambda U$ contains a cyclic group of order $p$. At least $p/B_0$ of its elements belong to one translate of $4P$ modulo $U$. Their differences are in $8P$ modulo $U$ and generate this cyclic group since $p$ grows. Every element is a sum of boundedly many such differences by the disjoint balls on a shortest path in its Cayley graph. Thus the whole cyclic group lies in a fixed dilation of $P$ modulo $U$. Properness at twice that dilation makes the unique coordinate map to $\mathbb Z^d$ on the group additive and injective, which is impossible for a nontrivial finite group.

Suppose the largest $L_j$ tends to infinity on a subsequence. Use the interval argument of [Lemma 2](scalar-stabilizers.md) in the quotient by $U$. For a longest step $v$ and length parameter $L$, (2) puts $\lambda n v$ for at least $(L+1)/B_0$ integers $n\in[0,L]$ in one translate of $4P$ modulo $U$. For this set $I$ let $M=\max I-\min I\gg L$. Reducing $I-I$ modulo $M$ gives a set of density at least $1/(2B_0)$ in the cyclic group. Its generated subgroup has index $b\le 2B_0$ and bounded word diameter. Lift to the interval using $M,-M\in I-I$. It follows that all $\lambda j b v$ for $0\le j\le M/b$ lie in a fixed dilation of $P$ modulo $U$. By properness in a larger fixed dilation their coordinate vectors are $j$ times the vector for $\lambda b v$. This last vector has bounded entries since all length parameters are at most $L$.

The finitely many possibilities for $b$ and this vector give only boundedly many $\lambda$. Indeed any two distinct stabilizing scalars have nonzero difference which also preserves $U$, by inclusion and equal sizes. It acts invertibly on the quotient. Also $0<b<p$ and $v\notin U$. Thus equal data would force equal scalars. This contradicts (1).

Consequently $P$ is a bounded union of cosets of $U$. We have $|U|\asymp q$, hence $|U|=q$ since subgroup orders are powers of the growing prime $p$. A translate of $U$ meets the original $X$ in $\gg q$ points. Its projection to the first coordinate is onto since each first coordinate carries at most $1/\tau$ points of $X$, and a proper additive subgroup of $F$ has size at most $q/p$. Thus $U$ is the graph of a linear map $L$. As in [the fixed characteristic detection proof](affine-limits.md), positive definiteness on a large intersection $Y$ with one translate gives $\tau^2|Y|^2\le |Y|q\,\sigma(B)$, a contradiction. This proves detection by the same box Cauchy–Schwarz inequality.

## The rank and slope alternatives

Use the notation of [the rank estimates](affine-rank.md). Their Lemma 1 remains valid with the condition $p^R\to\infty$ in place of $R\to\infty$. Indeed the proof uses the errors $p^{-R/40}$ and $(p^{R/10}/\lfloor p^{R/4}\rfloor)^{1/2}$ for second moments on all intercepts. The loss of $O(p^{R/1000})$ is harmless. The cross Gram bound $\lfloor p^{R/4}\rfloor p^{-2R/5}$ is also $o(1)$. The proof of the twisted shift bound is uniform in $p$.

In Lemma 2 replace each bounded defect by **zero** defect and again use $p^R\to\infty$. In detail, suppose on a positive sublist all slopes belong to a coset of $E^\times$ for a field of size $k\to\infty$ with largest slope mass $\le k^{-c}$ for fixed $c>0$. As in that lemma we can restrict until there is no further proper subfield coset carrying positive mass. If $L^*a=aM$ on a set of slopes of mass at least a fixed $\eta>0$, then $M$ commutes with the ratios of these slopes. For large indices these ratios generate $E$ because they lie in no proper subfield. Thus the same identity holds for all slopes of this sublist. Use this list in the regular case.

If the initial supposition fails, then for any $L,M$ with $R=\operatorname{rank}L$ and $p^R\to\infty$, and any fixed $\epsilon>0$,
$$
          \Pr_{a\sim\nu}\big[L^*a=aM,\ 1/\nu_a\ge p^{\epsilon R}\big]
                                     =o(1).                       \tag{3}
$$
Otherwise the ratios of the slopes in the event generate a subfield $E$ with which $M$ commutes. Its image has size $p^R$ by the matching identity, and is a nonzero $E$-space. Hence $|E|\le p^R$. The slopes in the event lie in one coset and on restriction their maximum mass is $O(p^{-\epsilon R})$. Their number tends to infinity, so $|E|\to\infty$. This gives the excluded supposition with $c=\epsilon/2$. This is the exceptional case. Here no bounded powers of $p$ are absorbed into constants.

## Circle labels

Follow the construction in [conditional return](affine-limits.md) after the possible restriction. The spectral hypothesis passes to this list and every retained map still has at least $\delta q$ marks. If the selection is rainbow, the normalized count of marked pairs with both crosses marked is at most $1/q$ since only coincident pairs contribute.

For each tested map $L$ the label is now
$$
                  \theta(L)=\operatorname{Tr}_{F/\mathbb F_p}((Lx)y)/p
                                                   \pmod 1 .
$$
For the nested energy partitions at accuracy $1/j$ record the label in intervals of chordal diameter at most $1/(10j)$ and round the two complex multipliers with that accuracy. Use fixed grids with no boundary at zero for the phase. This gives the required cut residual estimate as in [the phase argument](phase-return.md). Pass to subsequences so each rational combination of the countably many tested maps is eventually zero or eventually nonzero. Rational scalars are interpreted modulo $p$ for all sufficiently large indices for each fixed combination. Quotient by the eventually zero combinations, obtaining a countable rational vector space $\Gamma$. Choose representatives linearly using a basis. For every fixed finite collection of rational identities of representatives the identities hold on all sufficiently large boards.

The compact dual is now $H=\operatorname{Hom}(\Gamma,\mathbb R/\mathbb Z)$ for $\Gamma$ regarded as a discrete additive group. The limiting labels belong to this group by the finite identities. With a uniform board they are Haar, independent of all row and column labels. Indeed each nontrivial character corresponds to one $L\ne0$, for which the cut norm is at most $p^{-1/2}$ eventually. Every such $\theta(L)$ separately has the uniform circle law, since no nonzero integer multiple of $L$ vanishes. The grid boundaries thus cause no convergence problem, including the case of eventually zero maps. We use the elementary facts of compact abelian duality here. Equivalently, on each finitely generated subgroup, free of finite rank, a homomorphism corresponds to arbitrary circle values on a basis. It extends to $\Gamma$ since the circle group is divisible, by adjoining one generator at a time and solving a multiple equation if necessary. Finite lists of characters determine the law by trigonometric approximation.

Consequently the same construction gives $0\le W\le1$ on the product of the row and column label laws and Haar measure on $H$. It is the conditional mean of the marked mask on all labels, by testing the cut residual against each character and row and column cylinders, as before. In the limit the aggregate marked law is bounded by $C W$ times board law, the full endpoint law has bounded $L^2$ density by counting intersections of lines, and the product of the two crossed values of $W$ vanishes almost surely on marked pairs. These last steps use only the distinctness assumptions, (3) of [conditional return](affine-limits.md) proved above, and the fact that a single crossed cell is uniform before imposing marks.

## Conditioning and positivity

For each $L,M$ record on $z$ whether $L^*a=aM$, and for each $L$ record $\operatorname{rank}L/\log_p(1/\nu_a)$ in $[0,\infty]$. Denote the limiting parameter by $\alpha$. Take limits also for every ratio of two ranks of nonzero representatives. Record the correction $\ell_L(x)=\operatorname{Tr}((Lx)b)/p$ modulo one on each endpoint. Include the conditional endpoint law given $z$ in the parameter $\sigma$ as in the fixed characteristic proof. All these spaces remain compact metrizable. The limit consists of conditionally independent endpoints given $\sigma$, with the common row law at every typical $\sigma$.

The matching events give an involution $\iota$ on a rational subspace $J_\alpha$ almost surely. All linearity relations needed are countably many exact eventual identities. Nonmatching pairs of maps give mixed forms of rank at least one, so the corresponding crossed character average tested against arbitrary bounded separate endpoint functions is at most $p^{-1/2}$ at every such $z$. Thus given $\sigma$ and the endpoints, the individual crossed phase laws are Haar and all joint coefficients vanish except those for matched pairs. For $L\in J_\alpha$ and $M=\iota L$ we have the exact identities on the limiting labels
$$
 \begin{split}
       T_1(L)-T_2(M)&=\ell_L(x)-\ell_M(u),\\
       \theta_x(L)-\theta_x(M)&=\ell_L(x)-\ell_M(x),
 \end{split}                                                       \tag{4}
$$
where $\theta_x,\theta_u$ are the endpoint labels and $T_1,T_2$ those of the crosses $(x,p_z u),(u,p_z x)$. They follow by cancellation of the mixed terms on the clopen matching event. Independent uniform refreshment of the two crossed labels above $J_\alpha$ leaves their joint law unchanged by the Fourier assertion.

In the regular case $J_\alpha$ and the partners are fixed almost surely, by the zero-defect assertion. Thus $W_0=P_{J_\alpha}W$ is positive on almost all marked endpoints by the aggregate bound $C W$. The projected marked law is bounded by $C$ times projected board law.

In the exceptional case let $K_\alpha$ be the subspace of elements with finite recorded rank ratio. The chain argument in [conditional return](affine-limits.md) applies verbatim using the deterministic rank ratios. Equation (3) gives $K_\alpha\cap J_\alpha=0$ almost surely. For the full endpoint law, row and column labels have product law given $\alpha$, by (7) of that note. On the event $L\notin K_\alpha$, the character indexed by $L$ has zero conditional integral given $\alpha$ and the row and column labels. Indeed test against continuous functions supported where the recorded ratio is greater than 1000 and apply the large rank estimate. Thus given $\alpha$ and those labels the phase law is uniform in extensions from $K_\alpha$.

We justify the version of [the variable projection lemma](conditional-return.md) needed here. Use the same notation $P_U$ for the projection retaining rows, columns and labels on a subgroup $U$. It keeps precisely the Fourier terms indexed by $U$. For a measurable choice of $U$ its annihilator has a measurably varying Haar probability on $H$. Indeed the Fourier coefficients are $1_{\{L\in U\}}$, and finite character sums are dense in the continuous functions. Integrating a translate against this probability gives a jointly measurable version of the projection. For each finite Fourier polynomial $Q$ with bounded measurable row and column coefficients put
$$
             Z_\alpha=1_{\{P_{J_\alpha}W=0\}},\qquad h=|W-Q|.
$$
Use a chain of finitely generated subgroups $\Gamma_l$ exhausting $\Gamma$. For each $l$ only countably many intersections $K_\alpha\cap\Gamma_l$ can occur since subgroups of a finitely generated free abelian group are finitely generated. Exactly the two Doob inequalities of that lemma provide a single $D$ with $\|D\|_2\le4\|h\|_2$ dominating every $P_{K_\alpha\cap\Gamma_l}h$ almost everywhere. In this setting such an almost everywhere bound need not hold on a prescribed slice of the low torus. We use continuity of finite Fourier sums to address this issue.


Take $Q$ real. For each fixed $\alpha$ and almost all row and column labels, $P_{K_\alpha}(QZ_\alpha)$ is a continuous finite Fourier polynomial in the low label, valid at **every** low label. For each frequency of $Q$ at most one frequency of $Z_\alpha$ contributes, by the trivial intersection, exactly as in the probability lemma. The calculation is valid pointwise by integration over extensions, on which the $J_\alpha$ coordinates have Haar law. Choose $l$ large enough to contain the finitely many output frequencies. Since $WZ_\alpha=0$ almost everywhere under board law for fixed $\alpha$, we have
$$
          P_{K_\alpha}(QZ_\alpha)
             =P_{K_\alpha\cap\Gamma_l}(QZ_\alpha)
             \le P_{K_\alpha\cap\Gamma_l}h\le D                   \tag{5}
$$
almost everywhere under that law.

For fixed row and column labels define
$$
         D_*(\theta)=\sup_{O\ni\theta}
                        \operatorname*{ess\,inf}_{\theta'\in O}D(\theta'),
$$
where $O$ ranges over a countable base of open subsets of $H$, using Haar measure. This defines a jointly measurable function, by testing the essential infimum at rational thresholds. We have $0\le D_*\le D$ almost everywhere under board law by countability. Any continuous function on $H$ bounded above almost everywhere by $D$ on this fibre is bounded above everywhere by $D_*$. This follows by taking a neighborhood on which the function stays above any strict lower bound at the point. Applying this to (5) gives the bound by $D_*$ even at exceptional low labels. The row and column assertion can be used conditionally at $\alpha$ since their law there is the product law.

The full endpoint law is uniform in extensions above $K_\alpha$, so its integral of $QZ_\alpha$ is bounded by the aggregate integral of $D_*$ and hence by a constant times $\|W-Q\|_2$ using the aggregate $L^2$ bound. Choose real finite Fourier polynomials $Q$ with bounded row and column coefficients converging to $W$ in $L^2$ of the board. The same density bound lets us pass to $W$ in the integral. Thus $W>0$ implies $W_0=P_{J_\alpha}W>0$ almost surely at full endpoints, and hence at marked ones. Also the projected conditional marked law given $\alpha$ is dominated by projected board law by the trivial intersection and uniform extension property.

As in the fixed characteristic proof, work over the full parameter law in the regular case, and condition on a typical $\alpha$ of positive marked mass in the exceptional case. We now have a fixed $J$ and $\iota$ in either case. On its projected label space $W_0$ is positive on almost all marked endpoints while its product vanishes on the crosses of a marked pair, by the refreshment assertion following (4).

## Returning in a torus

Write $\mu$ for the aggregate marked measure on the projected space. It has positive mass and is dominated by a fixed constant times projected board law. Take increasing finitely generated $\iota$-stable subgroups $J_j$ exhausting $J$, by adjoining each generator and its partner. Here we use integer spans. The dual of $J_j$ is a torus of some finite dimension $d$. Choose a basis and a Euclidean norm invariant under the induced involution on the real cover, by averaging a positive definite quadratic form. The torus distance is the quotient distance. Denote the Haar volume of a ball of radius $\rho$ by $v(\rho)$. For sufficiently small radii it is a constant times $\rho^d$. If $d=0$ take the whole space with volume one.

Fix $j$. Choose $\eta>0$ with $(1+\eta)^d\le2$. At a fixed sufficiently small $\rho$, partition the endpoints into finitely many types by their diagonal labels on $J_j$ and their correction functions $\ell$ on $J_j$, each in bins of diameter at most $\eta\rho/2$. Corrections are homomorphisms on the finite list of generators and their integer combinations by construction. For equal types (4) gives
$$
          \operatorname{dist}(T_2,\theta_x)
                     \le\operatorname{dist}(T_1,\theta_u)+\eta\rho
$$
on the restricted torus. Indeed subtract the identity at $x$ from the crossed identity, use the isometry of the involution and the bound on the differences of the two corrections. Then change $\theta_x$ to $\theta_u$ in the first crossed distance.

For each $\sigma$ use the same reciprocal part mass weight as in [Lemma 2 of the probability argument](conditional-return.md), grouping the marked endpoints by type and by the first $l$ row coordinates. Also multiply by
$$
                   1_{\{\operatorname{dist}(T_1,\theta_u)<\rho\}}
                                        /v(\rho).
$$
The total mass is still $\mu(\Omega_J)$, where $\Omega_J$ denotes the projected label space. This weighted law is absolutely continuous with respect to the marked pair experiment. For the second cross the extra multiplier is bounded above by twice
$$
                   1_{\{\operatorname{dist}(T_2,\theta_x)<(1+\eta)\rho\}}
                                      /v((1+\eta)\rho).
$$

For a nonnegative bounded test $F_0$ on $\Omega_J$ let $P_{J_j,\rho}F_0$ retain the row and column, average the $J_j$ label over the ball about its given value, and refresh uniformly in all extensions. As $l\to\infty$ the integral of $F_0$ on the first cross tends to
$$
                               \int P_{J_j,\rho}F_0\,d\mu,
$$
and the limsup for the second cross is at most twice the analogous expression with radius $(1+\eta)\rho$. For tests depending on finitely many row coordinates these assertions hold as soon as $l$ contains those coordinates, by the separate conditional Haar laws. For the general passage use exactly the truncation in Lemma 2. At fixed $j,\rho$ and for either normalized ball weight, parts below $b$ times their row-class probability cost at most $b$ times the finite number of types. On the other parts the marginal density is bounded by the domination constant divided by $b$ times the reciprocal ball volume, independently of $l$.

Use $F_0=1_{\{W_0=0\}}$. As $\rho\downarrow0$ at fixed $j$, the ball averages converge to $P_{J_j}F_0$ in $L^1$ of projected board law by continuity of translations in $L^1$ on the torus. This also gives convergence in $L^1(\mu)$. As $j\to\infty$, the integral of $P_{J_j}F_0$ under $\mu$ tends to zero by martingale convergence and $W_0>0$ almost everywhere under $\mu$. Thus for some fixed large $j$, sufficiently small $\rho$ and then sufficiently large $l$, the weighted mass of pairs with either crossed value zero is less than the total mass. This contradicts the vanishing product and proves the proposition.

