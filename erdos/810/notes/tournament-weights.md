# Unequal atom weights and an exceptional set of vertices

27 December 2026. Working extension of [the spectral argument](tournament-spectrum.md).

In a random tournament with loops allowed, suppose all out-neighbour sets have exactly the same law $\mu$. If there are $r$ vertices, there have to be at least $(1-o(1))r$ atoms, irrespective of their weights. More generally, if $S_r$ is any list of atoms of total probability $1-o(1)$, then
$$
                         |S_r|\ge(1-o(1))r .                \tag{1}
$$
This does not require the joint law to be uniform. There is also no bound on its support.

Use the notation of the earlier argument. Index the distinct atoms by $y$, let $H_{iy}$ be $+1$ for membership and $-1$ otherwise, and let $Y_i$ be the atom chosen by vertex $i$. Thus $H_{i,Y_j}=-H_{j,Y_i}$ whenever $i\ne j$. Each atom has mass $\mu_y\le 2/r$ because at most two vertices can choose it in a realisation.

## 1. Removing negligible weights

Suppose for a contradiction that lists of $N\le (1-\epsilon)r$ atoms of mass $1-o(1)$ exist, for a fixed $\epsilon>0$. Put $\lambda_y=r\mu_y$. Passing to a subsequence and discarding additional atoms of total probability $o(1)$, we may suppose
$$
       \lim_{\delta\downarrow0}\limsup_{r\to\infty}
            \frac{1}{r}\#\{y\text{ retained}:\lambda_y<\delta\}=0 .       \tag{2}
$$
To justify the selection, pass to a subsequence so that the fraction with denominator $r$ of original list elements of weight $\lambda_y<1/k$ has a limit $a_k$ for each integer $k\ge1$. The limits decrease to some $a\ge0$. Take $k=k_r\to\infty$ sufficiently slowly that the corresponding fraction differs from $a_{k_r}$ by $o(1)$. Discard these elements. This costs at most $1/k_r$ in probability. For any fixed $k$ the remaining fraction below $1/k$ tends to $a_k-a$, proving (2).

Below, $N$ denotes the number retained. We still have $N\le (1-\epsilon)r$. Let $B$ be the random set of vertices whose choices were discarded. Then $\mathbb E |B|=o(r)$. Define matrices with the retained columns and rows respectively by
$$
             X_{iy}=\sqrt{\lambda_y}\,H_{iy},\qquad
             W_{yi}=\frac{1_{Y_i=y}}{\sqrt{\lambda_y}}.
$$
Write $G=[r]\setminus B$. On the principal submatrix on $G$, $XW$ has symmetric part $D$, the diagonal of sampled signs. Off $G$, the error is supported on rows and columns indexed by $B$, hence has rank at most $2|B|$ after extending the diagonal by zero. No bound on its operator norm is asserted.

## 2. Two moments and a truncation

The identities needed below, uniformly in deterministic orthogonal projections $P$ of order $r$, are
$$
    \mathbb E WW^\top=I_N,\qquad
    \mathbb E\|WP\|_F^2\le (N/r)\operatorname{rank}P+o(r).
                                                            \tag{3}
$$
The first identity is immediate. The diagonal of $\mathbb E W^\top W$ is $N/r$. For the other entries, first observe that $\sum_{i\ne j}p_{ij}^2=o(r)$ for $p_{ij}=\Pr(Y_i=Y_j\text{ retained})$. Repeat the induced matching proof in the [preceding note](tournament-spectrum.md), drawing $r$ independent samples. Each probability $u_y$ in that proof is now at most $2/r$, so $1-(1-u_y)^r\ge (1-e^{-2})r u_y/2$. Only the retained states need be used as vertices. This proves the claimed bound.

For fixed $\delta>0$ the off-diagonal entries contributed by positions with $\lambda_y\ge\delta$ are bounded by $p_{ij}/\delta$. Their Frobenius norm is $o_\delta(\sqrt r)$, giving a trace contribution $o_\delta(r)$ against any $P$. The whole positive matrix contributed by $\lambda_y<\delta$ has trace equal to the number of such retained positions by the first moment. This proves (3) by (2). In particular $\mathbb E\|W\|_F^2=N$.

We also need that removing a random $o(r)$-dimensional subspace in mean costs $o(r)$ in mean squared norm, even when it depends on $W$. More precisely, for any random orthogonal projection $Q$ of order $r$ with $\mathbb E\operatorname{rank}Q=o(r)$ we have
$$
                         \mathbb E\|WQ\|_F^2=o(r).               \tag{4}
$$
The rows with $\lambda_y\ge\delta$ form a matrix of operator norm at most $\sqrt{2/\delta}$, since each $y$ is chosen at most twice. The other rows contribute at most their full expected squared norm. Take $r\to\infty$ and then $\delta\downarrow0$ as above.

## 3. Comparing singular subspaces

Take the singular value decomposition $X=U\Sigma V^\top$, splitting before and after the $\ell$ singular values greater than a fixed $M>0$. Put $Z=V^\top WU$. By the symmetric-part identity, the block equation is
$$
     \Sigma_1 Z_{12} + Z_{21}^\top\Sigma_2^\top
                           = 2(U^\top DU)_{12}+R,
                 \qquad \operatorname{rank}R\le 2|B|.
$$
Multiply on the right by the projection onto $\ker R$. The resulting Frobenius estimate is the same as in the uniform case. The part of $Z_{12}$ removed by that projection has mean squared norm $o(r)$ by (4), after using the trailing columns of $U$ to embed the discarded subspace in the original coordinates. Consequently
$$
    \mathbb E\|Z_{12}\|_F^2
       \le \mathbb E\|Z_{21}\|_F^2
            +(4/M+4/M^2)\ell+o(r).                         \tag{5}
$$
Here we used Cauchy–Schwarz and $\mathbb E\|Z_{21}\|_F^2\le (N/r)\ell+o(r)\le\ell+o(r)$ from (3). The left side minus the first term on the right is at least $(1-N/r)\ell-o(r)$ by the two identities in (3). Choosing $M$ so that $4/M+4/M^2<\epsilon/2$ proves $\ell=o(r)$.

## 4. The diagonal on retained vertices

Write $X=L+T$ with $L$ the part above $M$. The symmetric part $F$ of $LW$ restricted to $G\times G$ has rank at most $2\ell$. Its expected square Frobenius norm is $O_M(r)$, since on that submatrix it is the difference of $D$ and the symmetric part of $TW$, with $\|T\|_{\rm op}\le M$ and $\mathbb E\|W\|_F^2=N$. Its expected absolute trace against the diagonal signs is $o(r)$ by Cauchy–Schwarz on the at most $2\ell$ nonzero singular values. On the other hand,
$$
  \mathbb E\operatorname{tr}(D_G F)
   = \sum_{i,y\text{ retained}}\mu_y H_{iy}\frac{L_{iy}}{\sqrt{\lambda_y}}
   = \frac{\langle X,L\rangle_F}{r}
   \ge (1-o(1))r-\frac{NM^2}{r}.
$$
Indeed $\|X\|_F^2=r^2\sum_{y\text{ retained}}\mu_y$. This contradicts the preceding estimate and proves (1).

A missing pair of opposite arrows in the underlying orientation produces off-diagonal error even on the retained vertices. The argument does not treat arbitrary densities.
