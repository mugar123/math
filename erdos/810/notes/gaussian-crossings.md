# Positive density of crossings under decay in the number of coordinates

28 December 2026. A partial result on Erdős 810. The alphabet size is fixed but unrestricted. The setting is that of [permutations acting coordinate by coordinate](tensor-rank.md). No restriction on the dependence of a row's occupied positions on those coordinates will be made.

## Statement

Let $q\ge 2$ be fixed and $k\to\infty$. Give $\Omega=[q]^k$ the uniform measure. Take a finite probability space of indices $i$. For each index let $P_i$ act on $\Omega$ by a permutation of the alphabet in each coordinate, and take an arbitrary function $0\le f_i\le1$ on $\Omega$. The laws and functions may vary with $k$. With $i,j$ independent with the given law and $x$ uniform independently, put
$$
      h_i(x)=\mathbb E_j f_j(P_i^{-1}P_j x),\qquad
      \Lambda=\mathbb E_{i,x} f_i(x)h_i(x).                         \tag{1}
$$
More generally we allow a fixed finite set $B$ of types and, for $a,b\in B$, arbitrary alphabet permutations $R(a,b)$ with $R(a,a)=1$. Index $i$ has a word $\sigma_i\in B^k$. Replace $P_i^{-1}P_j$ throughout (1) by $R(\sigma_i,\sigma_j)$, acting coordinate by coordinate. No independence of the letters is assumed. The original form uses $B=S_q$ and $R(a,b)=a^{-1}b$. The theorem below holds in both forms.

In the original form with $f_i=1_{D_i}$, the parameter $\Lambda$ is $\mathbb E_{i,j}|P_jD_i\cap P_iD_j|/q^k$. In particular the [disjointness condition](commutators.md) forces $\Lambda$ to tend to zero if the largest index mass tends to zero.

For $S\subseteq [k]$, let $V_S$ be the tensor product of the mean-zero spaces in the coordinates of $S$ and the constant spaces elsewhere. Use $u_S$ for orthogonal projection onto $V_S$, and $u^{\le d}=\sum_{|S|\le d}u_S$. All $L^2$ norms are for probability measures.

**Theorem.** Suppose $\liminf\mathbb E f_i(x)>0$ and there are constants $C,c>0$ such that, for every integer $d\ge0$,
$$
          \limsup_{k\to\infty}\mathbb E_i
              \sum_{|S|>d}\|(h_i)_S\|_2^2\le C e^{-c d}.          \tag{2}
$$
Then $\liminf\Lambda>0$.

Only the neighbour averages must satisfy (2). In particular the assertion is uniform over all the $f_i$ if the operators in (1), restricted to $V_S$ in the second variable, have norms at most $C_1 e^{-c_1|S|}+o_k(1)$ uniformly in $S$. We give such families in [the sampling application](product-sampling.md).

The proof separates coordinates used heavily by the functions from those that each have little effect at every fixed degree. On the former we retain the actual permutations. On the latter a Gaussian replacement leads to a random analytic function on a circle. Its two values a quarter turn apart test the zero set of the original averages.

## 1. Coordinates that remain discrete

Work along a subsequence with $\Lambda\to0$, seeking a contradiction. Order the coordinates by decreasing
$$
         m_a=\mathbb E_j\sum_{S\ni a} 2^{-|S|}\|(f_j)_S\|_2^2 .
$$
Their sum is at most one. For each fixed $i$, projection commutes with the substitutions in (1). Jensen's inequality gives
$$
    \|(h_i)_S\|_2^2\le \mathbb E_j\|(f_j)_S\|_2^2,\qquad
    \sum_{S\ni a,\ |S|\le d}\|(h_i)_S\|_2^2 \le 2^d/a .            \tag{3}
$$
In particular this control holds for every $i$ with one ordering.

Let $\sigma=\sigma_i$ denote the word of types. Extend it by a fixed type and extend $x$ by further independent coordinates. Pass to a weak limit of the joint laws of
$$
                         (\sigma,x,f_i(x),h_i(x))
$$
on the compact product space. Denote the last two limiting variables by $F,Z$. The law of $(\sigma,x)$ is $\mu\times\nu$ where $\nu$ is uniform product measure. We have $FZ=0$ almost surely and $\mathbb E F>0$.

