# A spectral bound for a common law of tournaments

27 December 2026. Working argument. This note concerns the half-density case of [the orientation formulation](orientations.md) of Erdős 810. A choice of the same state by more than one vertex is allowed.

Let $H$ be an $r$ by $N$ matrix of signs and let $Y_1,\ldots,Y_r$ be random variables with values in $[N]$. Assume they are individually uniform and that
$$
          H_{i,Y_j}=-H_{j,Y_i} \qquad (i\ne j) .                \tag{1}
$$
There is no independence hypothesis and no bound on the number of possible joint outcomes. In the formulation by subsets one puts $H_{i,y}=2\,1_{i\in S_y}-1$. At mean outdegree $r/2$ and $r\ge3$, (1) follows from the absence of opposite arcs, as in [the finite bound](tournament.md).

**Claim.** Along every sequence with $N\to\infty$ one has
$$
                        r\le (1+o(1))N .
$$
The argument has two steps. The first uses induced matchings to control repeated choices. The second uses the symmetric part of a sampled matrix to compare the rank above each singular value threshold on the two sides.

## 1. Repeated choices

In a realisation, at most two vertices choose the same $y$, since their signs at $y$ must be opposite in pairs. In particular $r\le 2N$. If $Y_i=Y_j=y$, write
$$
                 D_{ij}=\{z:H_{i,z}\ne H_{j,z}\}.
$$
Then $y\in D_{ij}$ and $Y_k\notin D_{ij}$ for $k\notin\{i,j\}$ by (1).

Put $p_{ij}=\Pr(Y_i=Y_j)$ for $i\ne j$. We claim that, if $N\le r\le 2N$ and $N\to\infty$,
$$
                  \sum_{i\ne j}p_{ij}^2=o(r).               \tag{2}
$$
For each $i$, $\sum_{j\ne i}p_{ij}\le 1$. For any fixed $\eta>0$, there are at most $r/(2\eta)$ unordered pairs with $p_{ij}\ge\eta$. Draw $N$ independent realisations indexed by $t$. For each of these pairs, join $t$ to its common choice $y$ when it exists and give the edge the label $\{i,j\}$. No edge can have two labels. Keep just the first occurrence of each $y$ for a given label. Each label is then an induced matching. Indeed if it occurs at $t$ with choice $y$, the only possible neighbour of $t$ in $D_{ij}$ is $y$. All choices of this label lie in $D_{ij}$.

A bipartite graph on $N+N$ vertices that is a union of $O_\eta(N)$ induced matchings has $o_\eta(N^2)$ edges by the Ruzsa–Szemerédi theorem. To see the application of triangle removal, take the labels as the third vertex set and add the two incidences of each edge to its label. Each triangle is a listed one by inducedness, and these triangles are edge-disjoint. There are at most $N^2$ of them, so triangle removal gives the assertion.

If $u_y=\Pr(Y_i=Y_j=y)$ then $u_y\le 1/N$, and the expected number kept for the pair is
$$
    \sum_y\bigl(1-(1-u_y)^N\bigr)
                  \ge (1-e^{-1})N \sum_y u_y=(1-e^{-1})N p_{ij}.
$$
Consequently the sum of the $p_{ij}$ over the heavy pairs is $o_\eta(N)$. This proves (2) when $r$ and $N$ are comparable, by bounding the other squares by $\eta p_{ij}$ and then taking $\eta$ to zero. If $N/r$ is unbounded, the argument as written need not give (2). In the rest of the proof we use (2) only with $N\le r\le 2N$.

## 2. A threshold inequality

For a single outcome let $W$ be the $N$ by $r$ matrix with columns $e_{Y_i}$. Its operator norm is at most $\sqrt{2}$. The assumptions and (2) give
$$
 HW + W^\top H^\top=2D,\qquad
 \mathbb E WW^\top=(r/N)I_N,\qquad
 \mathbb E W^\top W=I_r+E,\qquad
 \|E\|_F=o(\sqrt r),                                        \tag{3}
