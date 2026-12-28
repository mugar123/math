# Additive rank and the concentration of slopes

28 December 2026. Auxiliary estimates for [conditional affine return](affine-limits.md). The characteristic $p$ is fixed, $F$ is a finite field of order $q$ tending to infinity, and all linear maps and ranks are over $\mathbb F_p$. Use the pairing
$$
      [x,y]=\operatorname{Tr}_{F/\mathbb F_p}(xy),
      \qquad e(t)=\exp(2\pi i t/p).
$$
A scalar in an operator product denotes multiplication by that scalar, which is self-adjoint. We use $L^*$ for the adjoint of $L$.

Consider $r\asymp q$ distinct maps $x\mapsto ax+b$, $a\ne0$, indexed by $z=(a,b)$. Write $B_a$ for the intercepts at slope $a$, $\nu_a=|B_a|/r$ and $s_a=1/\nu_a$ on the support. Assume $\max_a\nu_a=o(1)$.

## Triples of shifts and frequencies

We first record a bound valid on any finite vector space $V$ over $\mathbb F_p$. Let $D\subset V$ be a subspace, $B:D\times V\to\mathbb F_p$ bilinear, and let $t$ be the rank on $D$ of the alternating form $B(d,d')-B(d',d)$. If $\|f\|_{L^2(V)}\le1$ with normalized measure, then
$$
        \mathbb E_{d\in D}\left|\mathbb E_{x\in V}
        f(x+d)\overline{f(x)}e(B(d,x))\right|^2
                      \le p^{-t/2}.                              \tag{1}
$$

Indeed $U_d f(x)=e(B(d,x))f(x+d)$ are unitaries whose products agree up to scalars with $U_{d+d'}$. Average the rank-one operator $f f^*$ (in the normalized Hilbert space) under conjugation by these unitaries. The result is positive with trace at most one and commutes with every $U_d$. Each nonzero eigenspace is invariant under them. On such an eigenspace the restrictions of the $U_d$ represent at least $p^t$ distinct characters under conjugation by the $U_{d'}$, since the scalar commutator is given by the alternating form up to sign. Operators for distinct characters are orthogonal in the Hilbert–Schmidt inner product, so the dimension of this eigenspace is at least $p^{t/2}$. The largest eigenvalue is at most $p^{-t/2}$. Testing the averaged operator against $f$ proves (1).

We also use quadratic phases for symmetric forms. Given a symmetric $S:V\to V^*$ there exists a unit complex function $Q_S$ with
$$
             Q_S(x+d)=Q_S(x)Q_S(d)e((Sd)(x)).
$$
For odd $p$ use the exponent $(Sx)(x)/2$. For $p=2$ in binary coordinates use $i^{\sum_j S_{jj}x_j}(-1)^{\sum_{j<l}S_{jl}x_jx_l}$. For any such refinement,
$$
             |\mathbb E Q_S|\le p^{-\operatorname{rank}(S)/2},
$$
by squaring, differencing and character orthogonality. The same estimate holds after multiplication by any additive character.

## Large rank on the graphs of the maps

**Lemma 1.** Suppose $R=\operatorname{rank}L\to\infty$. Uniformly for $|f|,|g|\le1$,
$$
  \mathbb E_{z=(a,b)}
        1_{\{s_a\le p^{R/1000}\}}
       \left|\mathbb E_x f(x)g(ax+b)e([Lx,ax+b])\right|=o(1).
                                                                    \tag{2}
$$

Write the inner average as $c_{a,b}(f)$. For any $h$ of $L^2$ norm at most one, expansion over $x+d,x$ and substitution $y=ax+b$ give
$$
  \mathbb E_{b\in F}|c_{a,b}(h)|^2
  \le \mathbb E_d\left|\mathbb E_x h(x+d)\overline{h(x)}
                                   e([L^*a d,x])\right|.            \tag{3}
$$
In fact the other factor in the expansion is
$e([Ld,ad])\mathbb E_y g(y+ad)\overline{g(y)}e([Ld,y])$.
Restricting the average on the left to $B_a$ costs at most $q/|B_a|=O(s_a)$.

If $t=\operatorname{rank}(L^* a-aL)>R/10$, (1) and Cauchy–Schwarz bound (3) by $p^{-R/40}$. Thus these slopes have negligible contribution to (2).

For each remaining slope choose a symmetric $S_a$ with $\operatorname{rank}(L^*a-S_a)\le R/10$. Indeed the alternating part of $L^*a$ is supported on a $t$ by $t$ block after change of basis, by taking a complement to its radical. Subtract a strict triangular matrix on this block with the prescribed alternating part. This also works in characteristic two.

Project $f$ onto the span of the $m=\lfloor p^{R/4}\rfloor$ functions
$$
                    \overline{Q_{S_a}(x)}\,e([\gamma,x])
$$
giving its $m$ largest Fourier coefficients in this orthonormal basis. Write $P_a$ for this projection and $h=f-P_af$. Then $H=hQ_{S_a}$ has Fourier coefficients of modulus at most $m^{-1/2}$ and $\|H\|_2\le1$. For any fixed $\xi$, Parseval in $d$ gives
$$
      \mathbb E_d\left|\mathbb E_x H(x+d)\overline{H(x)}e([\xi,x])\right|^2
            =\sum_\gamma|\widehat H(\gamma)\widehat H(\gamma+\xi)|^2
            \le 1/m .
$$
The modulus on the right of (3) before averaging in $d$ equals the corresponding modulus with $H$ and $\xi=(L^*a-S_a)d$. There are at most $p^{R/10}$ such $\xi$. Sum the last estimate over them and use Cauchy–Schwarz. This bounds (3) by $(p^{R/10}/m)^{1/2}$. Even after the loss $O(s_a)$ allowed in (2), this tends to zero uniformly.

