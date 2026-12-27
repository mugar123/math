# Ordinary octahedra in partial Latin squares

27 December 2026. A proposed result for Erdős problem 810.

Consider a partial Latin square $T$ of order $n$ with at most $Kn$ symbols for fixed $K$. Each symbol occurs at most once in each row and column. Suppose every fully occupied rectangle on distinct rows and distinct columns has four distinct symbols. An **ordinary octahedron** is an ordered pair of ordered rectangles with the same $2\times2$ symbol matrix in both, allowing degeneracies as in [Gowers and Long, Definition 1.7](https://arxiv.org/abs/1904.08732).

**Claim.** The number of ordinary octahedra in $T$ is $o_K(n^5)$.

The intermediate assertion is a density bound for products in metric groups with a **fixed** error. We give constants because choosing the error as a function of the density of an extracted table would give a circular argument.

## The metric assertion

Suppose rows, columns and symbols have coordinates $X_x,Y_y,Z_z$ in a group with a bi-invariant metric. Within each family distinct coordinates have distance at least one, meaning that the maps preserve this separation for distinct indices. The metric and group can depend on $n$. Suppose
$$
      d(X_xY_y,Z_{T(x,y)})\le e,\qquad e=10^{-20}                       \tag{1}
$$
wherever $T$ is occupied. Then the occupied set has size $o_K(n^2)$.

Suppose otherwise along a sequence with at least $\delta n^2$ occupied cells for fixed $\delta>0$. We first obtain small covers. This part follows the metric product estimates in Appendix A of [Gowers and Long](https://arxiv.org/abs/1904.08732) and the [earlier energy argument](../team/810/obstruccion/energia.md). Constants in cardinality bounds may depend on $K,\delta$, but no subsequent error tolerance depends on them.

### A dense restricted table

By the bipartite regularity lemma we can take a pair of linearly sized row and column sets of density at least $\delta/2$, regular to precision $\eta<\delta/20$. Writing $p$ for the pair density, discard the vertices on each side with fewer than $(p-\eta)$ times the size of the opposite side as neighbours. At most an $\eta$ proportion on either side is discarded. Write $U,V$ for the remaining row and column coordinates. Each row has linearly many occupied entries in $V$.

For every $u\in U,v\in V$ there are $\Omega(n^2)$ three-edge walks from $u$ to $v$ within the original pair. Indeed there are this many edges between their original neighbourhoods by regularity. Their ordered triples of symbols $z_1,z_2,z_3$ determine the walks for fixed endpoints by the partial Latin property and satisfy
$$
       d(uv,Z_{z_1}Z_{z_2}^{-1}Z_{z_3})\le 3e.
$$
Products at distance greater than $6e$ therefore use disjoint lists of triples. A maximal such packing covers $UV$ by $O(n)$ balls of radius $6e$.

We also cover $UU^{-1}$ by $O(n)$ balls of radius $24e$. For $u,u'\in U$ use
$$
                 u(u')^{-1}=(uv)(u'v)^{-1}\qquad(v\in V).
$$
Replacing both factors by covering centres costs $12e$. For fixed $u,u'$ the centre pairs are distinct as $v$ varies, by separation. A packing at distances greater than $24e$ uses disjoint sets of $\Omega(n)$ pairs among $O(n^2)$ possibilities.

### Popular differences

There are $\Omega(n^3)$ quadruples in $U$ satisfying
$$
      d(u v^{-1},u'(v')^{-1})\le48e
      \quad\Longleftrightarrow\quad d((u')^{-1}u,(v')^{-1}v)\le48e
$$
by Cauchy–Schwarz on the last cover and bi-invariance. Each first pair $(u',u)$ has at most $|U|$ matching second pairs $(v',v)$ by separation. For a sufficiently small fixed $\gamma>0$ form
$$
 A=\{a^{-1}b:a,b\in U,\quad
      |\{(w,t)\in U^2:d(a^{-1}b,w^{-1}t)\le48e\}|\ge\gamma n\}.
$$
This set is symmetric and contains $1$. There are $\Omega(n^2)$ pairs giving elements of $A$, so for some $u_0\in U$ we have $S=u_0^{-1}U'\subseteq A$ with $U'\subseteq U$ of linear size. It is $1$-separated. Keep the table on $U'\times V$, which still has $\Omega(n^2)$ occupied cells.

Take $h=1024$ and $\epsilon=10^{-10}$. For $1\le k\le200h$ the sets $A^k$ and $A^k V$ have covers by $O_k(n)$ balls of radius $\epsilon$. In fact, for fixed $a_1,\ldots,a_k\in A$ choose independently $(w_i,t_i)\in U^2$ with $d(w_i^{-1}t_i,a_i)\le 48e$. Fix $t_0\in U$. Use the product
$$
       (t_0w_1^{-1})(t_1 w_2^{-1})\cdots(t_{k-1}w_k^{-1})(t_k v)
$$
to approximate $t_0a_1\cdots a_k v$. Take $v\in V$ for the second cover and take one fixed $v\in U^{-1}$ for the first. Replace each parenthesis by a covering centre for $UU^{-1}$ or $UV$ as applicable. The total error is at most
$$
          (48k+24(k+1))e < \epsilon/2.
$$
For each fixed target and fixed representation of it, the $(\gamma n)^k$ or more choices give distinct lists of centres. Indeed $t_0$ and the first centre determine $w_1$, then $a_1,w_1$ determine $t_1$, and so on by separation. There are $O_k(n^{k+1})$ lists. Targets at distances greater than $\epsilon$ use disjoint lists. A maximal such packing, undoing the fixed translations, proves the assertion.

### Shifts and rectangles

Apply the [shift lemma](metric-quotient.md) to $A,S$. Its other inputs are the [sampling lemma](../team/810/obstruccion/sanders.md), [path construction](metric-paths.md), [Ramsey selection](metric-ramsey.md) and [Breuillard, Green and Tao, Theorem 2.10](https://arxiv.org/abs/1110.5008). For any fixed $b$ we obtain the shifts required in the last section of [the Ramsey note](metric-ramsey.md). Since all shifts lie in $A^{48h}$ and $U'\subseteq u_0 A$, the two covers for that section are provided by $u_0 A^{48h+1}$ and $A^{48h}V$. Their bounds are independent of $b$. With (1) the rectangle argument there gives the desired contradiction. This proves the metric assertion.

## Return to arbitrary partial Latin squares

Pad the three index sets by unused elements to a common size $N=\max(n,|\operatorname{im} T|)=O_K(n)$. If the octahedron claim fails there are at least $\kappa N^5$ ordinary octahedra for fixed $\kappa>0$ along a subsequence. Apply [Gowers and Long, Theorem 1.9](https://arxiv.org/abs/1904.08732) with their integer parameter $b=10^{20}$. We obtain a restriction to a subset of at least $c(\kappa,b)N^2$ occupied cells satisfying (1). The separation of indices is explicit in their proof of Proposition 6.1. If infinite distances occur one may truncate the metric at two, preserving bi-invariance. Restricting cells preserves the rainbow condition. Since the positive lower bound on density is fixed along the subsequence, the metric assertion gives a contradiction.

## Consequences and scope

With $M_a$ the partial permutation matrix of symbol $a$ and $L(W)=n^{-1}\sum_a M_a W^\top M_a$, we obtain
$$
                  \operatorname{tr}(L^4)=o_K(n).
$$
Indeed put $R(a,b,c,d)=\operatorname{tr}(M_a M_b^\top M_c M_d^\top)$, which counts ordered rectangles with symbol rows $(a,d),(b,c)$. Expanding the trace of the operator and applying Cauchy–Schwarz gives
$$
        n^4\operatorname{tr}(L^4)
          =\sum_{a,b,c,d} R(a,b,c,d)R(a,d,c,b)
          \le\sum_{a,b,c,d} R(a,b,c,d)^2=o_K(n^5).
$$
The last sum counts ordinary octahedra. See also [the calculation with auxiliary labels](../team/810/obstruccion/latentes.md). In particular the number of singular values above any fixed positive threshold is $o_K(n)$. This can still grow with $n$.

The assertion on products includes the exact group case, for which the use of BGT and density Hales–Jewett is already present in [Davis and Codex](https://github.com/1337isnot1337/solved-conjectures/blob/cec7d68be58efa8ac2991f955173f16606833b22/research/erdos-burr-graham-sos-rainbow-four-cycle/ARBITRARY-GROUPS.md). For background on metric approximate subgroups with control on several scales see [Hrushovski and Rodríguez Fanlo](https://arxiv.org/abs/2209.01262). Here we require only the fixed scale obtained above.

The octahedron bound by itself is compatible with density one when the rainbow condition is dropped. Here is an explicit example from the [independent review](../review/octahedra.md). On $\mathbb Z/5\mathbb Z$ use the addition table, replacing each diagonal entry by a new symbol $\infty$. Adjoin a row and a column by putting $T(x,\infty)=T(\infty,x)=2x$, and set $T(\infty,\infty)=\infty$. This is Latin because doubling permutes the original symbols. Rows $0,1$ and columns $0,2$ give the matrix with rows $(\infty,2),(1,3)$. Rows $4,0$ and columns $1,3$ give $(0,2),(1,3)$.

In a full Latin square of order $q$ there are exactly $q$ rectangles with any specified three entries at the same three corners. Indeed the row of the corner adjacent to the other two can be chosen freely and the rest is forced. The sum of squared counts over choices for the last entry is at most $q^2$, strictly less when the completion is sometimes different. Thus the example has fewer than $6^5$ ordinary octahedra. In fact the [direct enumeration](../experiments/metric_lifts.py) gives $4296$. The count multiplies in Cartesian products by independence of the coordinate equations. The $k$-fold product has order $6^k$ and octahedron count divided by the fifth power of its order equal to $(179/324)^k$, tending to zero. A solution of problem 810 still has to decide existence of positive density under the rainbow condition in this regime.
