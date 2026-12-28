# An octahedron estimate with only one part bounded

28 December 2026. Working note for Erdős problem 810.

Represent a proper partial table by a subset $H$ of a product of three finite sets. Any two coordinates determine the third on $H$. One *specified* part is the symbol set, and every full rectangle of the table on two distinct rows and two distinct columns must have four distinct symbols. We will not assume this property for any other choice of symbol set.

Write $O(H)$ for the ordinary octahedron count from [the estimate for square tables](octahedra.md), including degeneracies. We can name the three parts $X,Y,Z$ in any order. When $X$ is treated as a set of labels on a bipartite graph between $Y$ and $Z$, let $R(p)$ be the number of ordered rectangles of label matrix $p\in X^{2\times2}$. Then
$$
                  O(H)=\sum_p R(p)^2.
$$
This holds for all three choices of $X$. To see the symmetry, count assignments of values to $x_{jk},y_{ik},z_{ij}$ for $i,j,k\in\{0,1\}$ with $(x_{jk},y_{ik},z_{ij})\in H$ for every $i,j,k$. The two layers for fixed $i$ give the pair of rectangles labelled by $X$. The other two ways to take layers give the same count.

**Claim.** If $|X|\le s$, $d_x$ is the number of triples containing $x$ and $S=\sum_{x\in X}d_x^2$, then
$$
                           O(H)\le o_{s\to\infty}(1)\,s^2 S.              \tag{1}
$$
This is uniform in the sizes of $Y,Z$, including sizes growing faster than every function of $s$. In particular, if we retain any $s$ rows, any $s$ columns or any $s$ colours of a table with all three part sizes at most $n$, there are $o(s^3n^2)$ ordinary octahedra on the retained triples. Keeping the original choice of symbols is important when invoking the square result.

## Two bounded parts

For any triple $e=(x,y,z)$ the number of octahedra with $e$ in a prescribed corner is at most $d_xd_yd_z$. Indeed choose one other triple through each of its three vertices. These are the three adjacent corners in the cube description. Each of the next three corners is now specified by two of its entries, and the final corner is forced.

Let $B_s$ be the supremum of $O(H)/s^5$ over all allowed tables with **any two** part sizes at most $s$, allowing arbitrary finite size in the remaining part. Then $B_s\to0$. All degrees are at most $s$ and there are at most $s^2$ triples. Delete all vertices of degree below $\alpha s$ in the unbounded part, for $0<\alpha<1$. The octahedra lost number at most $8\alpha s^5$ by the prescribed-corner bound. The remaining part has at most $s/\alpha$ vertices. Pad all three parts to order $\lceil s/\alpha\rceil$ with unused indices, keeping the original symbol part. The [square result](octahedra.md) gives $o_\alpha(s^5)$ octahedra. Let $s$ tend to infinity and then $\alpha$ to zero.

In particular, for $|X|\le s,|Y|\le t\le s$ and arbitrary $|Z|$, we have
$$
            O(H)\le\min(B_s s^5,s^2 t^3)\le B_s^{1/3}s^3 t^2.         \tag{2}
$$
In the elementary bound there are at most $st$ triples and the degrees on $X,Y,Z$ are at most $t,s,t$, respectively.

## One bounded part

Return to $|X|\le s$ and arbitrary $|Y|,|Z|$. Use the labelled bipartite graph on $Y,Z$. Its degrees are at most $s$. For an ordered rectangle $Q=(y_1,y_2,z_1,z_2)$ let $w(Q)=R(p(Q))$ and
$$
      c(Q)=|N(y_1)\cap N(y_2)|,
$$
where the neighbourhood lies in $Z$. In particular $c(Q)\ge1$. Since $\sum_Q w(Q)=O(H)$, Cauchy–Schwarz gives
$$
         O(H)^2\le
           \left(\sum_Q w(Q)/c(Q)\right)
           \left(\sum_Q w(Q)c(Q)\right).                              \tag{3}
$$

The first factor is at most $s S$. Fix the first edge $(y_1,z_1)$, of label $x$. For each of at most $s$ choices of $y_2$ adjacent to $z_1$, there are exactly $c(Q)$ choices of $z_2$, a number independent of $z_2$. We always have $w(Q)\le d_x$ because the first edge and the remaining labels force a rectangle uniquely when it exists. Sum $s d_x$ over first edges.

