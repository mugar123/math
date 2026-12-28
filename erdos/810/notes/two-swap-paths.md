# Arbitrary selections when two simultaneous swaps spread out

28 December 2026. A restricted result for ordinary rainbow rectangle selections. It no longer requires that the rows on their original domains obey the disjointness test after an arbitrary deletion. We assume joint definability of the original partial Latin square and a condition on its walks, both absent from Erdős 810.

## The walk condition

Take a uniformly definable partial Latin square over $\mathbb F_q$. Its rows, columns and symbols are in the field. Thus one fixed ring formula, with a fixed number of parameters allowed to depend on $q$, gives its triples $(x,y,z)$, and each two of the coordinates determine the third whenever it exists. Write $p_z$ for the partial injection from row to column for symbol $z$. On the whole board $V=\mathbb F_q^2$ put
$$
                        R_z(x,y)=(p_z^{-1}y,p_z x)
$$
when defined. The map is a partial involution. Interchange two cells at once by applying $R_z$ to both, with the same $z$. Call this partial involution of $V^2$ the simultaneous swap $S_z$.

Suppose that for some fixed positive integer $l$ and $C>0$ the following holds as $q\to\infty$.

* Count all paths of length $l$ using the $S_z$. A path specifies the starting ordered pair of cells and $l$ symbols in order, and must be defined throughout. Except for $o(q^{4+l})$ paths, the number of paths with the same starting and ending pairs as the given path is at most $Cq^{l-4}$.

In particular for $l=4$ it suffices that outside a bounded number of bounded-degree proper hypersurfaces in the eight inputs, the map to starting and ending pairs has fibres of uniformly bounded size on the remaining valid paths. Indeed the exceptional inputs account for $O(q^7)$ paths, and the endpoints they reach account for at most $O(q^7)$ further paths by the uniform bound. Generic finiteness alone with degrees allowed to grow would not give this condition. In the general condition the exceptions are measured among the paths on the ambient scale. An estimate just for most independently chosen endpoints is insufficient.

**Theorem.** Under this condition every selection $A$ of the defined cells of density at least a fixed $\delta>0$ has at least $c q^3$ ordered pairs of distinct selected cells of equal symbol with both opposite corners selected, for some $c>0$ and all sufficiently large $q$. In particular ordinary rainbow rectangle selections have density $o(1)$. The selection is allowed to be completely arbitrary.

## Approximation of test functions

Use uniform measure on each ambient power of the field. Let $L$ be the average over the $R_z$ acting on functions, with zero used where undefined. Define $T$ similarly for $S_z$. Both operators are self-adjoint contractions on $L^2$ and contractions on bounded functions. Work along a nonprincipal ultrafilter on a hypothetical violating sequence with the indicated density and $o(q^3)$ pairs. The results used below hold on this ultrafilter, which will suffice to get a contradiction.

We first record that $T^{2l}$ has kernel, relative to uniform probability on $V^2$, at distance $o(1)$ in normalized $L^1$ from a bounded linear combination of a bounded number of uniformly definable indicators. Indeed the kernel of $T^l$ at a pair of endpoints is $q^{4-l}$ times the count of words joining them. By the [counting theorem](field-partitions.md) the leading power in each count and its positive coefficient are chosen from a fixed finite list on definable cases. Discard the cases of dimension greater than $l-4$. Their $L^1$ contribution is $o(1)$ by the path assumption. This covers $l<4$ as well, in which case every nonempty fibre is discarded. The remainder is uniformly bounded and its entries have a finite-valued definable approximation with uniform error $o(1)$. We can use a symmetric approximation by averaging with the transpose.

The square of this approximating operator has kernel of the same kind up to a uniform $o(1)$, by the counting theorem on the intermediate vertex. Squaring preserves the $L^1$ error up to a bounded factor. To check this expand the difference of the two squares with one error factor in each term, using the bounded row and column sums of the two absolute kernels in probability normalization. This proves the assertion about $T^{2l}$.

We need two consequences.

**First consequence.** For any subsets $U,W$ of $V$, writing $d$ for ambient density, we have
$$
                   \langle 1_U,L1_W\rangle
                       \le C_0 d(U)d(W)+o(1)                     \tag{1}
