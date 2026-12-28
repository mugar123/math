# Alternating forms over several prime fields

28 December 2026. Tools for the [five-letter argument](five-letters.md). The set of primes below is fixed. We need the fields of orders two, three and five at the same time. Neither the distribution on the inputs nor the functions on the outputs need factor over the primes.

## Two statements

Let $\mathcal P$ be a finite nonempty set of primes. All vector spaces in the two statements are finite-dimensional. In a product of vector spaces over the corresponding prime fields, a subspace or a quotient is always taken separately at each prime. The dimensions and codimensions without subscripts are sums of the separate ones. This includes all additive subgroups, by multiplying by integers that are one at a specified prime and zero at the others. Write $e_p(x)=\exp(2\pi i x/p)$ for $x\in\mathbb F_p$.

**Phase estimate.** Suppose a law $\mu$ on $V=\prod_p V_p$ satisfies
$$
                  \mu(a+F)\le \exp(-\eta\,\operatorname{codim} F)           \tag{1}
$$
for all cosets, for fixed $\eta>0$. Given scalar alternating bilinear forms $a_p$ on $V_p$ of total rank $r$, put
$$
             K g(i)=\mathbb E_{j\sim\mu}\prod_p e_p(a_p(i_p,j_p))g(j).
$$
Then $\|K\|_{L^2(\mu)\to L^2(\mu)}\le C e^{-cr}$ for constants $C,c>0$ depending only on $\eta,\mathcal P$. We can also use a sample space mapping to $V$ with image law $\mu$, since taking conditional expectation before this operator and pulling back afterwards preserve the bound.

**Limit estimate.** Let $n\to\infty$ and $\dim W_p=O(n)$. Let
$$
       L_p\le\bigwedge^2 W_p,\qquad
       \dim(L_p\cap\ker\pi_E)\le C_0\dim E\quad(E\le W_p),             \tag{2}
$$
where $\pi_E$ is exterior projection to $W_p/E$ and $C_0$ is fixed. For $a=(a_p)_p$ let $U_p(a)$ be the column space of the skew matrix of $a_p$, with zero diagonal also at $p=2$. Write $r(a)=\sum_p\dim U_p(a)$. Take complex arrays $b$ supported on $\prod_p L_p$ satisfying
$$
      b(-a)=\overline{b(a)},\quad b(0)\longrightarrow\delta\ne0,
      \quad \sum_{r(a)>r}|b(a)|^2\le C_1\exp(-c_1 r)\qquad(r\ge0)
$$
with $C_1,c_1>0$ fixed. Require diffuseness at each bounded rank, meaning for every fixed $r,p$ and every sequence $E\le W_p$ of dimension $o(n)$ that
$$
       \sum_{r(a)\le r,\ U_p(a)\cap E\ne0}|b(a)|^2=o(1).             \tag{3}
$$
For independent uniform linear functionals $x_p$ on the exterior squares, every weak limit of the real variable
$$
                       \sum_a b(a)\prod_p e_p(x_p(a_p))             \tag{4}
$$
assigns mass zero to zero.

We prove the phase estimate first. For the limit estimate we give the changes to the full proofs for [binary moments](alternating-moments.md) and [Gaussian limits](alternating-limits.md).

## Proof of the phase estimate

Quotient by the radical separately at each prime and choose separate input and output bases. The phase is now the nondegenerate pairing $[x,y]=\prod_p e_p(x_p\cdot y_p)$ on $D=\prod_p\mathbb F_p^{r_p}$, where $r_p$ are the ranks. Both image laws $\mu_1,\mu_2$ satisfy (1). Suppose $\lambda=\|K\|=\exp(-o(r))$ along a sequence with $r\to\infty$. As in the [binary proof](bilinear-crossings.md), the trace of the square of $KK^*$ gives
$$
            \lambda^4\le\mathbb E_{x,x'\sim\mu_1}|\widehat\mu_2(x-x')|^2,
            \qquad\widehat\mu_2(u)=\mathbb E_{y\sim\mu_2}[u,y].
$$
Set $\gamma_0=\lambda^2/2$, $\gamma_{j+1}=\gamma_j^2/2$ and $S_j=\{u:|\widehat\mu_2(u)|\ge\gamma_j\}$. Every atom of $x-x'$ has mass at most $\exp(-\eta r)$, so $|S_0|\ge\exp(\eta r-o(r))$. For independent uniform $u,v$ in $S_j$, the probability of $u-v\in S_{j+1}$ is at least $\gamma_j^2/2$. Multiply each character by a phase making its mean nonnegative, average over the characters and take the mean square in $y$. Its lower bound by Jensen is $\gamma_j^2$ and its expansion is bounded above by $\mathbb E|\widehat\mu_2(u-v)|$.

