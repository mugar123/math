# A semidefinite bound for marked permutations

28 December 2026. Working note for Erdős 810. The conclusion concerns a relaxation of the problem.

## The graph

Let $q\ge 4$. Write $G_q$ for the graph whose vertices are $(\sigma,x)$ with $\sigma\in S_q$ and $x\in[q]$. Distinct $(\sigma,x),(\tau,y)$ are adjacent if
$$
                          \sigma y=\tau x.
$$
This equality also holds for a vertex paired with itself. We suppress loops in graph notation. Thus in a strong power, two distinct words are adjacent when the equality holds in every coordinate. With the notation of [the permutation reduction](commutators.md), for actions coordinate by coordinate, each $(P_i,x)$ with $x\in D_i$ is a vertex of the corresponding power and they form an independent set. Repeated permutations cause no difficulty since their domains have to be disjoint. The converse follows by grouping the marked points of each used permutation. This need not give a linear bound on the number of used permutations.

Each fibre
$$
                    F_{xz}=\{(\sigma,x):\sigma x=z\}
$$
is a clique of size $m=(q-1)!$. In the power $G_q^{\boxtimes k}$ there is a partition into $q^{2k}$ cliques, so the independence number is at most $q^{2k}$.

**Proposition.** The Lovász number of this power equals $q^{2k}$ even if we impose entrywise nonnegativity in its trace-one maximization. Thus this relaxation gives no loss in density, even without the row count constraint.

Here the program maximizes $\langle J,X\rangle$ over positive semidefinite matrices of trace one that vanish on edges. $J$ denotes the all-ones matrix of the appropriate size. For the upper bound, factor $X$ as a Gram matrix. In each clique the vectors are orthogonal. Cauchy applied to the sums in the cliques gives $\langle J,X\rangle\le q^{2k}$. For the reverse inequality it suffices to find a symmetric positive semidefinite matrix $M$ on the vertices of $G_q$ with unit diagonal, no negative entries, zeros on edges and row sums $q^2$. The tensor power divided by its trace is then feasible with the asserted objective.

## Two operators on an alphabet

Use real Euclidean spaces. Let $Q_z$ project onto the space $H_z$ of vectors vanishing at $z$ with coordinate sum zero. Thus, for $a\ne z$,
$$
            Q_z e_a=e_a-\frac{1}{q-1}\sum_{h\ne z}e_h.
$$
On $\mathcal H=\bigoplus_z H_z$ let $E$ be the Gram operator of the summation map into $\mathbb R^q$. Its $(z,w)$ block is $Q_z|_{H_w}$, with diagonal block the identity. Its eigenvalues belong to $\{0,L\}$ where $L=q(q-2)/(q-1)$. Indeed, the reverse product is $\sum_z Q_z$. It commutes with all permutations, kills constants and has trace $q(q-2)$.

Set $t=q^2-3q+1$ and define
$$
  a=\frac{q-1}{(q-2)^2},\qquad
  b=\frac{(q-1)^2}{(q-2)t},\qquad
  d=\frac{(q-1)(2q-3)}{(q-2)^2t}.
$$
Put
$$
                   C=a I+b(E-I),\qquad D=I+d(E-I).
$$
Then $D-C$ and $D+C$ are positive semidefinite. At eigenvalue $L$, $1+d(L-1)=a+b(L-1)>0$. At eigenvalue zero we have $0< b-a=(q-1)/((q-2)^2t)$ and $1-d\ge b-a$. The latter inequality reduces to $(q-2)^2t\ge 2(q-1)^2$, valid at $q=4$ and thereafter since $(q-2)/(q-1)$ and $t$ increase. We also have $0< d\le a$ since $t\ge 2q-3$.

## The matrix

Let $\mathcal K$ have an orthonormal basis indexed by ordered pairs $(x,u)$ with $x\ne u$. Let $T$ on $\mathcal K$ exchange the two indices. Therefore
$$
                         I\otimes D-T\otimes C\succeq 0.      \tag{1}
$$
Let $P$ project onto the functions constant on each $F_{xz}$. Define $S:\mathcal K\otimes\mathcal H\to\mathbb R^{V(G_q)}$ by specifying its rows
$$
       S_{(\sigma,x)}=
       \sqrt{\frac{q-2}{m}}\sum_{u\ne x} e_{(x,u)}
                       \otimes \iota_z Q_z e_{\sigma u},\qquad z=\sigma x,
$$
where $\iota_z$ is the inclusion of the $z$-summand. Then $PS=0$ and $SS^\top\preceq I-P$. To check this, average over the uniform element of $F_{xz}$. For a fixed $u\ne x$ the vector $Q_z e_{\sigma u}$ has mean zero and second moment $I_{H_z}/(q-1)$. The cross moment with the vector for a different position is $-I_{H_z}/((q-1)(q-2))$ since the vectors sum to zero. Consequently $S^\top S$ on the $(x,z)$ block projects away the functions constant in $u$.

Take
$$
             M=I-P+J/m+S\big[I\otimes(D-I)-T\otimes C\big]S^\top.
$$
By (1) it is a sum of the three positive semidefinite matrices $I-P-SS^\top$, $J/m$, and $S[I\otimes D-T\otimes C]S^\top$. Each row sums to $q^2$. Check the entries for $(\sigma,x),(\tau,y)$, writing $z=\sigma x,w=\tau y$.

* On a single fibre the matrix is the identity since $D-I$ vanishes on each diagonal block and $T$ changes the first index.
* If $x\ne y$, put $h=\sigma y\ne z$ and $\ell=\tau x\ne w$. The entry multiplied by $m$ is
  $$
           1-(q-2)c\langle Q_z e_h,Q_w e_\ell\rangle,\qquad
                 c=\begin{cases}a&z=w,\\ b&z\ne w.\end{cases}
  $$
  When $z=w$ the inner product is at most $(q-2)/(q-1)$, attained at $h=\ell$. When $z\ne w$ the inner product is
  $$
       1_{h=\ell}-\frac{1_{h\ne w}+1_{\ell\ne z}}{q-1}
                           +\frac{q-2}{(q-1)^2}.
  $$
  Its maximum is $t/(q-1)^2$, attained at $h=\ell$. The entry is therefore nonnegative and vanishes on every such edge.
* When $x=y$ and $z\ne w$, let $j$ count the agreements of the two permutations off $x$. Summing the last inner product over those positions gives $j-(q-2)/(q-1)$. The entry multiplied by $m$ is
  $$
                      1+(q-2)d\big(j-(q-2)/(q-1)\big)\ge 0,
  $$
  by $d\le a$. Such pairs are never adjacent.

This proves the proposition. The [exact check](../experiments/marked_theta.py) tests the coefficients and the vertex entries. The equality for all $q$ comes from the proof, independently of any numerical optimization.

## Scope

This differs from the [two-row program](../team/810/obstruccion/delsarte.md), where vertices are partial bijections of given domain size. The marked permutation graph permits the number of domains to vary. It has a tensor product formulation even for unrestricted choices of the sets $D_i$. Its semidefinite value leaves open whether the Shannon capacity is strictly below $q^2$, and whether positive density remains possible under the required bound on the number of rows. The [flag calculation](tensor-rank.md) rules out that latter possibility for $q\le 5$.

