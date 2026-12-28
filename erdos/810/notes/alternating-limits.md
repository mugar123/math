# Gaussian limits graded by the rank of an alternating form

28 December 2026. A second lemma for [binary crossings](bilinear-crossings.md). We use the notation, moment bounds and decomposition of [the moment lemma](alternating-moments.md).

## Statement

Let $W,L$ satisfy (1) of the moment lemma for a fixed $C$. Let $b$ be a sequence of real coefficient arrays supported on $L$, with bounded squared norm, $b(0)\to\delta\ne0$, and
$$
             \sum_{\operatorname{rank}a>r}|b(a)|^2\le C_0 e^{-cr}
                  \quad(r\ge0)                                     \tag{1}
$$
for fixed positive constants. Suppose each fixed rank part is diffuse in the sense of (2) of the moment lemma. With $x$ uniform in $(\bigwedge^2 W)^*$, every weak limit of
$$
                         P_b(x)=\sum_a b(a)(-1)^{x(a)}
$$
gives zero probability to zero.

We prove the statement by describing the possible limits. The relevant Gaussian variables come from sums that cannot be decomposed into independent lower rank factors. A direct replacement of the entries of the random alternating matrix by Gaussian variables would not have this property.

## A graded Hilbert space

Pass to a subsequence giving the desired weak limit and fix a nonprincipal ultrafilter on the subsequence. All limits in the construction of the Hilbert spaces are along this ultrafilter. One can equivalently take diagonal subsequences for the countably many approximations used below. On rank $r$ take bounded sequences of real coefficient arrays, with inner product the limit of their Euclidean inner products, identifying sequences at limiting distance zero. This Hilbert space is complete. For example, from a Cauchy sequence take a subsequence with successive distances below $2^{-j}$. Choose nested sets in the ultrafilter on which the first $j$ finite-dimensional comparisons hold with bounds $2^{1-l}$ for the $l$th difference, and indices at least $j$. At each index use the last of these approximations available there. This is a bounded representative of the limit if the first approximation is bounded, using zero off the first set.

Diffuseness here means that
$$
     \lim_{\epsilon\downarrow0}\lim_{\mathcal U}
     \sup_{\dim E\le\epsilon n}
            \sum_{U(a)\cap E\ne0} |b(a)|^2=0.
$$
This defines a closed linear subspace by the triangle inequality. The moment lemma still applies with this convention. A failure at positive limiting mass would give an ordinary subsequence on which the finitely many arrays are diffuse, by choosing successively smaller $\epsilon$ and diagonalizing the displayed bounds.

For each sequence of cosets of $L$, take the closed subspace of diffuse arrays at rank $r$ supported in that coset. Two such spaces agree or are orthogonal, according as the cosets agree or differ on a set in the ultrafilter. Let $\mathcal H_r$ be the Hilbert sum of these spaces inside the preceding Hilbert space. In particular any element of a single summand has a representative supported in that one coset. The space $\mathcal H_0$ consists of the constants.

Define a product from ranks $s,t$ to rank $s+t$ by
$$
             (f\star g)(a)=
             \sum_{\substack{b+c=a\\U(b)\cap U(c)=0}} f(b)g(c).
$$
All coefficients in this display are at the indicated ranks. There are boundedly many decompositions per $a$, since $U(b),U(c)\le U(a)$ and the ranks are fixed. Thus this product is bounded in Euclidean norms uniformly in $n$. It preserves diffuseness. In fact for a test space $E$ of dimension $o(n)$ one can charge any intersection to $U(b)$ meeting $E$, or to $U(c)$ meeting $E+U(b)$. After Cauchy–Schwarz over the bounded list, use diffuseness first for $f$ and then uniformly for $g$ with the test space enlarged by at most $s$ dimensions. The same proof works with the displayed ultrafilter convention. Cosets add, so the product extends by continuity to all the $\mathcal H_r$. It is associative and commutative, since in a longer product the required supports must be in direct sum.

For $r>0$ define $\mathcal P_r$ to be the orthogonal complement in $\mathcal H_r$ of the closed span of products of two positive ranks adding to $r$. We call its elements primitive. The product span is preserved by projection to any one coset. To see this, approximate the factors by finite sums of single-coset factors and project their products. Thus the primitive space too splits by cosets. Induction on rank shows that every $\mathcal H_r$ is the closed span of products of primitives each lying in a single coset.