Take $l\to\infty$ slowly enough that $\gamma_l=\exp(-o(r))$. Since $\log |D|=O(r)$, some $j<l$ has $|S_{j+1}|\le\exp(o(r))|S_j|$. [Tao's theorem 5.4(ii) to (iv)](https://arxiv.org/abs/math/0601431v3) on $S_j,-S_j$ with the pairs summing into $S_{j+1}$ gives a translate of an approximate group $H$ meeting $S_j$ in at least $\exp(-o(r))|S_j|$ elements, with $|H|\le\exp(o(r))|S_j|$ and $|H+H|\le\exp(o(r))|H|$. The torsion divides $\prod_p p$. By [Gowers, Green, Manners and Tao, Theorem 1.1](https://arxiv.org/abs/2404.02244v2), $H$ is covered by $\exp(o(r))$ cosets of a subgroup $F$ of size at most $|H|$. Thus some $u_0+F$ has a fraction $\exp(-o(r))$ or more of its elements in $S_j$, and $\dim F=\Omega(r)$. Orthogonality now gives
$$
   \exp(-o(r))\le\mathbb E_{u\in u_0+F}|\widehat\mu_2(u)|^2
       \le\Pr_{y,y'\sim\mu_2}(y-y'\in F^\perp)
       \le\exp(-\eta\dim F),
$$
a contradiction. This sequential contradiction gives the claimed constants by enlarging $C$ for bounded ranks.


## One prime in the moment argument

First take one fixed prime $p$. We need the following version of the [moment lemma](alternating-moments.md). On a bounded number of cosets of $L_p$ at bounded ranks, the absolute sum
$$
                     \sum_{\sum_i a_i=0}\prod_i |b_i(a_i)|           \tag{5}
$$
is $O(\prod_i\|b_i\|_2)$ for fixed arity. If the norms are bounded and the arrays diffuse, the terms of mass other than $o(1)$ in total have a decomposition into forms on the pairwise intersections of supports. These intersections are in direct sum. The two forms assigned to the same pair at its two ends are now **negatives** of one another.

Here are the details that depend on the field in that proof.

* Use $uv^{\mathsf T}-vu^{\mathsf T}$ for $u\wedge v$. Projecting out a line in the support still drops the rank by two, by the alternating normal form. In the fourth moment induction the two pair sums are opposite, each giving boundedly many decompositions on independent supports. In summing the overlapping pairs a form is charged at most $p^{\dim U}$ times. The fourth norm of the Fourier polynomial uses two reflected arrays, since conjugation replaces $b(a)$ by $\overline{b(-a)}$. These arrays still have the required coset and rank bounds. The induction, successive squaring and Hölder give (5). On the annihilator of the span of $M$ allowed forms the normalized polynomial equals $\sqrt M$ as before, and the annihilator has probability at least $p^{-O(n)}$. Thus $M=\exp(o(n))$. The entropy inequality (5) in the moment lemma uses only absolute values.
* In the small space argument, for $J=Y+V$ use the marginal distributions $p_1,p_2$ of $Y,-V$ given the conditioning variable. The same likelihood ratio estimate gives $\sum_y\sqrt{p_1(y)p_2(y-j)}\ge 1/(2K)$, whence $w=\sqrt{(p_1+p_2)/2}$ has correlation at least $1/(4K)$ with its translate by $j$. For any one coordinate distribution $q$ let $d=1-\max q$. Its unit shift correlation $\sum_z\sqrt{q(z)q(z-1)}$ is at most $2\sqrt d+d$. The two terms incident with a maximizing atom are at most $\sqrt d$ each, and Cauchy–Schwarz bounds the rest by $d$. Also $H(q)\ge-\log_2(1-d)\ge d$. Conditioning on the remaining coordinates and using Jensen therefore bounds the square of the averaged correlation by nine times the conditional entropy. Summing over a basis still gives an $o(n)$ bound for the dimension. The same conclusion for a difference uses $-V$ in place of $V$.
* The argument with a fixed pattern now uses injections of spaces over $\mathbb F_p$. Escape, (6) and (7) of the moment lemma are unchanged since the number of patterns and the number of choices of each restriction given its form are bounded. For the intersection in the quotient by $D$ write $u_i-u_j\in D$, subtract the incident components with their respective signs and use the small space argument for the difference. If the nonincident part is zero the adjusted lifts agree. In ruling out the residual relation, the block diagonal alternating tensor still has invertible blocks on their supports, and the composition of sum, tensor and transpose sum is zero. All the dimension and entropy inequalities are independent of characteristic. The gluing step uses the difference of the two adjusted lifts as the element of $D_e$. Modifying the value of one lift by the signed difference works over any field. The entropy cost of removing the conditioning on edges is unchanged.
* In the final projection each $D_{ij}\otimes(B/D)$ component is a sum of two terms with sum zero, lying in spaces with zero intersection, so both vanish. A mixed component occurs once and vanishes. The two remaining $\bigwedge^2 D_{ij}$ components sum to zero. This proves the claimed sign convention.


## Several primes and Gaussian limits

For products of fields use (5) one prime at a time. Fix the variables at one prime and sum over all others with the zero-sum constraints there. The bound by the product of the remaining Euclidean norms is uniform in the fixed values. The new arrays at the chosen prime are thus
$$
              B_i(u)=\left(\sum_{a:a_p=u}|b_i(a)|^2\right)^{1/2}.
$$
Their supports lie in a bounded number of cosets of $L_p$, their ranks are bounded and they are diffuse by (3). Induction gives the norm bound. Applying the one-prime exceptional mass estimate to $B_i$ bounds by $o(1)$ all failures of the pair decomposition at this prime, and the union over primes is finite. Thus each edge carries one tuple of forms and the opposite tuple at the other end. Directness means directness at every prime.

For clarity we describe the Hilbert space and moment argument in the [limit lemma](alternating-limits.md) with complex coefficients. Grade by total rank and use the complex Euclidean inner product, conjugate linear in the second entry, on the Hilbert spaces of that proof. The antilinear involution $b^*(a)=\overline{b(-a)}$ interchanges opposite cosets and preserves diffuseness. The product $\star$ uses decompositions $a=b+c$ with independent supports at every prime. There are boundedly many at bounded total rank. The proof of boundedness, diffuseness and associativity applies prime by prime. The involution respects products. Consequently the orthogonal primitive spaces are invariant under it and split by coset, just as the product spans do.

A primitive representative in one coset still has vanishing operator norm in (2) of the limit lemma for each nontrivial split of total rank. Indeed the coset of the column is specified by the coset of the row and conversely. For a block with unit left and right singular vectors $u,v$ and large singular value, the two vectors are diffuse by the squared row and column estimates. The scalar $u^* M v$ in matrix notation is the Hilbert inner product of the primitive with $u\star\bar v$, a contradiction. Representatives are always taken on the specified coset here.

Orient every edge in the moment expansion and use $a_e$ at one end and $-a_e$ at the other. The arguments in (3) and (4) of the limit lemma apply to these variables. Indeed negation permutes indices and preserves supports. The proof of negligible weight for global failure of directness uses the same relative entropy bound, exposing the edge variables independently and checking every prime. A contraction along an edge still has the operator bound of the flattening, since reversing the sign of its index is unitary. Thus only matchings survive and the pairing on each edge is
$$
               \lim_{\mathcal U}\sum_a p_i(a)p_j(-a)
                    =\langle p_i,p_j^*\rangle.                      \tag{6}
$$
Here $\mathcal U$ denotes the ultrafilter used in the limit lemma. Orthogonality for second moments with a conjugate follows by using the reflected conjugate array on the second group.

On the real space fixed by $*$, (6) is the real Hilbert inner product. Every primitive is a linear combination of two fixed vectors $(p+p^*)/2$ and $(p-p^*)/(2i)$. For a single-coset primitive these representatives use at most two cosets, and all their mixed moment identities follow by expansion. Hence the method of moments applies to the joint real and imaginary parts and gives the real Gaussian family of the limit lemma, extended complex linearly. Finite $\star$ products converge to Wick products by expanding the **squared modulus** of the difference using (6). The resulting map is isometric and respects conjugation. In particular (4) has real Gaussian polynomial limits at every rank in the sense of that lemma, with degree at most the total rank. The exponential tail and the rotation argument there give the limit estimate. The independence at angles zero and $\pi/2$ comes from the two copies of the entire Gaussian family and does not require independence of any of the original coefficient arrays.

