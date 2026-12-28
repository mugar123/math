# Returning with a factor chosen by the slope

28 December 2026. Two probability lemmas for [the affine case](affine-limits.md). All spaces below are standard Borel probability spaces, with subprobabilities where specified. The row and column spaces $\mathcal R,\mathcal C$ are spaces of countable sequences of finite labels, with their Borel laws. Write $\lambda$ for the product of those two laws. Let $\Gamma$ be a vector space of at most countable dimension over a fixed finite prime field. Its compact dual $H$ here consists of linear maps $\theta:\Gamma\to\mathbb F_p$, with uniform independent values on a basis under Haar probability $m$. Use
$$
                 \Omega=(\mathcal R\times\mathcal C)\times H,
                   \qquad \omega=\lambda\times m.
$$
Write $P_U$ for the conditional expectation retaining the row, the column and the restriction of $\theta$ to a subspace $U\subseteq\Gamma$. This averages over all extensions in the other phase coordinates. For $f\in L^2(\omega)$ it keeps exactly the Fourier terms indexed by $U$. In particular $P_UP_V=P_{U\cap V}$.

## Positivity for variable projections

**Lemma 1.** Let $\tau$ be a law on pairs $(\alpha,\xi)$ with $\xi=(r,c,\theta)\in\Omega$. The marginal law of $\xi$ has an $L^2(\omega)$ density, and conditionally on $\alpha$ the row and column have law $\lambda$. Suppose there are measurable subspaces $K_\alpha,J_\alpha\subseteq\Gamma$ such that

1. the $K_\alpha$ form a chain under inclusion and $K_\alpha\cap J_\alpha=0$ almost surely,
2. conditionally on $\alpha,r,c,\theta|_{K_\alpha}$ the law of $\theta$ is uniform over all extensions.

Then for any measurable $0\le W\le1$ on $\Omega$,
$$
          W(\xi)>0\quad\Longrightarrow\quad
                  P_{J_\alpha}W(\xi)>0
                     \quad\text{for }\tau\text{-almost all pairs}.       \tag{1}
$$
In addition the conditional law of $(r,c,\theta|_{J_\alpha})$ given $\alpha$ is the projection of $\omega$ to these coordinates.

Measurability of a subspace means measurability of membership for each vector. The chain condition is on a single conull set of parameters. Conditional expectations with a varying subspace can be defined by integration over extensions. One can choose bases and complements by the first available vectors of a fixed enumeration. This gives measurable kernels, and we take Borel representatives. The last assertion follows at once from the trivial intersection. A subtlety for (1) is that the full law of $\xi$ given $\alpha$ might be singular with respect to $\omega$.

Take increasing finite-dimensional $\Gamma_l$ with union $\Gamma$, and write $P_l=P_{\Gamma_l}$. We first give a single maximal bound. For $0\le h\in L^2(\omega)$ there is $D$ with $\|D\|_2\le4\|h\|_2$ such that for every $l$ and every cut $K$ in the chain,
$$
                         P_{K\cap\Gamma_l}h\le D .                    \tag{2}
$$
Here the left hand sides can be taken simultaneously since there are only countably many different finite intersections. For each of these intersections pick one representing member $K$ of the chain. For the resulting countable chain, Doob's $L^2$ inequality on each finite subchain and monotone convergence give $\|\sup_K P_K h\|_2\le 2\|h\|_2$. Apply the same inequality to $D=\sup_l P_l(\sup_K P_K h)$. Commutation gives (2). The bound holds outside one $\omega$-null set for all the finite intersections.

Let $W_j=P_jW$, $Z_\alpha=1_{\{P_{J_\alpha}W=0\}}$ and $h_j=|W-W_j|$. For each fixed $\alpha$ we have $WZ_\alpha=0$ almost everywhere under $\omega$, by nonnegativity. Also $P_{K_\alpha}(W_j Z_\alpha)$ depends on only finitely many of the phase coordinates in $K_\alpha$. In fact expand $W_j$ in characters $e(\theta(L))$ with $L\in\Gamma_j$. For each term at most one frequency of $Z_\alpha$ can move $L$ into $K_\alpha$, since this frequency belongs to $J_\alpha$ and the intersection is trivial. The assertion holds pointwise in the low phase labels for almost all rows and columns. To see this, integrate first in all extensions of a fixed low label. The $J_\alpha$ labels are Haar there, so the Fourier calculation works for every value of the low label.

Choose $l$ large enough to contain the finitely many resulting frequencies. Then
$$
        P_{K_\alpha}(W_jZ_\alpha)
           =P_{K_\alpha\cap\Gamma_l}(W_jZ_\alpha)
           \le P_{K_\alpha\cap\Gamma_l} h_j .                       \tag{3}
$$
The equality holds for all low labels as just observed. The inequality is an almost everywhere inequality under $\omega$ between functions on finite phase coordinates, so it too holds at every low label for almost all rows and columns. This last assertion can be used under $\tau$ by the conditional row and column law. Finally (2) bounds the right side under $\tau$, by absolute continuity of the aggregate marginal. These choices can also be made measurably by enumerating the possible frequencies.