## A vanishing operator norm

Take a primitive in a single coset summand at rank $r$. Choose a representative $p$ supported in that coset at every index of the sequence, as we may by the definition of the summand. In this section and in the moment calculation below we always make this choice for each primitive. A perturbation tending to zero in coefficient norm need not preserve higher moments if its support is unrestricted. For $s+t=r$ with both ranks positive, form the matrix
$$
                  M_{b,c}=1_{\{U(b)\cap U(c)=0\}}\,p(b+c)           \tag{2}
$$
on **all** forms of ranks $s,t$. Its operator norm tends to zero. Otherwise, along the ultrafilter there are singular values above a fixed positive number. The matrix splits into separate blocks indexed by the coset of $b$, since that coset specifies the coset of $c$ uniquely and conversely. Take unit left and right singular vectors of a large singular value within a single block. Both are diffuse. Indeed the squared norm of the left vector restricted to $U(b)$ meeting $E$ is bounded by the inverse squared singular value times the sum of the squares of the corresponding rows. That sum is at most a constant times $\sum_{U(a)\cap E\ne0}|p(a)|^2$ by the bounded decomposition count. The other vector is treated identically. These two vectors would give a product having nonzero inner product with $p$, which is impossible. This proves the norm assertion.


## Computing mixed moments

Let $p_1,\ldots,p_m$ be single-coset primitive representatives of positive ranks $r_i$, in groups given by a partition $\mathcal B$ of $[m]$. We claim
$$
 \lim_{\mathcal U}\mathbb E_x\prod_{B\in\mathcal B}
               P_{\mathop{\star}_{i\in B}p_i}(x)
       =\sum_{\mathcal M}\prod_{ij\in\mathcal M}\langle p_i,p_j\rangle ,
                                                                      \tag{3}
$$
where $\mathcal M$ runs over perfect matchings with no edge inside a group. Different ranks are orthogonal.

Expanding the left side imposes $\sum a_i=0$ and directness of supports within each group. By the moment lemma, up to $o(1)$ in absolute error, only decompositions (4) of that lemma remain. For each such tuple there is a unique simple graph on $[m]$ with a nonzero form $a_e$ on each edge. Indeed the pair supports are precisely the pairwise intersections, and the block on each support is determined. All edge supports together are in direct sum. The graph has no isolated vertices and no edges inside a group. There are finitely many graphs and choices of the edge ranks, which must add to $r_i$ at $i$.

Fix one graph and rank assignment. On the incident variables at $i$ put the array
$$
 F_i((a_e)_{e\ni i})=
  1_{\{\text{incident supports in direct sum}\}}\,
                       p_i\left(\sum_{e\ni i}a_e\right).            \tag{4}
$$
Its Euclidean norm is bounded by the fixed-rank decomposition count. The sum of $\prod_i|F_i|$ over all edge variables is at most $\prod_i\|F_i\|_2$. Indeed sum one edge at a time by Cauchy–Schwarz at its two ends, replacing each affected array by the square root of the sum of its squares in that variable. This argument also allows parallel edges but no loops.

We can drop the requirement of directness across the whole graph at cost $o(1)$. Otherwise give the exceptional tuples probability proportional to $\prod_i|F_i|$ along a set of indices of positive limiting mass in the sense that their total weight stays bounded below. Let $Z$ be their list of edge variables and $Z_i$ the incident list. Each edge marginal is diffuse as a probability law on supports. Indeed, charge an edge meeting $E$ to one of its endpoints, and use the preceding Cauchy–Schwarz bound with that array restricted. Its squared norm is bounded by a constant times $\sum_{U(a)\cap E\ne0}|p_i(a)|^2$. Taking logarithms of the probabilities as in the moment lemma gives
$$
                          \sum_i H(Z_i)\le2H(Z)+O(1).
$$
The chain rule for a simple graph, as in the proof of (7) of that lemma, gives bounded relative entropy from the product of the edge marginals. Under the product, expose the boundedly many forms successively. Meeting the span of earlier supports has probability $o(1)$ since the span has bounded dimension. The same holds under the original probability law, a contradiction. This proves the claimed error estimate, also for signed products.