Write $g(\sigma,x)=\mathbb E[F\mid \sigma,x]$. For any fixed $\ell$, the conditional mean of $h_i(x)$ given $i$ and $x_{\le\ell}$ depends only on $(\sigma_{\le\ell},x_{\le\ell})$. Indeed one averages over $j$, using the first $\ell$ coordinates of $R(\sigma_i,\sigma_j)x$ as input to the conditional average of $f_j$ over the others. In the limit this becomes
$$
 H_\ell(\sigma,x)=\int g_\ell(\tau,R(\sigma,\tau)x)\,d\mu(\tau),
 \qquad
 g_\ell=\mathbb E[F\mid\sigma_{\le\ell},x_{\le\ell}].
$$
The actions in this display are coordinatewise. Convergence of the finite averages, jointly with the four variables above, follows from convergence of the finitely many prefix probabilities and first moments of $f_i$ on them. In fact one only needs the average over each prefix class multiplied by its probability, so vanishing class probabilities pose no difficulty. By $L^2$ convergence of conditional means and invariance of $\nu$ under each permutation, $H_\ell$ converges in $L^2$ to
$$
             H(\sigma,x)=\int g(\tau,R(\sigma,\tau)x)\,d\mu(\tau).
$$
Choose $\ell_k\to\infty$ sufficiently slowly, $\ell_k<k$, so that
$$
    H_k^*=\mathbb E[h_i(x)\mid i,x_{\le\ell_k}]
               \quad\text{satisfies}\quad
                (H_k^*,h_i(x))\ \Longrightarrow\ (H,Z).         \tag{4}
$$
This is a diagonal choice from the fixed-prefix limits.

**Recurrence on the retained coordinates.** We have $H>0$ almost everywhere on $\{g>0\}$. Otherwise let $b$ indicate the set where $g>0$ and $H=0$, of mass $\beta>0$. For independent $\sigma,\tau$ with law $\mu$ and independent $x$ with law $\nu$,
$$
                 b(\sigma,x)b(\tau,R(\sigma,\tau)x)=0
                   \quad\text{almost surely}.                  \tag{5}
$$
Approximate $b$ in $L^1$ to within $\beta/4$ by an indicator depending only on the first $m$ coordinates of both sequences. Sample a common length-$m$ prefix with the law induced by $\mu$, then $\sigma,\tau$ independently conditional on that prefix. This new pair law is absolutely continuous with respect to the old one since there are finitely many prefixes. The two arguments of $b$ in (5) each retain their original marginal law, and the two approximating indicators now agree by $R(a,a)=1$. The probability of disagreement of the true indicators is less than $\beta/2$, contradicting (5). This proves the claim. Since $F=0$ almost surely on $\{g=0\}$, it follows that
$$
                    \mathbb E[H\,1_{\{Z=0\}}]>0.              \tag{6}
$$

## 2. Replacing the other coordinates

Choose an orthonormal basis $1,\psi_1,\ldots,\psi_{q-1}$ of real functions on a uniform letter. Express each degree projection in products of these basis functions. In each coordinate $a>\ell_k$ replace the vector $\psi(x_a)$ by a vector $G_a$ of $q-1$ independent standard real Gaussians. The vectors in different coordinates are independent of one another and of the other data. Write $Q_{k,d}$ for the polynomial obtained from $h_i^{\le d}$, keeping $i,x_{\le\ell_k}$ as part of the randomness. Orthonormality is preserved, also in a mixture of replaced and unreplaced coordinates.

For fixed $d$ and real $s,t$ we claim
$$
   \mathbb E\left[e^{\mathrm i sH_k^*}
       \big(e^{\mathrm i t h_i^{\le d}(x)}
                       -e^{\mathrm i t Q_{k,d}(G)}\big)\right]\ \longrightarrow\ 0 ,
                                                                    \tag{7}
$$
where the expectation applies to the whole product. Here are details of the replacement estimate.

Any polynomial $P$ of degree at most $d$ in these blocks, using at most one basis entry from each block in each monomial, has $\|P\|_4\le L_q^d\|P\|_2$ for some $L_q$. Indeed for the vector $\xi$ in a single block,
$$
     \big(\mathbb E|u+v\cdot\xi|^4\big)^{1/2}
                      \le u^2+L_q^2 |v|^2
$$
by expanding, using zero mean, the bounded fourth moment in every unit direction, and $2|u||v|^3\le u^2|v|^2+|v|^4$. For random coefficients depending on the remaining blocks take the $L^2$ norm of the right side and use the triangle inequality. Induction over the blocks gives the asserted bound, since the coefficients of the nonconstant terms have degree at most $d-1$. The argument includes the unreplaced prefix.