$$
where $D$ is the random diagonal matrix with entries $H_{i,Y_i}$, and $E_{ij}=p_{ij}$ off the diagonal with zero diagonal.

Suppose $r\ge (1+\epsilon)N$ along a sequence, for a fixed $\epsilon>0$. Choose a constant threshold $M>0$ large enough that
$$
                     4\sqrt{2}/M+4/M^2<\epsilon/2.
$$
Write a real singular value decomposition $H=U\Sigma V^\top$ and place all $\ell$ singular values greater than $M$ first. In these bases put $B=V^\top WU$. Use subscript $1$ for the leading $\ell$ coordinates on each side and $2$ for the rest. The two trailing dimensions may differ. The upper right block of the first identity in (3) is
$$
         \Sigma_1 B_{12}+ B_{21}^\top\Sigma_2^\top
                                 =2(U^\top DU)_{12}.
$$
The first singular block is square and has least singular value greater than $M$. The second has norm at most $M$, and the indicated block of $U^\top DU$ has Frobenius norm at most $\sqrt{\ell}$. It follows that
$$
  \|B_{12}\|_F\le \|B_{21}\|_F+2\sqrt\ell/M,\qquad
  \|B_{12}\|_F^2-\|B_{21}\|_F^2
                 \le (4\sqrt{2}/M+4/M^2)\ell.               \tag{4}
$$
We used $\|B_{21}\|_F\le\sqrt{2\ell}$. Adding and cancelling the square norm of the leading block $B_{11}$, the expected difference on the left of (4) is the expected squared norm of the leading rows minus that of the leading columns. By (3) it equals
$$
       (r/N-1)\ell-\operatorname{tr}(U_1^\top E U_1)
                            \ \ge\ \epsilon\ell-o(\sqrt{r\ell}),
$$
where $U_1$ consists of the first $\ell$ columns of $U$. Comparison gives $\ell=o(r)$.

## 3. Sampling the diagonal

Write $H=L+R$, retaining just those $\ell$ singular values in $L$, so $\|R\|_{\rm op}\le M$. Set
$$
          F=\tfrac12(LW+W^\top L^\top).
$$
It has rank at most $2\ell$ and norm at most $1+\sqrt2 M$, because $F=D-(RW+W^\top R^\top)/2$. Therefore $|\operatorname{tr}(DF)|\le 2\ell(1+\sqrt2 M)=o(r)$. But by the uniformity of each $Y_i$,
$$
 \mathbb E\operatorname{tr}(DF)
 =\mathbb E\sum_i H_{i,Y_i} L_{i,Y_i}
 =\frac{\langle H,L\rangle_F}{N}
 =\frac{\|L\|_F^2}{N}
 \ge r-M^2.
$$
The final inequality uses $\|H\|_F^2=rN$ and $\|R\|_F^2\le NM^2$. This contradiction proves the claim.

## Scope

The [six-vertex example](../outputs/tournament6.json) rules out replacing the conclusion by $r\le N$ at every order. The proof uses the hypothesis of exact signs in (1). When neither arrow is present, the symmetric part of $HW$ has a nonzero off-diagonal entry. A positive proportion of those entries can make the Frobenius error in (4) much larger than $\sqrt\ell$. Also, the claim would allow $N=2r$ even at the half-density endpoint. The original problem allows an arbitrary positive density and a bounded ratio in either direction.

## Finite checks

Run `python3 -B experiments/tournament_spectrum.py` from the project root (NumPy). The [checks](../experiments/tournament_spectrum.py) use restrictions of four rounds on six vertices, and an independent tournament on three vertices with one common fair loop bit. They check the induced matching property and moment identities in integer arithmetic. The numerical tests at seven thresholds require residuals below $10^{-9}$, allow $10^{-10}$ in the two norm inequalities and use $10^{-8}$ as the numerical rank tolerance. The [output](../outputs/tournament-spectrum.txt) is only a check of these finite calculations.