If a vertex $i$ has at least two neighbours, view (4) as a matrix with one incident variable $a_e$ on one side and all other incident variables on the other. It factors as (2) composed with the map summing entries over direct decompositions of the remaining form, of bounded operator norm by the decomposition count. Its operator norm tends to zero. Contract the arrays at $i$ and the other endpoint of $e$ along $e$. The resulting array has Euclidean norm $o(1)$ by the operator bound times the Euclidean norm at that other endpoint. The original graph was simple, so merging these vertices produces no loop in the remaining graph. The Cauchy–Schwarz bound for the remaining contraction makes its contribution $o(1)$. Thus only matchings survive. Each matching contributes precisely the product in (3).

## From moments to laws

Use a centred Gaussian family $G(p)$ indexed linearly by the orthogonal sum of the spaces $\mathcal P_r$, with covariance their Hilbert inner product. Only countably many variables are needed for a given application, by taking a sequence of finite approximations. The Wick product $:G(p_1)\cdots G(p_s):$ is the coefficient of $t_1\cdots t_s$ in
$$
 \exp\left(\sum_i t_i G(p_i)-\tfrac12\left\|\sum_i t_i p_i\right\|^2\right).
$$
The expectation of a product of Wick products is the right side of (3). This follows by the Gaussian exponential identity, which leaves only covariance terms between different groups. In particular a $\star$ product maps isometrically, on taking linear combinations, to the corresponding Wick product. To check the isometry use (3) for two groups and Fourier orthogonality. Products from distinct total ranks are orthogonal on both sides. By completion this gives a linear isometry $\mathcal J$ from the sum of the $\mathcal H_r$ to Gaussian $L^2$, sending constants to constants. The image of $\mathcal H_r$ is in the closed space of polynomials of degree at most $r$.

For clarity, we also verify convergence in distribution. Single primitive variables $P_p$ converge jointly to their Gaussian counterparts by (3) with singleton groups and the method of moments. All required moments are uniformly bounded, and the Gaussian law is determined by its moments. This reasoning applies along the ultrafilter by tightness and convergence of the moments of any limiting law. For a finite product $\mathop{\star}p_i$, the difference between $P_{\mathop{\star}p_i}$ and the corresponding Wick polynomial evaluated at the finite variables $P_{p_i}$, with the **limiting** covariances, tends to zero in $L^2$. Expand the square and apply (3) to each term, using singleton groups for the individual variables in the polynomial. Its limit is the squared difference of identical Wick polynomials. This avoids any moment determinacy assumption for higher degree polynomials.

For a finite sum of fixed ranks it now suffices to approximate its Hilbert space element by linear combinations of products and use the $L^2$ estimate on both sides, for instance on testing against bounded Lipschitz functions. For the original arrays (1) gives a uniform tail estimate. Their weak limit therefore has the law of
$$
                         \sum_{r\ge0} L_r ,
       \qquad L_r=\mathcal J(b_{\text{rank }r}),\qquad L_0=\delta .
$$
Each $L_r$ has squared norm at most $C_1 e^{-cr}$ and is a limit of polynomials of degree at most $r$.


## A zero of the limit

Take an independent copy $G'$ and use $G\cos\theta+G'\sin\theta$ in place of $G$. Then $L_r(\theta)$ is a stationary trigonometric polynomial of order at most $r$. For limits of polynomials this follows in $L^2$ on the circle times the probability space, since the finite set of Fourier modes is closed. Evaluation at each fixed angle is consistent with the usual $L^2$ approximation since rotation preserves the law and evaluation on finitely many modes is bounded. Stationarity holds jointly for all the coefficients under translation.

By Parseval the expected sum of the squared absolute values of its coefficients is $\|L_r\|_2^2$. The expected supremum on $|\operatorname{Im}\theta|\le c/4$ is at most
$\sqrt{(2r+1)C_1}\,e^{-cr/4}$.
Thus the full sum converges uniformly almost surely there and is analytic in the interior. By Fubini, a sample not identically zero has probability zero of vanishing at a uniformly chosen angle. Stationarity gives the same conclusion at the fixed angle zero, since vanishing identically is a translation invariant event measurable on a countable dense subset. If the probability of vanishing at zero is $p$, the sample must then also vanish at $\pi/2$ whenever it vanishes at zero, up to a null event. The two evaluations are independent, being functions of $G$ and $G'$ respectively. Thus $p=p^2$. The mean $\delta$ is nonzero, ruling out $p=1$. This proves the statement.