Change one block at a time for fixed $i$. In each step write the polynomial as a constant in that block plus the terms involving it. The terms involving it have squared $L^2$ norm
$$
                b_a=\sum_{S\ni a,\ |S|\le d}\|(h_i)_S\|_2^2
$$
before and after replacement. Conditional on the other blocks, the first two moments of the changed terms agree and $H_k^*$ is unchanged. Taylor expansion through order two followed by the fourth moment estimate bounds the difference of the expectations by $O_{q,d,t}(b_a^{3/2})$. Since $\sum_a b_a\le d$ and $\max_{a>\ell_k} b_a\le 2^d/(\ell_k+1)$ by (3), summing proves (7). No uniform bound on the conditional influences for individual values of the prefix is needed.


## 3. Two points of a random analytic function

Let $G'$ be an independent copy of the Gaussian vectors and set $G(\theta)=G\cos\theta+G'\sin\theta$. With $Q_{k,-1}=0$, put
$$
      W_{k,d}(\theta)=(Q_{k,d}-Q_{k,d-1})(G(\theta)).
$$
This is a trigonometric polynomial of order at most $d$. It is stationary in $\theta$ jointly over the degrees and with $H_k^*$, by rotational invariance. With the circle measure of mass one, the expected sum of squares of the absolute values of its Fourier coefficients equals
$$
          \mathbb E_i\sum_{|S|=d}\|(h_i)_S\|_2^2 .
$$
Pass to a further subsequence so that $H_k^*$ and the coefficients at every fixed finite list of degrees converge jointly in distribution. This uses tightness from the second moment bounds and diagonal extraction. Write $H_*$ and $W_d$ for jointly realized limits. By (2) and lower semicontinuity the expected squared norm of the coefficients at degree $d$ is at most $C' e^{-cd}$, adjusting $C'$ for degree zero. Hence the series
$$
                           W(\theta)=\sum_{d\ge0}W_d(\theta)
$$
almost surely converges uniformly on $|\operatorname{Im}\theta|\le c/4$. Indeed the expected supremum of each term there is at most $\sqrt{(2d+1)C'}e^{-cd/4}$. It is analytic in the interior, stationary on the real circle and real there. At each fixed real argument the series converges in $L^2$ as well.

By (4), (7) and (2) the joint law of $(H_*,W(0))$ is the law of $(H,Z)$. To see this, compare joint characteristic functions at a fixed degree cutoff, then let that cutoff grow. The discarded part of $h_i$ has limiting upper $L^2$ norm at most $\sqrt C e^{-cd/2}$.

Conditional on $i,x_{\le\ell_k}$, the evaluations of $Q_{k,d}$ at $G(0)$ and $G(\pi/2)$ are independent. Their conditional means need not equal $H_k^*$, but differ from it in $L^2$ by at most $\|h_i-h_i^{\le d}\|_2$, with the norm also averaging $i$. Therefore for each bounded continuous $\varphi$,
$$
             \mathbb E\big[H_*\varphi(W(0))\big]
                  =\mathbb E\big[W(\pi/2)\varphi(W(0))\big].        \tag{8}
$$
In detail, at finite cutoff the absolute discrepancy is at most $\|\varphi\|_\infty\|h_i-h_i^{\le d}\|_2$. Pass first to the coefficient limits, using the bounded second moments for uniform integrability, and then to infinite degree using (2) and $L^2$ convergence. Thus we do not need to pass any conditional independence claim to the limit.

Almost surely, if $W(0)=0$ then $W$ vanishes identically. A nonzero analytic function has a zero set of measure zero on the circle, so the probability of a zero at a uniform point on a nonzero sample is zero. Stationarity gives the same probability at zero. Taking bounded continuous approximations to $1_{\{0\}}$ in (8) now gives
$$
                   \mathbb E[H\,1_{\{Z=0\}}]=0,
$$
contradicting (6). This proves the theorem.

## Limit of the argument

The proof allows loss of an arbitrary $o(1)$ in the mean square approximation, with no specified rate. It does use exponential decay after the limit in $k$. A bound that merely tends to zero with $d$ would justify replacement at fixed degree and produce an $L^2$ process on the circle. An $L^2$ process may vanish on an arc without vanishing identically. Neither such a bound nor (2) is known for general families in problem 810.

The replacement principle here is the low-influence argument of Mossel, O'Donnell and Oleszkiewicz, [Noise stability of functions with low influences](https://arxiv.org/abs/math/0503503). We included the needed elementary case. The passage to the countably many discrete coordinates and the use of (8) concern this crossing problem.