For different slopes $a,a'$ the rank of $S_a-S_{a'}$ is at least $4R/5$, by the rank of $L^*(a-a')$. Hence each entry in the matrix of inner products between their chosen basis vectors is at most $p^{-2R/5}$ in modulus. The operator norm between the two spans is at most $mp^{-2R/5}=o(1)$. For any fixed $J$ such spans the sum of the energies $\|P_af\|_2^2$ is at most $1+(J-1)mp^{-2R/5}$, by the Gram matrix bound on the direct sum. Consequently at most boundedly many slopes have $\|P_af\|_2\ge\eta$ for a fixed $\eta>0$. These carry total weight $o(1)$. On all other slopes $|c_{a,b}(P_af)|\le\eta$. Letting $\eta$ decrease proves (2).

## A choice of the slope regime

A positive sublist means one containing a fixed positive fraction of the $r$ indices, allowing passage to a subsequence. Its slope masses are always renormalized within that sublist. For two linear maps define the defect
$$
                       \Delta_a(L,M)=L^*a-aM .
$$

**Lemma 2.** Either the following regular regime holds on a positive sublist, or the exceptional regime holds on the original sequence.

* In the regular regime, for any $L,M$ (which may vary with the field), if $\operatorname{rank}\Delta_a(L,M)\le B$ on a set of slopes of mass at least $\eta>0$, then it is bounded on every slope of the sublist, by a constant depending on $B,\eta$ and the regime. This holds for all sufficiently large indices for each fixed $B,\eta$.
* In the exceptional regime, for any $L,M$ with $R=\operatorname{rank}L\to\infty$ and any fixed $B,\epsilon>0$,
$$
       \Pr_{a\sim\nu}\big[
         \operatorname{rank}\Delta_a(L,M)\le B,\quad
                       s_a\ge p^{\epsilon R}\big]=o(1).           \tag{4}
$$

Here is a field observation used twice. Start with a set $D$ of scalars including $0,1$, and form
$$
                    P=(D-D)/(D-D)
$$
with all zero denominators omitted. If $P$ is a subfield it contains $D$. Otherwise some scalar $w$ obtainable by a bounded number of field operations on $D$ lies outside $P$, by failure of one of the subfield axioms. The map $(x,y)\mapsto x+wy$ is then injective on $D^2$. Replace $D$ by its image, which still contains $D$, and repeat. Thus whenever the number of available scalars obtained by any fixed number $j$ of operations is at most $C_j H$, with $H$ tending to infinity and $|D|\ge H^c$ for some fixed $c>0$, we obtain a subfield containing $D$ in a bounded number of operations. Indeed $c2^l>1$ for some fixed $l$ and every expression up to that stage has bounded length. The resulting subfield has size $O_c(H)$ with the constants also depending on the operation bounds.

If $a_0$ and $a$ both satisfy the rank bound $B$, then
$$
                 \operatorname{rank}[M,a/a_0]_{\rm op}\le 2B,
               \qquad [M,\lambda]_{\rm op}=M\lambda-\lambda M .
$$
This follows by subtracting $\Delta_{a_0}(L,M)(a/a_0)$ from $\Delta_a(L,M)$. The rank bound persists up to a constant on any bounded number of field operations, by the sum and product rules for commutators and the rule for an inverse.

First suppose some positive sublist has slopes in $\gamma E^\times$ for a subfield $E\subseteq F$ of size $k\to\infty$, with largest slope mass at most $k^{-c}$ for some fixed $c>0$. This allows $E=F$. We may arrange that no coset of the multiplicative group of a proper subfield of $E$ has positive mass, uniformly over all such cosets. If this fails, restrict to one such coset along a subsequence. This cannot be repeated indefinitely since each proper subfield has size at most the square root of the previous size. After $j$ fixed restrictions the number of slopes is still at least a constant times the initial $k^c$. In the final field, decreasing $c$ if necessary, the same power upper bound on the largest slope mass holds with its own size $k$.

Suppose the hypothesis in the regular regime holds. Take $D$ to consist of zero and the ratios $a/a_0$ for the slopes in the hypothesis with $a_0$ fixed among them. This subset of $E$ has size at least $\eta k^c$ and lies in no proper subfield of $E$ for large indices. Apply the observation with $H=k$ to obtain every element of $E$ by boundedly many operations. Thus commutators with all the ratios of interest have bounded rank, proving the first assertion by comparison with $\Delta_{a_0}$.

Otherwise no such positive sublist exists. Suppose (4) fails. Restrict to a subsequence with the event of mass at least $\eta>0$. Use $D$ as before, now with the slopes of this event. Its size is at least $\eta p^{\epsilon R}$. Put $U=\operatorname{im}M$, of dimension $R+O_B(1)$ by the defect bound at $a_0$. For any nonzero $\lambda$ obtained by $j$ operations we have
$$
                      \dim(U\cap\lambda U)\ge R-O_{B,j}(1)
$$
since $M\lambda$ and $\lambda M$ differ by a map of bounded rank. Each such $\lambda$ therefore accounts for at least $p^{R-O_{B,j}(1)}$ pairs $u,v\in U\setminus\{0\}$ with $u=\lambda v$. These pairs determine $\lambda$, so there are at most $p^{R+O_{B,j}(1)}$ scalars. The field observation with $H=p^R$ now gives a subfield of size $k\le p^{R+O(1)}$ containing $D$. On restricting to the event, slopes are in one multiplicative coset and each has mass at most $\eta^{-1}p^{-\epsilon R}\le k^{-\epsilon/2}$ for large indices. This is the excluded possibility and proves Lemma 2.

