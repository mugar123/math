# Changing all common coordinates

27 December 2026. Working proof for the metric approach to problem 810.

Here is a way around the [fourth-word question](ordered-words.md). A uniform error per interval would be inadequate. We use extra coordinates before applying the ordinary density Hales–Jewett theorem.

## A finite observation

Fix positive integers $b,J$. Suppose we have shifts $g_a$ indexed by $a=(a_1,\ldots,a_b)$ with one index in each of $b$ successive disjoint sets of size $m$ in a linear order. Write $Q(a,c)=g_a g_c^{-1}$ in a metric group.

For a pair $a,c$ fix the set of indices $i$ where $a_i\ne c_i$ and fix both values there. Call this the difference data. Suppose that for each choice of difference data all the possible $Q(a,c)$ are covered by at most $J$ balls of radius $\lambda$. The covers can be different for different data.

If $m$ is sufficiently large in terms of $b,J$, we can keep two choices in each set so that
$$
      d(Q(a,c),Q(a',c'))\le 2\lambda                                      \tag{1}
$$
whenever the difference data are the same. In particular $b$ need not appear in the error.

Indeed, order each cover, assigning each pair a colour from $[J]$ by the first ball that works. For each of the $3^b$ patterns of $<,=,>$ between corresponding indices the colour is a function of one- or two-element subsets of the successive sets, one subset in each set. Apply the finite product Ramsey theorem to make this function constant, successively for all patterns. Here the product version follows by induction from ordinary finite Ramsey. Hold the first $b-1$ sets fixed with the sizes needed for induction, and apply Ramsey to the last set with the vector of all choices in those first sets as the colour data. Then apply induction in the first sets. For successive patterns choose sizes backwards from the desired final size two. Two pairs with the same difference data have the same pattern and use the same list of balls. This proves (1).

## Applying the observation to a long path

Use the notation and hypotheses of [the path construction](metric-paths.md). For fixed $b$ take the binary array of length $bm$ there. In the $i$-th group of $m$ bits use the string with one bit set at $a_i$ and the rest zero.

For fixed difference data, changing one shared index changes $Q$ by at most $16\epsilon$, since the whole group of $m$ bits is a common interval. The set of all $Q$ for these data lies in $A^2$ and can be reached from any one of them by at most $b$ such steps. In $A^2$ any part of a ball of radius $1/4$ is covered by at most $L$ balls of radius $2\epsilon$ for $L$ depending only on the two packing constants. The points reachable from a given point in $j$ steps are therefore covered by at most $L^j$ balls of radius $2\epsilon$. For the induction enlarge the previous balls by $16\epsilon$ and apply the local bound. In particular take $J=L^b$, **independent of $m$**. Choose $m$ large enough and apply (1). We get $2^b$ shifts still at pairwise distances greater than $1/20$, with
$$
      d(Q(s,t),Q(s',t'))\le 4\epsilon                                    \tag{2}
$$
for all binary pairs having the same difference data. The labels $0,1$ are in increasing order for the two choices retained in each block. This does not require the fourth-word implication.

## From such shifts to a rectangle

Suppose a partial table has $1$-separated coordinates $X_x,Y_y,Z_z$ within each of the three lists, and $d(X_xY_y,Z_z)\le\epsilon$ in any occupied cell of colour $z$. Suppose there are at least $\delta n^2$ occupied cells. Assume that for every fixed $b$ there are, at arbitrarily large orders in this family, $2^b$ shifts with (2) at pairwise distances greater than $1/20$. Assume also that both
$$
             \{X_x g_s^{-1}\}_{x,s},\qquad \{g_tY_y\}_{t,y}
$$
have covers by at most $Cn$ balls of radius $\epsilon$ each. The same $C,\delta>0$ must work for all $b$, and $\epsilon<10^{-4}$.

Choose the two centres $u,v$ independently uniformly from their lists. For each binary word $s$ use the row $x$ with $d(X_x,u g_s)\le\epsilon$, if it exists. For $t$ use the column $y$ with $d(Y_y,g_t^{-1} v)\le\epsilon$ if available. The choices are unique and distinct words give distinct available rows, respectively columns. Mark $(s,t)$ if both exist and form an occupied cell. For fixed $s,t$ every occupied cell is obtained from at least one pair of centres, and different cells cannot use the same pair. The expected marked fraction is at least $\delta/C^2$.

Take a pair of centres giving this density. View a pair of words as one word on $\{00,01,10,11\}$. By the [density Hales–Jewett theorem](https://arxiv.org/abs/0910.3926), for $b$ sufficiently large the marks contain a combinatorial line. The four settings on its nonempty variable set give four cells in two distinct rows and two distinct columns. The settings $00$ and $11$ have the same difference data. Their products $X_xY_y$ are within $2\epsilon$ of the corresponding $u Q(s,t)v$, so their colour coordinates are at distance at most $10\epsilon<1$. They have the same colour. This contradicts the condition in 810.
