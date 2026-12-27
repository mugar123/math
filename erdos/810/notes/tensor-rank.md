# A rank test for permutations acting coordinate by coordinate

27 December 2026. Working note for the full question. Use the intermediate form of [the permutation reduction](commutators.md). There are sets $D_i\subseteq\Omega$ and permutations $P_i$ of a common $N$-point space such that
$$
                  P_i D_j\cap P_j D_i=\varnothing\quad(i\ne j).
                  \tag{1}
$$
This formulation includes the choice $D_i=P_i S$. The condition applies to the whole sets $D_i,D_j$. Filling out the unused part of each permutation arbitrarily in a properly coloured table need not give (1).

## The test

Write $U_i$ for the matrix $e_y\mapsto e_{P_i y}$ over any field. Form the block matrix
$$
                  K_{ij}=U_j^{-1} U_i,\qquad 1\le i,j\le r.
$$
It is important which index is on the left. The entry $((i,y),(j,z))$ equals one precisely when $P_j y=P_i z$. The principal submatrix on the indices $(i,y)$ with $y\in D_i$ is the identity by (1). Thus
$$
                      \sum_{i=1}^r |D_i|\le \operatorname{rank}K.
                      \tag{2}
$$
This is the elementary rank bound for independent sets, often called the Haemers bound. All ranks are ordinary matrix ranks.

Suppose the matrices $U_i$ preserve a common direct sum decomposition into subspaces of dimensions $a_s$. A summand of dimension $a$ contributes rank at most $\min(ra,a^3)$ to $K$. Indeed, if $V_i$ denotes the restriction of $U_i$, an entry of that contribution is
$$
   (V_j^{-1}V_i)_{x y}
          =\sum_{t=1}^a (V_j^{-1})_{x t}(V_i)_{t y}.
$$
Fixing $x,y,t$ gives a rank-one term, supported on row indices whose second component is $x$ and column indices whose second component is $y$. This proves the bound. In particular a family with $\sum_i|D_i|\ge d rN$ requires a positive fraction of the dimension to lie in summands of dimension at least $\sqrt{dr/2}$.

## Repeated small alphabets

**Proposition.** Fix $q\in\{2,3,4,5\}$, let $\Omega=[q]^k$ and $N=q^k$. For each $i$ suppose
$$
      P_i(y_1,\ldots,y_k)
      =(\sigma_{i,1} y_1,\ldots,\sigma_{i,k} y_k)
$$
with arbitrary permutations of the alphabet. If $r\ge c N$ for a fixed $c>0$ and (1) holds, then
$$
                         \frac{1}{rN}\sum_i |D_i|\longrightarrow 0
                         \qquad(k\to\infty).
$$
No regularity of the sets $D_i$ or independence of the permutations is required.

For $q=2$ the permutations commute. Apply $(P_iP_j)^{-1}$ to (1). The sets $P_i^{-1}D_i$ are disjoint, which proves this case.

For $3\le q\le5$ work in a field of prime characteristic dividing $q$. On the space of functions on the alphabet there is a flag
$$
  0\subset \langle\mathbf 1\rangle
   \subset \{v:\textstyle\sum_j v_j=0\}\subseteq \mathbb F^q.
$$
The second inclusion uses the characteristic. Choose a basis respecting the flag and give its three successive pieces the labels $0,1,2$ and dimensions $1,q-2,1$. In this basis every permutation and its inverse are block upper triangular.

Use the corresponding tensor basis. For a grade $a\in\{0,1,2\}^k$ put $m(a)=|\{\ell:a_\ell=1\}|$, $w(a)=\sum_\ell a_\ell$ and $d_a=(q-2)^{m(a)}$. The associated subspace has dimension $d_a$. A block from $a$ to $b$ in any of our matrices is zero unless $b\le a$ coordinatewise. We change basis on every copy of the state space in $K$, after applying (2) in the original basis.

Call a grade typical when both
$$
        |w(a)-k|\le k^{2/3},\qquad
        |m(a)-(q-2)k/q|\le k^{2/3}.
$$
The atypical grades have total dimension $o(N)$. With probabilities $d_a/N$ the letters are independent with probabilities $1/q,(q-2)/q,1/q$. Both displayed statistics have the indicated means and variance at most $k$, so Chebyshev suffices. Deleting all atypical block rows and columns costs at most $o(rN)$ in rank.

For typical $b\le a$, the contribution from source grade $a$ to target grade $b$ factors through intermediate grades $b\le u\le a$. Expanding matrix entries just as above gives the rank bound
$$
                 \sum_{b\le u\le a} d_b d_u d_a.
$$
The order of the indices in the factors causes no change to the count of rank-one terms. The grades $b,u$ can differ from $a$ in at most $2k^{2/3}$ positions, because $w(a)-w(b)\le2k^{2/3}$. Thus for fixed $a$ the number of possibilities for the pair $b,u$ is $\exp(o(k))$, by choosing these positions and at most nine possibilities in each. We also have $m(b),m(u)\le(q-2)k/q+3k^{2/3}$.

Summing the rank bounds and using $\sum_a d_a=N$ gives
$$
 \operatorname{rank}K
 \le o(rN)+N \exp(o(k)) (q-2)^{2(q-2)k/q}.
$$
For each of $q=3,4,5$ we have $(q-2)^{2(q-2)}<q^q$. Since $r\ge c q^k$, this proves the proposition by (2).

The calculation allows a fixed alphabet of size five even though the correspondence between rows and tuples of local permutations may encode arbitrary information. At $q=6$ the last numerical inequality is reversed. More importantly, unrestricted permutations need not preserve any coordinate split. No reduction of the general assertion to this case has been established.