By assumption 2 the integral of $W_j Z_\alpha$ under $\tau$ equals that of the left hand side in (3). It is therefore at most $4\|h_j\|_2$ times the $L^2$ norm of the marginal density. Also $\int h_j\,d\tau\to0$, by the same density bound and $L^2$ convergence. This gives (1).

## A conditional row argument

**Lemma 2.** Let $\sigma$ be a random parameter. Given $\sigma$ sample two endpoints $d_1,d_2$ independently from a subprobability $\mu_\sigma$ of marked endpoints. An endpoint has a label
$$
                        \xi(d)=(r(d),c(d),\theta(d))\in\Omega
$$
and can carry further data. Suppose that

* For almost every $\sigma$, the row marginal of $\mu_\sigma$ is dominated by the row law on $\mathcal R$.
* Averaging over $\sigma$, the image of $\mu_\sigma$ on $\Omega$ is a measure $\mu\le C\omega$ of positive mass.

Let $T_1,T_2\in H$ be additional random labels, each separately Haar given $\sigma,d_1,d_2$. The crossed cells are
$$
     \xi_{12}=(r(d_1),c(d_2),T_1),\qquad
     \xi_{21}=(r(d_2),c(d_1),T_2).
$$
Suppose that along some increasing exhaustion $\Gamma_j$ by finite-dimensional subspaces there are finite endpoint types $t_j(\sigma,d)$, including $\theta(d)|_{\Gamma_j}$, with this property almost surely. When the types agree, $T_1|_{\Gamma_j}$ equals the common restriction if and only if $T_2|_{\Gamma_j}$ does.

For $0\le W\le1$ with $W>0$ almost everywhere under $\mu$ the mean of $W(\xi_{12})W(\xi_{21})$ is strictly positive under this pair experiment.

To prove this, fix $j$. For any finite row partition by the first $l$ row coordinates, subdivide the marked endpoints at each $\sigma$ by row class and type $t_j$. Give a pair in the same part $B$ weight $1/\mu_\sigma(B)$, giving all other pairs weight zero and omitting parts of zero mass. Here pairs before weighting are integrated against $\mu_\sigma\otimes\mu_\sigma$ without normalization. The weighting recovers the single-sample measure $\mu_\sigma$ at each endpoint, since integrating over the second member of a part cancels the reciprocal mass. The resulting total mass averaged over $\sigma$ is $\mu(\Omega)$. Additionally impose the equality for $T_1$ in the hypothesis, multiplying by $p^{\dim\Gamma_j}$. This preserves both endpoint marginals since $T_1$ is Haar. It imposes the same equality for $T_2$, with no further cost. Each crossed phase label has, separately, the conditional distribution of a uniform extension of the specified values. The weighted law remains absolutely continuous with respect to the original pair law.

For each crossed cell and every bounded measurable $F$ on $\Omega$, its integral of $F$ in this weighted experiment tends as $l\to\infty$ to
$$
                             \int P_j F\,d\mu .                   \tag{4}
$$
In fact, for the first cross this is exact as soon as the row dependence of $F$ is on the first $l$ coordinates only. These equal those of the second endpoint, which also supplies the column and the prescribed phases. The roles interchange for the second cross.

Here is the uniform absolute continuity needed for general $F$. For $b>0$, discard at each $\sigma$ those parts $B$ of mass less than $b$ times the row probability $\lambda_{\mathcal R}(I)$ of their row class $I$. This costs at most $b$ times the number of types, measured in the weighted law. The first crossed marginal on the remaining pairs is bounded above by
$$
                           p^{\dim\Gamma_j} C\,\omega/b .
$$
Indeed, for a nonnegative test drop the phase constraint while keeping its multiplier, and replace $1/\mu_\sigma(B)$ by $1/(b\lambda_{\mathcal R}(I))$. Drop the agreement of types. For a fixed second endpoint the first row is bounded by the row law restricted to $I$. On averaging the second endpoint over $\sigma$ its column law restricted by its row in $I$ is at most $C\lambda_{\mathcal R}(I)$ times the column law. Sum over $I$ to get the bound. The other crossed marginal satisfies the same estimate, using the equivalent phase constraint. This proves (4) by approximation in $L^1(\omega)$ with bounded tests on finitely many row coordinates, first fixing $b$ and finally letting it decrease.

Apply (4) with $F=1_{\{W=0\}}$. Then $\int P_jF\,d\mu\to0$ as $j\to\infty$ because $\mu\le C\omega$ and $F=0$ $\mu$-almost everywhere. Fix $j$ sufficiently large and then $l$ sufficiently large. The weighted mass of pairs with either crossed value zero is less than the total mass $\mu(\Omega)$. Absolute continuity gives the conclusion for the original experiment. This order of limits avoids any requirement on the growth in the number of types.

