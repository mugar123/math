# Small steps in a bi-invariant metric

27 December 2026. Working argument linked to [ordered words](ordered-words.md). The four-word question remains open here, but the [Ramsey argument](metric-ramsey.md) bypasses it for this application. The hypotheses here are also additional restrictions on the table.

## A path produces binary arrays of shifts

Let $G$ be a group with a bi-invariant metric, write $A^j$ for products of at most $j$ elements of a symmetric subset $A$ containing the identity, and let $n$ tend to infinity. The group and set may vary. Suppose that $A$ contains $c n$ elements at pairwise distance at least one, and that $A^3$ can be covered by at most $C n$ balls of radius $\epsilon$, where $0<\epsilon<10^{-4}$. Here $c,C$ are fixed. In $A$ join any two points at distance at most $1/20$. Assume that the component diameters in this **graph distance** are unbounded.

For every fixed integer $b$, at arbitrarily large orders in the sequence, we can find shifts $g_s\in A$, indexed by binary strings of length $b$, at pairwise distance greater than $1/20$, with this property. If $s,t$ agree on an interval and $s',t'$ replace their common substring there by another common substring, then
$$
                     d(g_s g_t^{-1},g_{s'}g_{t'}^{-1})\le16\epsilon.      \tag{1}
$$
For several disjoint intervals we can sum the bounds.

First, the part of $A^2$ inside any ball of radius $1/4$ is covered by a bounded number of balls of radius $2\epsilon$. For a $2\epsilon$-separated packing in this part, with strict distances, translate it on the left by the $c n$ separated elements. To see the separation between different translates, a fixed centre $u$ gives centres of the form $au$, at distances at least one. Thus the union is still separated by more than $2\epsilon$ and lies in $A^3$. Its size is at most $Cn$.

Take a shortest path $h_0,\ldots,h_N$ of arbitrarily large length. Points two or more steps apart have distance greater than $1/20$. For each fixed positive lag $a$, both lists of differences
$$
                 h_i h_{i+a}^{-1},\qquad h_i^{-1} h_{i+a}
$$
are covered by boundedly many $2\epsilon$-balls, where the bound may depend on $a$. Indeed a lag-$a$ difference lies within $1/20$ of the corresponding lag-$(a-1)$ difference by invariance. Apply the local covering estimate successively, starting with lag zero. Also allow negative lags by inversion. Colour each difference by its covering cell in the list for that lag. Equal colours at fixed lag guarantee distance at most $4\epsilon$.

We may work with a limiting pattern of these colours on the nonnegative integers. Only finitely many colours are used at each lag, so ordinary diagonal selection suffices. Every finite pattern in the limit occurs on a sufficiently long original path. We need positive integers $d_1,\ldots,d_b$ with $d_j>2+\sum_{i<j}d_i$ and a base $m$ such that at the indices
$$
                     m+\sum_j s_j d_j
$$
all relative differences of strings with the same tail after a cut have colours independent of that common tail, for either list. Here only pairs with fixed prefixes are being compared. We justify this finite cube selection below.

Write $g_s$ for the resulting path points. Changing a common suffix preserves both differences within $4\epsilon$. Changing a common prefix preserves the left quotient $g_s g_t^{-1}$ within $4\epsilon$ as well, since
$$
 d(a b^{-1},c d^{-1})=d(a^{-1}c,b^{-1}d)
$$
by bi-invariance. On the right, the comparison replaces a common suffix of the pair $(s,s')$ by the suffix of $(t,t')$. To handle a middle interval insert $w$ with the prefix and middle of $s$ and suffix of $t$, and $w'$ with the middle changed as prescribed. In the factorisation
$$
                 g_sg_t^{-1}=(g_sg_w^{-1})(g_wg_t^{-1}),
$$
the first difference changes a common prefix and the second a common suffix. The total cost is at most $8\epsilon$, which even improves (1).

### Finite cube selection

There is a convenient direct construction that needs no assumption of simultaneous recurrence of the colour sequences. Start with one vertex of offset zero and an infinite set of base indices. At any stage keep an infinite set of bases on which every pair of current vertices has fixed colours of the two differences. To extend, we need two translates of the same pattern with an infinite set of common possible bases. An arbitrary infinite set of bases need not have this property. Instead keep a set of **positive upper asymptotic density**. Some shift $d$ as large as prescribed has positive upper density of simultaneous occurrences. Indeed take many equally spaced translates at spacing larger than the prescribed bound. Along a subsequence giving positive density, a pair has intersection of positive upper density by Cauchy–Schwarz. This gives the required $d$ after translating back. On the intersection use finite pigeonholing to fix the new difference colours at positive upper density. The properties of all previous pairs persist in both copies. Start with all nonnegative integers. This proves the claimed finite construction.

## Application if the four-word step is available

Consider a partial Latin table with row, column and colour coordinates $X_x,Y_y,Z_z$ all $1$-separated within their respective families. An occupied cell of colour $z$ satisfies $d(X_xY_y,Z_z)\le\epsilon$. Assume at least $\delta n^2$ occupied cells, and that the row and column coordinates lie in $A$. The latter assumption can be replaced by requiring covers of $\{X_x\}A$ and $A\{Y_y\}$ by $O(n)$ balls of radius $\epsilon$.

Choose $u,v$ independently uniformly from the two lists of covering centres. For each string $s$ try to use a row with $d(X_x,u g_s)\le\epsilon$, and for $t$ a column with $d(Y_y,g_t^{-1}v)\le\epsilon$. These are uniquely determined if they exist. Different strings give different rows, respectively columns, by separation of the shifts. Mark $(s,t)$ if the corresponding cell exists and is occupied. Every pair of strings has probability at least $\delta/C^2$ of being marked if both covers have size at most $Cn$, by applying the covers to $X_x g_s^{-1}$ and $g_t Y_y$. Different occupied cells require different pairs of centres for fixed $s,t$.

If the four-word statement holds for one interval, it gives a fully marked rectangle in which the products of the two diagonal shifts are within $16\epsilon$ by (1). The corresponding colours are within $22\epsilon$ and hence equal. This contradicts the rainbow assumption. A fixed number of intervals with total error less than $1-6\epsilon$ also works.

The three-word result alone gives only three marked cells, with one of the two repeated-colour positions potentially missing. Also the argument says nothing directly about approximate sets with uniformly bounded components of small steps, or arbitrary Latin tables with no metric description.
