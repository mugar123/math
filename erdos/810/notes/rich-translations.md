# Rich translations in a sparse list

28 December 2026. A lemma for [letterwise permutations of ternary words](ternary-words.md) in problem 810.

## A bound below the full exponential rate

Fix a prime $p$ and a constant $\delta>0$. Put $V=\mathbb F_p^k$. For each $b$ in a set $B\subseteq V$ take at least $\delta|V|$ cells on the graph $y=x+b$ and mark them with the symbol $b$. Assume that no full rectangle of marks repeats a symbol.

**Lemma.** For some $\eta>0$ depending only on $p,\delta$ one has
$$
                         |B|\le C |V| \exp(-\eta k).                 \tag{1}
$$
This bounds the size of the list even when the marks have vanishing total density in the board. The order of magnitude of the loss matters for the application. An estimate $o(|V|)$ alone would not give the needed control of projections.

Suppose to the contrary that $k\to\infty$ and $|B|=p^{k-o(k)}$. We first find, for every fixed $l$, a translate in $B$ of
$$
                  \Big\{\sum_{i=1}^l t_i h_i:t_i\in\{-1,0,1\}\Big\}
$$
with $h_1,\ldots,h_l$ linearly independent. Suppose the current set of possible centres $S$ has size $p^{k-o(k)}$. For odd $p$ the [Ellenberg–Gijswijt bound](https://arxiv.org/abs/1605.09223) gives constants $C_p$ and $\lambda_p<p$ such that a set with no nonconstant three-term progression in dimension $d$ has size at most $C_p\lambda_p^d$. Take $d=o(k)$ sufficiently large that this is at most $|S|p^{d-k}/2$. A uniform injective affine image of $\mathbb F_p^d$ contains a nonconstant progression in $S$ with probability at least $|S|/(2p^k)$, by the mean size of the intersection and its upper bound $p^d$. There are at most $p^{2d}$ choices of centre and step in the small space. Each nonconstant one maps uniformly onto the ordered pairs of a centre and nonzero step in $V$. Thus there are $p^{2k-o(k)}$ pairs $(x,h)$ with $x,x+h,x-h\in S$, $h\ne0$. For $p=2$ the same conclusion follows from $|S|(|S|-1)$ ordered pairs.

Discard steps in the span of those already chosen, losing at most $p^{k+l}$ pairs. Some remaining $h$ has $p^{k-o(k)}$ centres. Retain all its centres as the new $S$ and append $h$ to the list. Iterating from $S=B$ proves the assertion.

Fix a centre $b$ of the resulting configuration. Sample rows and columns indexed by binary words $i,j$ of length $l$ by
$$
               x_i=x_0+\sum i_t h_t,\qquad
               y_j=x_0+b+\sum j_t h_t .
$$
Each side is indexed injectively. With a uniform $x_0$ each cell has probability at least $\delta$ of being marked since its difference belongs to $B$. Fix $x_0$ giving at least this density. With the alphabet of pairs $00,01,10,11$, the [density Hales–Jewett theorem](https://arxiv.org/abs/0910.3926) gives a combinatorial line of marks for sufficiently large fixed $l$. The four cells form a rectangle. Its $00$ and $11$ cells have the same difference, a contradiction. This proves (1).

## Restriction to positions

Consider now the board on two copies of $Q^k$, where $Q$ is a fixed finite set. Every symbol $z$ has at least $\delta n$ marks, $n=|Q|^k$, on the graph of a permutation $p_z$ acting separately in each position. The marked cells are distinct across the list, but the supporting permutations may coincide. Again all full rectangles of marks must be rainbow.

Take $s$ positions. Suppose on a sublist the action on these positions, after fixed independent changes of coordinates on the two sides, consists of translations on $\mathbb F_p^d$, $p^d=|Q|^s$. Then the sublist has at most
$$
                             C n\exp(-\eta d)                        \tag{2}
$$
symbols, with constants depending on $p,\delta$. In fact, fix the other row letters uniformly. On average at least a fraction $\delta/2$ of the sublist still have density at least $\delta/2$ on the resulting row section. Fix a choice giving this fraction. Group those symbols by their image on the fixed letters, with at most $n/p^d$ groups. In each group the marks are on one common square of side $p^d$. A given translation supports at most $2/\delta$ of the retained symbols there. Keep one of each kind and apply (1) with density $\delta/2$. This proves (2).

In particular for $Q=\mathbb F_p$ and maps
$$
                        p_z(x)_i=a_{z,i}x_i+b_{z,i},
                        \qquad a_{z,i}\ne0 ,
$$
every specified pattern of slopes on $s$ positions occurs at most $Cn\exp(-\eta s)$ times in the list. Indeed one can absorb these slopes into the row coordinates. At $p=3$ this includes all permutations of each letter.