For the other factor, for each $z\in Z$ put $H_z=H|_{Y\in N(z)}$, retaining every triple whose $Y$-coordinate is adjacent to $z$. A rectangle is retained for exactly $c(Q)$ values of $z$. Write $R_z$ for the pattern counts in $H_z$. Thus using (2) with $t=d_z$,
$$
 \begin{aligned}
    \sum_Q w(Q)c(Q)
       &=\sum_{z\in Z}\sum_p R_z(p)R(p)\\
       &\le \sqrt{O(H)}\sum_z\sqrt{O(H_z)}\\
       &\le \sqrt{O(H)} B_s^{1/6}s^{3/2}\sum_z d_z\\
       &\le \sqrt{O(H)} B_s^{1/6}s^2\sqrt S .
 \end{aligned}
$$
In the last line $\sum_z d_z=|H|=\sum_x d_x\le\sqrt{sS}$. Combining with (3), and dividing when $O(H)>0$, proves
$$
                         O(H)\le B_s^{1/9}s^2 S .
$$
This gives (1).

## Why a bound on a part matters

Replacing $s$ in (1) by the maximum degree of the bipartite graph is in general false. For $i,j,k\in[q]$ take rows $(i,j)$, columns $(i,k)$ and symbols $(j,k)$, inserting all these triples. This is proper, and every full rectangle on distinct rows and columns lies in a single $i$-block with four distinct symbols. There are $q^3$ triples and every degree equals $q$. Each pair of rows with common first index $i$ and each pair of columns with that first index gives a rectangle, with $q$ choices for a second rectangle of the same symbol matrix. There are exactly $q^6$ ordinary octahedra. Using $s=q$ and the symbol part for $X$ would give $s^2 S=q^6$ even though $|X|=q^2$.

The proof of (1) does not give a contradiction for a general hypothetical dense family in 810. It rules out a concentration of octahedra even when it occurs only in a growing number of selected labels.

## Diffuse weights on the labels

We give a weighted extension with the same uniformity. Take $\lambda_x\ge0$, with $\sum_x\lambda_x=1$ and $\max_x\lambda_x\to0$, allowing unrestricted finite sets in all three parts. Write $\lambda(p)$ for the product of the four label weights, including repetitions. Then
$$
     O_\lambda(H):=\sum_p\lambda(p)R(p)^2
           =o\left(\sum_x\lambda_x^2d_x^2\right).                       \tag{4}
$$
In this and subsequent little-oh estimates the quotient is taken as zero when the denominator vanishes. The error depends only on the maximum weight.

Let $M_x$ be the zero-one matrix on $Y\times Z$ of the edges labelled $x$. For $p$ with rows $(a,d),(b,c)$ we have
$$
 R(p)=\operatorname{tr}(M_a M_b^\top M_c M_d^\top).
$$
Hence $O_\lambda(H)=\|\sum_x\lambda_x M_x\otimes M_x\|_{S_4}^4$, where the fourth power of the Schatten norm is the sum of fourth powers of singular values.

### The case of comparable degrees

First suppose $d_x\le D$. For $t>0$ put $s_t=|\{x:\lambda_x\ge t\}|$. Integrating the operators for these label restrictions and using the triangle inequality and (1) gives
$$
            O_\lambda(H)^{1/4}
            \le \sqrt D \int_0^\infty \eta(s_t)\,s_t^{3/4}\,dt,
$$
where $\eta$ is bounded and tends to zero at infinity. The same restriction of $H$ keeps the full degree of each retained label and satisfies the original rainbow condition. If $b=\|\lambda\|_2$, then $s_t\le\min(1/t,b^2/t^2)$ and
$$
           \int_0^\infty s_t^{3/4}\,dt\le 6\sqrt b
$$
by splitting at $t=b^2$. The contribution from $s_t\le L$ for fixed $L$ is at most $L^{3/4}\max_x\lambda_x=o(\sqrt b)$ since $b\ge\max_x\lambda_x$ and $b\to0$. Thus $O_\lambda(H)=o(D^2 b^2)$. This proves (4) when all positive-weight label degrees are between $D/C_0$ and $D$ for a fixed constant $C_0$.

### Removing degree restrictions, with a second table

Let $H'$ be any other partial Latin table with labels in $X$ on any two parts, with no rainbow condition needed. Use $d'_x,R'(p)$ for its label degrees and counts. We prove
$$
     \sum_p W(p):=\sum_p \lambda(p)R(p)R'(p)
       =o(B^2),\qquad B^2=\sum_x\lambda_x^2 d_x d'_x .                    \tag{5}
