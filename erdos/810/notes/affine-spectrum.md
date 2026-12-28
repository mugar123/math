# Translation frequencies of simultaneous affine swaps

28 December 2026. A uniform estimate for lists of lines over prime fields. The slopes need not be distinct. The list and the masks used in the application can be unrelated to field formulas.

Let $p$ tend to infinity through primes. Let $\mathcal A$ be a set of $r\asymp p$ distinct pairs $(a,b)\in\mathbb F_p^\times\times\mathbb F_p$, with
$$
                  \max_{\ell\ \text{affine line}}
                             |\ell\cap\mathcal A|=o(p).           \tag{1}
$$
Average uniformly over $(a,b)\in\mathcal A$. Write
$$
               R_{a,b}(x,y)=((y-b)/a, ax+b),\qquad
               S_{a,b}=R_{a,b}\times R_{a,b}.
$$
Let $T$ average the pullbacks by $S_{a,b}$ on the space of two cells with uniform probability measure. Let $\Pi$ average simultaneous translations of the two cells by the same vector of $\mathbb F_p^2$.

**Lemma.** We have $\|T(1-\Pi)\|_{\rm op}=o(1)$.

## The matrices on translation frequencies

Write $e(t)=\exp(2\pi i t/p)$. Decompose functions by their translation frequencies $(u,v)$, using the characters $e(ux+vy)$ of the first cell and arbitrary coefficients depending on the difference of the two cells. The frequency is carried to $(av,u/a)$ with multiplier $e((v-u/a)b)$. The operator on the difference variable is unitary and depends only on the slope. The zero frequency is just the range of $\Pi$ and is invariant.

The other orbits to consider are the hyperbolas $uv=h\ne0$, and the two punctured axes taken together. Index a hyperbola by $v$, and use the nonzero coordinate on each axis. Put $B_a=\{b:(a,b)\in\mathcal A\}$ and
$$
                     f_a(t)=r^{-1}\sum_{b\in B_a}e(tb).
$$
On one cell the matrix for a hyperbola, with row $w$ and column $v$, is
$$
                    M_{w v}=f_{h/(wv)}(v-w).                    \tag{2}
$$
On the axes there is an off-diagonal block from $(v,0)$ to $(0,w)$ with entries
$$
                    M_{wv}=f_{v/w}(-w),                        \tag{3}
$$
and its adjoint in the other direction.

The norm of the two-cell action on each such orbit equals the norm of the one-cell action. To see it square both operators. A two-step path acts on differences by a diagonal transformation of reciprocal entries. It is determined by the two frequency endpoints, since its transpose sends the initial nonzero frequency to the final one. Let $U_{w v}$ be the pullback on differences for endpoints $v,w$ in the same even-step orbit, allowing all slopes. Then $U_{w t}U_{t v}=U_{w v}$ by composition. The blocks of the squared two-cell operator are the entries of the squared one-cell operator times $U_{w v}$. Conjugate by the block diagonal unitary given by $U_{w v_0}$ for a fixed base frequency $v_0$ on each even-step orbit. The result is the scalar squared matrix tensored with identity. Self-adjointness proves the assertion. It remains to show that (2) and (3) have norm $o(1)$ uniformly.

## Slopes occurring a bounded number of times

First suppose
$$
                         \max_a |B_a|\le K                      \tag{4}
$$
for a fixed $K$. We use the fourth moment of the one-cell action.

