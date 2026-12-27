# Fixed points of coordinate swaps

27 December 2026. A reduction for the full question. The starting object is a proper partial Latin square. Passing to this setting from arbitrary graphs uses the triangle-removal argument in [graphon.md](../team/810/orquestador/graphon.md). Keeping a fixed positive fraction instead also follows by bounding the second moments of the sizes of monochromatic stars on each side.

Let $A$ be the occupied cells in an $n$ by $n$ table and $M_i$ its colour classes, for $1\le i\le m$, $m\le Cn$. Choose $D=n+2m$ and add $D$ dummy rows and $D$ dummy columns, all unoccupied.

**Completion.** There are $m$ permutations $p_i$ of a common set of $N=n+D$ labels with disjoint graphs, such that each $p_i$ has precisely $M_i$ in the original rectangle. To construct the next permutation, keep $M_i$, send unmatched original rows injectively to dummy columns, and match the unmatched original columns injectively to dummy rows. At every choice at most $m-1$ partners were used in earlier permutations and fewer than $n$ have been used in this step. The two remaining dummy sets have equal size $s\ge D-n=2m$. Their bipartite graph of unused pairs has minimum degree at least $s-(m-1)\ge s/2$, so Hall gives a perfect matching.

The construction permits empty classes. A full Latin square could be obtained by decomposing the regular residual bipartite graph, but no condition is imposed on the swaps corresponding to those extra symbols.

**Exact equivalence.** On $[N]^2$ let $R_i(x,y)=(p_i^{-1}(y),p_i(x))$. This involution fixes the graph of $p_i$ pointwise. Then

$$
 A\cap R_i A=M_i \quad(1\le i\le m)
$$

if and only if every full rectangle of the original table is rainbow. Indeed, both a moved cell and its mate can belong to $A$ only if the two fixed corners $(x,p_i(x)),(p_i^{-1}(y),y)$ lie in the original rectangle. Those corners then belong to $M_i$. The converse follows by choosing the colour on a repeated diagonal. Properness handles adjacent edges.

Conversely, for *any* disjoint permutations, suppose $A$ is a subset of the union of their graphs and $A\cap R_i A\subseteq\operatorname{Fix}R_i$ for each $i$. Colour each occupied cell by the unique graph containing it. Any full rectangle with a repeated colour violates the displayed condition. The use of dummy points therefore costs only a constant factor in the density. A family on orders with bounded successive ratios suffices for a positive answer after adding isolated vertices. To disprove the assertion it would suffice to prove that every such family has density tending to zero.

**What is still needed.** With counting inner product and $L=m^{-1}\sum_i R_i$ acting on functions,

$$
 \langle 1_A,L1_A\rangle=|A|/m.
$$

A lower bound of order $N^2$ for the left side at any fixed positive density would finish the negative direction. A small odd power of $L$ does not give the required one-step estimate. Large negative eigenvalues really occur, and even a large independent set can exist without the condition that each selected point belongs to a fixed graph.