$$
This gives (4) upon taking $H'=H$. It allows a fixed relabelling of the rectangle corners in the second count by transposing or reversing the order of either axis, since those operations can be included in the choice of parts or the order of counting.

For each corner $i$ of $p$ use $j$ for the opposite corner and $k,l$ for the two adjacent ones. In expressions with indices $i,j,k,l$ write $\lambda_i=\lambda_{p_i}$ and similarly for degrees. Define
$$
     Q_i(p)=\lambda_i^2\lambda_k\lambda_l R(p)d'_i,
     \qquad
     Q'_i(p)=\lambda_i^2\lambda_k\lambda_l R'(p)d_i .
$$
Each of the eight quantities sums to at most $B^2$. For the first, fix the label at $i$, one of the $d_i$ edges of this label in $H$, and the two adjacent labels. These choices determine at most one rectangle and hence at most one remaining label. The weights on the adjacent labels sum to one over all choices. The proof for the other quantity uses $H'$. Also $W(p)\le\sqrt{Q_i(p)Q_j(p)}$, since $R'(p)\le\min(d'_i,d'_j)$. In particular the left side in (5) never exceeds $B^2$, even without any diffuseness or rainbow assumption. For unnormalised weights of total mass $a$ the corresponding elementary bound is $a^2 B^2$.

When both sets of degrees are comparable within their own respective scales, the left side of (5) is at most $\sqrt{O_\lambda(H)O_\lambda(H')}$ by Cauchy–Schwarz. The preceding paragraph bounds $O_\lambda(H')$ by $\sum_x\lambda_x^2(d'_x)^2$. The comparable-degree case already proved for $H$ now gives (5) in this special case.

Take $0<\tau<1$. Discard patterns with $W=0$ and those with $W<\tau Q_i$ or $W<\tau Q'_i$ at any corner. This costs at most $8\tau B^2$. For any remaining pattern we have
$$
           R'\lambda_j\ge\tau d'_i\lambda_i,\qquad
           R\lambda_j\ge\tau d_i\lambda_i .
$$
Thus $\tau\le\lambda_i/\lambda_j\le\tau^{-1}$ by testing the opposite corner as well. In particular
$$
       R\le d_i\le \tau^{-2}R,\qquad R'\le d'_i\le \tau^{-2}R'
$$
at all four corners.

Group labels of nonzero degrees on both sides by the pair of integers $(\lfloor\log_2 d_x\rfloor,\lfloor\log_2 d'_x\rfloor)$. For every pair of integers take the union $I$ of the groups within distance $1+\lceil 2\log_2(1/\tau)\rceil$ in maximum norm. Every surviving pattern lies in at least one such $I^4$, and each label lies in at most $C_\tau$ such sets. Within each set both degrees are comparable, with constants depending on $\tau$ only.

Write $a_I=\sum_{x\in I}\lambda_x$ and $B_I^2=\sum_{x\in I}\lambda_x^2 d_x d'_x$. For $a_I<\sigma$ use the elementary bound $\sigma^2 B_I^2$. For $a_I\ge\sigma$ normalise the weights in $I$ to total mass one. The maximum new weight is at most $\max_x\lambda_x/\sigma$, so for fixed $\sigma,\tau>0$ the comparable-degree case bounds the contribution uniformly by $o(1)a_I^2 B_I^2$. Summing gives
$$
       \sum_p W(p)\le (8\tau+C_\tau(\sigma^2+o(1)))B^2.
$$
First take the limit in the weights, then let $\sigma$ and finally $\tau$ go to zero.

### Operator formulation

Let $N_x$ be the matching matrices of $H'$. The mixed estimate (5) says
$$
  \left\|\sum_x\lambda_x M_x\otimes N_x\right\|_{S_4}^4
        = o\left(\left\|\sum_x\lambda_x M_x\otimes N_x\right\|_{S_2}^2\right).
$$
The second power of the Hilbert–Schmidt norm equals $B^2$ by disjointness. The same estimate holds for the operator $W\mapsto\sum_x\lambda_x M_x W^\top M_x$ on real matrices by the transposed version of (5). In particular only $o(B^2)$ singular values can exceed a fixed positive threshold. This concerns a sum over a diffuse label distribution. It does not bound the top singular value by a vanishing quantity.