$$
uniformly. Indeed the algebraic regularity lemma in [Pillay and Starchenko, Corollary 1.3](https://arxiv.org/abs/1310.7538) applied to each indicator for $T^{2l}$ gives a partition of $V^2$ into a bounded number of parts such that its kernel is within $o(1)$ in cut norm of a step kernel on those parts. Use a common refinement on both sides. The conclusion follows directly from the discrepancy estimate on the finitely many pairs of cells, since the finite-valued kernel is bounded. Ignore empty parts and merge parts of density tending to zero into a part of density bounded below. This changes the bounded step kernel by $o(1)$ in $L^1$ and all remaining parts now have densities bounded below on the ultrafilter.

Write $\Pi$ for the averaging projection on the parts. For $|f|\le1$ put $h=(1-\Pi)f$. We have $\langle h,T^{2l} h\rangle=o(1)$ uniformly, since the step kernel gives zero and $|h|\le2$. Thus $\|Th\|_2=o(1)$ by the spectral theorem and Hölder's inequality. For two bounded functions we can therefore replace both by their projections in the pairing for $T$ with an $o(1)$ error. In particular
$$
 \langle 1_U,L1_W\rangle^2
       \le \mathbb E_z \langle 1_U,R_z1_W\rangle^2
       = \langle 1_{U^2},T1_{W^2}\rangle
       \le O(1)d(U)^2d(W)^2+o(1).
$$
Here $R_z$ also denotes the corresponding operator. The last inequality uses the positive lower bound on the part densities to bound the suprema of the two projected indicators. This gives (1).

**Second consequence.** For real functions of absolute value at most one define
$$
 \Lambda(B,C;D,E)=\mathbb E_{x,u,z}
             B(x,p_z u)C(u,p_z x)D(x,z) E(u,z)
$$
using zero whenever either image is undefined. For some finite covers of the rows and columns as in the [pair test lemma](field-triangles.md) and a bounded partition of the lifted pairs by uniformly definable predicates $J_i$, we have
$$
 |\Lambda(B,C;D,E)|^{8l}
         \le C_1\max_i\|B(x,y)J_i(a(x),b(y))\|_{\square}+o(1).      \tag{2}
$$
This holds uniformly over the functions and over the sections $a,b$ of the covers. The same holds with $C$ in place of $B$ by interchanging $x,u$.

To prove this put
$$
 F_B((x,y),(x',y'))=B(x,y)B(x,y')B(x',y)B(x',y')
$$
and similarly for $C$. Apply Jensen over $z$ and the box inequality in $x,u$ for each fixed $z$ to obtain
$$
 |\Lambda(B,C;D,E)|^4\le \langle F_B,T F_C\rangle
                \le \|T F_B\|_2
                \le \langle F_B,T^{2l}F_B\rangle^{1/(2l)} .
$$
For the first inequality, two applications of Cauchy–Schwarz remove $D$ and $E$. The remaining product over the four combinations of $x,x'$ and $u,u'$ has factors $B(x,p_z u)C(u,p_z x)$ and their copies, with the domain indicators retained. Change variables to $y=p_z u,y'=p_z u'$. This gives the stated pairing since $p_z$ is injective. The last inequality follows by Hölder in the spectral measure, whose total mass is at most one.

Replace the kernel of $T^{2l}$ by the bounded linear combination of definable indicators already obtained, at cost $o(1)$. For each term, apply the [pair test lemma](field-triangles.md) with variables $x,y$ and the tuple $(x',y',v)$, where $v$ is the second point of $V^2$ in the kernel. Apart from $B(x,y)$, the product $F_B((x,y),(x',y'))F_B(v)$ has factors on $x$ and the tuple, on $y$ and the tuple, and on the tuple alone. These are precisely the allowed weights. Taking products of the covers and refining the bounded lists of predicates into one partition gives (2).

## Finding a rectangle on which to count

Fix any sections. Suppress them in the notation for $J_i$, and let $m$ be the number of predicates. Write $A$ also for the indicator of the selection. Put
$$
 D(x,z)=1_{\{p_z x\text{ defined}\}} A(x,p_z x)
$$
with the same convention for undefined arguments. Our assumption says $\Lambda(A,A;D,D)=o(1)$, since repetitions have weight at most $1/q$.

For partitions $\mathcal P$ of the rows and the columns let $A_{\mathcal P}$ be the average of $A$ on each rectangle of the partition intersected with each $J_i$. For any fixed $\eta>0$ and positive function $\tau$ on the positive integers we can find $\mathcal P$ and a refinement $\mathcal Q$ with at most a bounded number of parts on each side such that
$$
 \|A_{\mathcal Q}-A_{\mathcal P}\|_2\le\eta,\qquad
 \max_i\|(A-A_{\mathcal Q})J_i\|_\square\le\tau(k),              \tag{3}
$$
where $k$ is the larger of the two part counts of $\mathcal P$.

Indeed start with the trivial row and column partitions. For fixed $\mathcal P$ start $\mathcal Q$ at $\mathcal P$ and refine to attain the second inequality. At each failure the cut test gives a rectangle whose indicator has correlation greater than $\tau(k)/4$ in absolute value against the indicated residual restricted to $J_i$. This follows by writing each signed multiplier as a difference of two integrals of indicators. Split the rows and columns by the sets defining the rectangle. Since $J_i$ is already recorded, orthogonal projection gains at least $\tau(k)^2/16$ in squared norm. There are at most $16/\tau(k)^2$ such steps and each at most doubles each part count. If the first inequality fails, use the new $\mathcal Q$ as the next $\mathcal P$. This gains more than $\eta^2$ in the squared norm of the coarse projection. All squared norms are at most one, giving the required bound independent of $q$.

Put $\lambda=\delta/4$ and $\kappa=\delta/(4m)$. Discard the rectangles of $\mathcal P$ of density less than $\lambda/k^2$, which have total density at most $\lambda$. Also discard rectangles on which the average of $(A_{\mathcal Q}-A_{\mathcal P})^2$ exceeds $\eta^2/\lambda$. By (3) they too have total density at most $\lambda$. There is a remaining rectangle $R$ of density $r\ge\lambda/k^2$ on which the average of $A$ is at least $\delta/2$. Choose $i$ so that
$$
                     |A\cap R\cap J_i|\ge \kappa r q^2 .
$$
Then $A_{\mathcal P}\ge\kappa$ throughout $R\cap J_i$.

Apply the [lifted mask lemma (2)](lifted-masks.md) to the selected cells in this intersection with their fixed lifts. At least $c_* \kappa^2 r^2 q^3$ ordered pairs of them have the same symbol and both crossed cells in $J_i$. The constant $c_*>0$ can be taken uniformly over the fixed list of predicates, independently of the partitions. Indeed $r$ is bounded below for fixed choices in (3), so the lower order term in the lemma is eventually at most half the size of the set. Both crossed cells also lie in $R$.

Let $U$ consist of the cells in $R\cap J_i$ where $A_{\mathcal Q}<\kappa/2$. We have
$$
           d(U)\le 4\eta^2 r/(\lambda\kappa^2).
$$
The normalized count of the above pairs with at least one crossed cell in $U$ is at most
$$
        2\langle 1_U,L1_R\rangle
               \le 8 C_0 \eta^2 r^2/(\lambda\kappa^2)+o(1).
$$
Indeed the crossed cells are interchanged by $R_z$ for the common symbol $z$, and the first crossed cell and the symbol determine the ordered pair. This is the use of (1). Choose $\eta$ so small that the coefficient of $r^2$ is at most $c_*\kappa^2/2$. Counting the remaining pairs with weight at least $\kappa^2/4$ gives
$$
               \Lambda(A_{\mathcal Q},A_{\mathcal Q};D,D)
                      \ge b_* r^2-o(1),\qquad b_*=c_*\kappa^4/8 .
$$

Finally (2) and (3) bound the cost of replacing the two crossed weights back by $A$, one at a time, by $2(C_1\tau(k)+o(1))^{1/(8l)}$. Choose $C_1\ge1$ and
$$
                C_1\tau(k)=\big(b_*(\lambda/k^2)^2/5\big)^{8l}.
$$
All constants in this definition and the choice of $\eta$ precede the choice of partitions. Since $k$ is bounded on the sequence, we get a positive lower bound for $\Lambda(A,A;D,D)$ along the ultrafilter. This is the desired contradiction.