The number of quadruples $g_1 g_2^{-1}g_3 g_4^{-1}=1$ with $g_i$ in the affine group list $g:x\mapsto ax+b$ is $o(p^3)$. Otherwise the noncommutative Balog–Szemerédi–Gowers theorem, [Tao, Theorem 5.4](https://arxiv.org/abs/math/0601431), gives a bounded-constant approximate group $H$ of size $O(p)$ with a translate containing $\gg p$ list elements. Indeed positive normalized energy gives $\gg p^2$ pairs with product in a set of size $O(p)$ by keeping popular products. We may conjugate $H$ to put the translate on the left. Its projection to slopes has size $\gg p$ by (4). If two elements of $H$ fail to commute, their commutator is a nonidentity translation in $H^4$. Conjugating it by $H$ gives $\gg p$ translations in $H^6$, whence $|H^7|\gg p^2$, impossible for a bounded-constant approximate group. If $H$ commutes, it fixes the unique fixed point of one of its members of nonidentity slope. Thus the translate sends one given point to one given point, contrary to (1).

A product of four swaps on one cell has diagonal linear part with reciprocal entries. It has trace zero on each nonzero frequency orbit unless the alternating product of the slopes is one. This occurs with probability $O(1/p)$ under (4), by fixing three of them. When the linear part is the identity and the translation is zero, the vertical coordinate in particular undergoes an identity product of the form just counted. Thus these products have probability $o(1/p)$. For a nonzero translation the trace on a hyperbola is
$$
                 \sum_{v\ne0}e(U/v+Vv)
$$
with $(U,V)\ne(0,0)$, and is $o(p)$ uniformly. For a direct proof the sum of fourth powers of the absolute values over $U,V$ is $p^2$ times the additive energy of $\{(1/v,v):v\ne0\}$, at most $3p^4$. Indeed a nonzero sum of two points determines the two summands up to order, while zero has at most $p-1$ representations. Each displayed value for a nonzero frequency pair recurs at least $p-1$ times by scaling. This gives $O(p^{3/4})$. On the axes we apply the affine quadruple bound separately on both coordinates. The horizontal action is an alternating product of inverses and maps, for which the count is the same by a cyclic shift. The trace on each punctured axis for a nonzero translation in its coordinate is $-1$.

It follows that the trace of the fourth power of every one-cell block tends uniformly to zero. Since the operator is self-adjoint this proves the required norm bound under (4).

## Slopes of unbounded multiplicity

Suppose now that all nonempty $B_a$ have size tending uniformly to infinity. We claim that even the entrywise absolute matrices in (2) and (3) have norm $o(1)$.

Suppose otherwise. With $w_a=|B_a|/r$ the absolute matrices have row and column sums at most one since every slope occurs once per row or column. A fixed lower bound on the norm provides a set $V\subseteq\mathbb F_p^\times$, $|V|=N$, with
$$
                      \sum_{u,v\in V}|M_{uv}|\gg N.              \tag{5}
$$
For details, take two nonnegative unit vectors realizing the norm and replace both by their sum normalized, losing at most a factor four. In the resulting quadratic form, entries with vector weights differing by a factor more than $R$ contribute at most $2/R$ by the row and column sums. For all other entries the product of weights is at most $R$ times the minimum of their squares. Integrating indicators of common superlevel sets of the squared weights gives (5) for some level, with $R$ fixed sufficiently large.

For fixed $a$, at most $N$ terms on the left of (5) have that slope, and their sum of squares is at most $2p|B_a|/r^2\ll w_a$ by Parseval. In fact on the hyperbola the difference $v-u$ for $uv=h/a$ is at most two-to-one in $u$, and on the axes the argument is $-u$. In particular $N\to\infty$ by $\max w_a=o(1)$ and (5). Slopes with $w_a<\eta/N$ contribute at most $\eta N$ since there are at most $N^2$ entries. Those with $w_a>K'/N$ contribute at most
$$
               \sum_{w_a>K'/N} O(\sqrt{Nw_a})\ll N/\sqrt{K'} .
$$
Choose $\eta$ small and $K'$ large. By (5) at least $cN$ slopes with $w_a\asymp1/N$ each have at least $cN$ terms of modulus at least $c w_a$, for some fixed $c>0$. This follows by averaging, since there are $O(N)$ remaining slopes. Since $|B_a|\asymp p/N$ and the minimum nonzero multiplicity diverges, $N=o(p)$.

For each of those slopes consider the set $Y_a$ of frequency arguments of the large terms. It has size $\gg N$ and is contained in the large spectrum
$$
             \left\{t:\left|\sum_{b\in B_a}e(tb)\right|\ge c |B_a|\right\}.
$$
Every subset of this spectrum of size $\asymp N$ has additive energy $\gg N^3$. Indeed choose complex weights of modulus one on the subset to align the inner sums. Hölder gives for the resulting exponential sum over the subset a fourth moment, summed over $b\in\mathbb F_p$, at least $c^4 |B_a|$ times the fourth power of its size. Orthogonality bounds that fourth moment by $p$ times its additive energy. By the Balog–Szemerédi–Gowers theorem we can retain $\gg N$ elements of $Y_a$ with doubling bounded independently of $a,p$.

### The two axes

For (3) this means there are sets $U_a\subset V$ of size $\gg N$ and bounded doubling with $a U_a\subseteq V$. Fix one such $X=U_b$ with $|X\cap U_a|\gg N$ for $\gg N$ choices of $a$. Such a $b$ exists by summing squared multiplicities in $V$. Thus $\gg N$ dilates $aX$ each meet $V$ in $\gg N$ points. A second application of the same argument gives a fixed $a_0$ with $|a_0 X\cap a X|\gg N$ for $\gg N$ choices of $a$. By the Ruzsa triangle inequality $|X+(a/a_0)X|\ll N$ for each of those choices, using the large intersection and bounded doubling. This contradicts [Lemma 1](scalar-stabilizers.md).

### The hyperbolas

For (2) relabel the chosen slopes by $s=h/a$. There are $\gg N$ distinct $s$ with subsets $U_s\subset V$ of size $\gg N$ such that
$$
             \phi_s(U_s)\ \text{has bounded doubling},\qquad
             \phi_s(u)=u-s/u.
$$
This follows by taking preimages of the retained differences, reversing the sign if needed. By the third moment of the multiplicities of these sets in $V$, we can fix distinct $a,b$ such that
$$
            |U_a\cap U_b\cap U_s|\gg N
$$
for $\gg N$ values $s$ different from $a,b$. Write $X=\phi_a(U_a),Y=\phi_b(U_b)$. These sets have size $\asymp N$. On the triple intersection the map $u\mapsto(\phi_a(u),\phi_b(u))$ is an invertible linear change of coordinates on the hyperbola $(u,1/u)$. As in the fourth moment calculation, the sums of pairs of these points give $\gg N^2$ distinct points $(x,y)$ in $(X+X)\times(Y+Y)$. For
$$
                  \lambda_s=(s-a)/(b-s)
$$
their $x+\lambda_s y$ have only $O(N)$ possible values. Indeed $\phi_s$ is a nonzero multiple of $\phi_a+\lambda_s\phi_b$, and $\phi_s(U_s)$ has bounded doubling.

Some fibre therefore has $\gg N$ points. In other words $X+X$ and a translate of $-\lambda_s(Y+Y)$ have an intersection of size $\gg N$. The Ruzsa triangle inequality using this intersection and the iterated sum bounds yields $|X+\lambda_s Y|\ll N$. Comparing to one fixed $\lambda_{s_0}$ by the same inequality gives $|X+(\lambda_s/\lambda_{s_0})X|\ll N$ for $\gg N$ distinct ratios. This too contradicts [Lemma 1](scalar-stabilizers.md).

## Combining the multiplicities

For a general violating sequence let $\beta_k$ be the limiting proportion of pairs whose slope occurs at most $k$ times, passing to a subsequence so that all limits exist. Put $\beta=\lim_k\beta_k$. Choose $k(p)\to\infty$ slowly enough that the proportion with multiplicity at most $k(p)$ tends to $\beta$. Above $k(p)$ the second argument applies to the renormalized law if $1-\beta>0$. For fixed $k$ below $k(p)$ the argument under (4) applies to the part of multiplicity at most $k$ if $\beta_k>0$. Pieces of negligible mass contribute negligibly by contraction. The remaining piece has mass tending to $\beta-\beta_k$. Let $k$ tend to infinity. This proves the lemma.
