# Products of simple groups and small affine groups

28 December 2026. A weighted Fourier bound for the [five-letter argument](five-letters.md). Besides $A_5$, the required groups are the three nonabelian proper subgroups of $A_5$ up to isomorphism, and one group obtained by giving two of them a common quotient of order two.

## Statement

Let $G=\prod_{t=1}^s G_t$ with each factor one of the following.

* $A_5$, with any nontrivial unitary irreducible representation $\rho_t$.
* $V_t\rtimes C_{\ell_t}$, where $C_\ell=\mathbb Z/\ell\mathbb Z$. Take either $\ell_t=2$ and $V_t$ a nonempty product of a subset of $\mathbb F_3,\mathbb F_5$, with action by negation, or $\ell_t=3$ and $V_t=(\mathbb F_4,+)$, with action of a generator by multiplication by a fixed element of order three. Use a unitary irreducible representation $\rho_t$ of dimension $\ell_t$.

Call the second kind affine, and write $\sigma_t$ for its projection on $C_{\ell_t}$. Put $\rho=\bigotimes_t\rho_t$. The allowed tests on a group element $g$ are as follows.

1. In one coordinate require membership of a left coset of a proper subgroup.
2. On two distinct $A_5$ coordinates require $g_i=b\phi(g_j)$ for some $b\in A_5$ and some automorphism $\phi$.
3. On two distinct affine coordinates with the same $\ell$ require $\sigma_i(g_i)=d+u\sigma_j(g_j)$ for $d\in C_\ell$ and $u\in\mathbb F_\ell^\times$.

Fix $\eta>0$. Choose $0\le\epsilon<1$ so that
$$
          \epsilon\log 60 < (1-\epsilon)\min(\eta,\log 2).           \tag{1}
$$
Here and throughout this note $\log$ is natural. Suppose that a probability law $\mu$ on $G$ has a set of at least $(1-\epsilon)s$ coordinates on which every list of $m$ tests on disjoint coordinates has simultaneous success probability at most $\exp(-\eta m)$.

**Lemma.** For every complex function $w$ with $|w|\le1$,
$$
                       \|\mathbb E_\mu w(g)\rho(g)\|\le C e^{-cs}   \tag{2}
$$
for $C,c>0$ depending only on $\eta,\epsilon$.

We will use estimates uniform over all the elements of certain growing finite sets. Each occurrence of $o(s)$ in such an estimate denotes a common bound for the stated set.

## From large norm to a small approximate group

Suppose along a sequence $s\to\infty$ that the left side in (2) is $\exp(-o(s))$. Apply the argument through (4) of [the simple group estimate](simple-powers.md). This part uses only Schur orthogonality for $\rho$, the bound $\log|G|=O(s)$, [Tao's theorem 5.4](https://arxiv.org/abs/math/0601431v3) and invariance of the tests under translations on either side. The third type is invariant since the quotients are abelian. To recall the deduction, the singular vector gives nested large coefficient sets with a pair of successive sets of size ratio $\exp(o(s))$. The approximate group theorem captures a fraction $\exp(-o(s))$ of the former set in a translate of $H$. Intersecting two random translates inside the latter set puts mass at least $\exp(-o(s))$ of the difference law on a translate of $H^2$. Condition and translate back. The Schur bound in that proof now uses the actual dimension $\prod_t\dim\rho_t$.

Thus $H$ is symmetric, contains the identity, and $H^2$ is covered by $K=\exp(o(s))$ left translates of $H$. We have
$$
      |H|\le \exp(o(s))\prod_t\frac{|G_t|}{\dim\rho_t},\qquad
      \Pr_\xi(\text{all tests pass})\le\exp(o(s)-\eta m)             \tag{3}
$$
for a law $\xi$ on $H^2$, on the specified coordinates. Take $R_s\to\infty$ with $R_s\log K=o(s)$. Every projection $A$ of $H^2$ satisfies
$$
                   |A^j|\le \exp(o(s))|A|\qquad(1\le j\le R_s),
$$
by projecting the cover of $H^{2j}$ by at most $K^{2j-1}$ translates of $H$. Also $|H^{2R_s}|\le\exp(o(s))|H|$. In what follows we use only the specified coordinates. Write $a$ for the number of specified simple coordinates and $f$ for the number of specified affine ones.

## The affine projection

Let $A$ denote the projection onto the $f$ affine coordinates, $V=\prod V_t$ the translation group there, and $\Sigma$ the projection of $A$ onto $\prod C_{\ell_t}$. Put $B=A^4\cap V$. We claim
$$
                        |A|\ge |V|\exp(\eta f-o(s)).                 \tag{4}
$$
Projection of $\xi$ and the tests on individual quotient values give $|\Sigma|\ge\exp(\eta f-o(s))$. For each sign vector choose one representative in $A$. Each fibre of $A$ has size at most $|B|$ by taking differences with its representative. Conversely multiplying $A^j\cap V$ by each representative gives disjoint sets inside $A^{j+1}$. Thus for every fixed $j$
$$
                |\Sigma|\,|A^j\cap V|\le\exp(o(s))|A|
                         \le\exp(o(s))|\Sigma|\,|B|.
$$
In particular $|B+B|\le\exp(o(s))|B|$. For each $\sigma\in\Sigma$ let $D_\sigma$ be its action on $V$. Conjugate by its representative to see that $B+D_\sigma B\subset A^{10}\cap V$.

Use [Gowers, Green, Manners and Tao, Theorem 1.1](https://arxiv.org/abs/2404.02244v2) on $B$, of ambient torsion dividing $30$. We have a subgroup $W=\prod_p W_p\le V$ with $|W|\le |B|$, covering $B$ by $\exp(o(s))$ cosets. Here $p=2,3,5$ indexes the additive prime components, so that a letter in $\mathbb F_4$ contributes two binary dimensions. A coset contains a fraction at least $\exp(-o(s))$ of $|W|$ in $B$. Restrict the sum map $(x,y)\mapsto x+D_\sigma y$ on $W^2$ to the square of that translated intersection. The fibres of the full map have equal size, and the restricted image has size at most $|B+D_\sigma B|$. It follows that
$$
                \dim(W_p+D_\sigma W_p)-\dim W_p=o(s)              \tag{5}
$$
for every $p,\sigma$. We show that $W$ has codimension $o(s)$ in $V$.


### Diagonal actions over a splitting field

Fix a prime component. For $p=3,5$ use its usual coordinates. For $p=2$ extend scalars to $\mathbb F_4$. On each binary plane labelled by $z\in\mathbb F_4$, use $z,z^2$ as the two linear forms after extension. Indeed these $\mathbb F_2$-linear functions are independent over $\mathbb F_4$ as functions on that plane, and their extended forms diagonalize multiplication by $\omega$ with eigenvalues $\omega,\omega^2$. In all cases a coordinate of the diagonalized action will be called a position. It remembers its original affine factor. Each factor used here has one or two positions, and in the two-position case a single position determines the whole letter for points in the original prime space.

Write $d$ for the number of positions, $k$ for the dimension of $W_p$ and $\mathbb K$ for the chosen field. After extending scalars if necessary and permuting positions, the subspace has row parametrization $(x,xM)$ for a $k$ by $d-k$ matrix $M$ over $\mathbb K$. For $\sigma\in\Sigma$ let $v$ be the word of eigenvalues. Write $P_v$ for a diagonal matrix with diagonal $v$, and $v_1,v_2$ for the corresponding first and second parts. Equation (5) gives
$$
                       \operatorname{rank}(P_{v_1}M-MP_{v_2})=o(s) .         \tag{6}
$$
This follows by applying $(x,y)\mapsto y-xM$ to the transformed subspace. The same relation holds on replacing $v$ by the binary mask $b=1_{\{v=z\}}$ for any $z\in\mathbb K$. Indeed the indicator is a fixed polynomial on the field. For each power, telescope the difference in (6) and use subadditivity of rank.

Suppose $\operatorname{rank}M\ge c_0s$ on a subsequence. Select that many independent rows. The eigenvalue words on these positions have at least $\exp(\eta c_0s/2-o(s))$ possible values. They specify the quotient on at least $c_0s/2$ distinct factors by faithfulness of each position, so this follows from (3). Since the masks for the finitely many $z$ specify the word, some $z$ gives exponentially many binary masks on the selected rows. Thus on a subset $I$ of $m=\Omega(s)$ selected rows these masks take **all** $2^m$ values. For completeness, on $u$ binary positions a family realizing all patterns on no set larger than $h$ has size at most $\sum_{j\le h}\binom uj$. Split at the last position. The union of the two projections has the same restriction on realized sets, and their intersection has the bound $h-1$. Induct using Pascal's identity, starting with the empty family for $h<0$. The sum is $\exp(o(s))$ when $u=O(s)$ and $h=o(s)$, proving the assertion.

Take $m$ columns $J$ in the second part so that $T=M_{I,J}$ is invertible. For each binary word $x$ on $I$ pick a mask with that restriction and let $F(x)$ be its value on $J$. Then
$$
                \operatorname{rank}(T^{-1}P_xT-P_{F(x)})=o(m)                \tag{7}
$$
uniformly in $x$. In any characteristic XOR on binary diagonal matrices is $P+Q-2PQ$. The products of two approximations in (7) differ from the product of their targets in rank at most the sum of the two rank errors. Thus $F$ preserves XOR up to uniform Hamming error $o(m)$. It also preserves weight up to $o(m)$ by (7).

We give the binary stability step to make explicit its independence from $\mathbb K$. For each output bit $g$ of $F$ use $h(x)=(-1)^{g(x)}$ on the binary cube. The mean of $h(x)h(y)h(x+y)$ for independent uniform inputs is $\sum_u\widehat h(u)^3\le\max_u\widehat h(u)$. Hence the least disagreement probability with a linear bit is at most the failure probability of the additivity test. Summing gives a binary linear map $L$ at mean distance $o(m)$ from $F$. Comparing at $x,y,x+y$ and averaging over $y$ makes the distance uniform. Thus $L$ preserves all weights up to $o(m)$. A uniform input shows that only $o(m)$ outputs of $L$ are zero. With independent input bits of mean $1/4$, a sum of $w$ distinct bits has mean $(1-2^{-w})/2$, so only $o(m)$ outputs use two or more inputs. Testing the indicator of the inputs absent from all single-bit outputs now shows there are only $o(m)$ of those inputs. Therefore one permutation $\pi$ of positions from $I$ to $J$ approximates $F$ to uniform error $o(m)$.

By (7), this **same** permutation gives $\operatorname{rank}(T^{-1}P_x T-P_{\pi x})=o(m)$ for every binary $x$. Apply this to all masks of every eigenvalue word and compare with (6) restricted to $I,J$. It follows that for each word $v$ the equality $v_J=\pi v_I$ holds except at $o(m)$ positions, uniformly over $\sigma\in\Sigma$.

Each compared pair imposes an allowed test. For two different affine factors it relates their quotients by an automorphism, since their eigenvalues in this prime component are faithful characters of the same cyclic group. For two positions of the same factor the equality requires the quotient to be zero, since the two eigenvalues are $\omega^j,\omega^{2j}$ with $\omega$ of order three. Every factor appears in at most two of the pairs. Greedy selection therefore gives at least $m/4$ tests on disjoint factors. Their failure count is always $o(m)$, whereas the union bound over the $\exp(o(m))$ choices for a set of $o(m)$ exceptions and (3) give probability tending to zero. This proves $\operatorname{rank}M=o(s)$.


### The remaining positions

The last $d-k$ positions of the projection of $B$ have at most $\exp(o(s))|\mathbb K|^{\operatorname{rank}M}=\exp(o(s))$ patterns, by the coset cover. Suppose $d-k=\Omega(s)$ along a subsequence and let $U$ be the set of affine factors represented there. Then $|U|\ge(d-k)/2$. Some $a\in A$ has nonidentity quotient on $\Omega(s)$ of $U$. Otherwise the projection of $\xi$ would satisfy the zero quotient tests on all but $o(s)$ of $U$ with probability one, contradicting (3) by a union bound.

For such a fixed $a$, every $a^{-1}b^{-1}ab$ with $b\in A$ belongs to $B$. Therefore on those $\Omega(s)$ factors there are just $\exp(o(s))$ possible lists of the commutators projected to the given prime component. For the letter in $\mathbb F_4$, knowing one of the two positions suffices here. On any such factor project the affine group to the semidirect product of this prime component by its quotient. Fixing the commutator with the projected $a$ restricts the projected $b$ to a coset of the centralizer of the projected $a$, if there is any solution. Indeed it fixes $b^{-1}ab$ in this group. That centralizer is proper since a nonidentity quotient acts nontrivially on translations. A right coset is a left coset of a conjugate, and pulling back preserves properness by surjectivity. The list therefore has probability $\exp(-\Omega(s))$ by (3), a contradiction after summing over the possible lists. This proves $d-k=o(s)$ at each prime, whence $|B|\ge |W|\ge |V|\exp(-o(s))$. The bound for $|\Sigma|$ and the disjoint translates of $B$ now prove (4).

## Separating the simple factors

We need to add the simple factors to (4) without paying for correlations with the affine factors. The following consequence of the [mask construction in the simple group estimate](simple-powers.md) is useful. For any fixed $\tau>0$ the projections of words in $H^2$ of length $o(R_s)$ onto the $a$ simple coordinates attain at least
$$
                          60^a\exp(-\tau s-o(s))                    \tag{8}
$$
values, even using only words projecting to the identity on **all** affine factors.

Here are the details. Pass to a subsequence with a limit for $a/s$. If it is zero, use the identity. Otherwise $a=\Omega(s)$, so all $o(s)$ losses are also $o(a)$. Use the construction after (4) in the simple group estimate with the law projected onto these $a$ coordinates, all of which are tested. Slowly many independent samples generate at each of $a-o(s)$ coordinates. Project onto these and twist by automorphisms, so that all constants are available at word length $L=o(R_s)$. This uses the subdirect product description in that proof. The two-coordinate tests survive the twists. In its notation take $B_t$ for binary masks in words of length $t$, and use the scale $C_0L\le t\le\sqrt{LR_s}$ with $|B_{C_0^2 t}|\le\exp(o(s))|B_t|$. The argument from (6) through the binary subspace and stability steps there gives $|B_t|\ge 2^{a-o(s)}$. Those steps use the tests, the bounded range of mask operations and this scale inequality. The upper bound from Schur orthogonality in that proof is used only in its final contradiction and is unnecessary for this lower bound.

To convert masks to group letters, take a fixed $p$ so large that $\lceil 2^p/60\rceil\le e^\tau 2^p/60$. Each function from $p$ mask letters to $A_5$ is a group word with constants, and can be extended to a function on $A_5^p$. Choose the fibres on mask inputs to be as equal as possible. By the multiplicity bound $\lceil 2^p/60\rceil^{a-o(s)}$ the outputs satisfy (8).

We can choose the word for this function to be a product of commutators of commutators. Indeed the group of functions generated by projections and constants is the full direct product of copies of $A_5$ as proved in the simple group estimate, hence equals its second derived subgroup. The subgroup generated by all $[[x,y],[z,w]]$ is normal and in the quotient the commutators commute, which proves the asserted word form. Use this representation of the function on the **last** conversion of masks to group letters. Its length for fixed $p$ is bounded independently of $s$. Lift the mask words and the words for constants back to the full product. Every affine factor has abelian derived subgroup, so this last operation kills each such factor. The total length is still $O_p(t+L)=o(R_s)$. This proves (8).

Finally multiply these words by one word of length one in $H^2$ for each attained affine projection in (4). The products for distinct affine projections are disjoint, and within one projection the simple patterns stay distinct. Consequently
$$
               |H|\ge 60^a |V|\exp(\eta f-\tau s-o(s)).
$$
The upper bound in (3) is at most
$$
                 60^a 2^{-a}|V|\exp(\epsilon s\log 60+o(s)),
$$
since the specified affine dimensions are $\ell_t$ and an unspecified factor has order at most $60$. As $a+f\ge(1-\epsilon)s$, this contradicts (1) on choosing $\tau$ sufficiently small. The sequential contradiction proves (2), allowing the constant $C$ for bounded $s$.


## An operator on the row set

Let rows $i$ have a law of full support on a finite set and at each $t$ a label in an alphabet of size at most $b$, for fixed $b$. Suppose the law satisfies
$$
      \Pr(\text{all tests pass})\le e^{-\nu m}                       \tag{9}
$$
for fixed $\nu>0$ and all lists of $m$ proper tests with disjoint label coordinates. Proper means failing somewhere on the rows. A test requires membership of a subset of one alphabet, or equality of two functions of two different individual labels.

Let $R_t(i,j)\in G_t$ depend only on the two labels at $t$. Suppose $R_t(i,i)=R_t(o,i)=1$ for some base row $o$ and all $i$, and $R_t(j,i)=R_t(i,j)^{-1}$. On each coordinate the values generate $G_t$. Exclude links of the following two kinds.

* Two simple tables agree on all pairs of rows up to a single automorphism of $A_5$.
* The quotient tables of two affine factors with the same $\ell$ agree on all pairs of rows up to an automorphism of $C_\ell$.

Then for $w(j,i)=\overline{w(i,j)}$ of modulus at most one the self-adjoint operator
$$
           K v(i)=\mathbb E_j w(i,j)\left(\bigotimes_t
                             \rho_t(R_t(i,j))\right)v(j)
$$
has norm at most $C'e^{-c's}$ on $L^2$ of the row law with these vector values. Constants depend only on $b,\nu$.

To prove this choose a sufficiently large fixed integer $L$ and put $\epsilon=\exp(-\nu L/2)$ and $\eta=\nu/L$. Then (1) holds. Take $L+1$ independent anchor rows $a_0,\ldots,a_L$. A coordinate is good if the anchors visit every occurring label there. With $m=\lceil\epsilon s\rceil$ the probability of at least $m$ failures is at most
$$
                \binom{s}{m} b^m \exp(-\nu m(L+1))
               \le (eb\epsilon^{-1}\exp(-\nu(L+1)))^m.
$$
This uses the unary tests of avoiding prescribed missing labels at each anchor. Taking $L$ large makes this exponentially small in $s$. Retaining the dependence of the binomial coefficient on $\epsilon$ allows $\eta$ to be much larger than $\epsilon$ in (1).

In $K^{2L}$ condition on the even rows being these anchors. The odd rows $j_h$ are independent and the group element has law that of the ordered product
$$
             \prod_{h=1}^L r_h(j_h),\qquad
             r_h(j)=R(a_{h-1},j)R(a_h,j)^{-1}.
$$
For each group test on good coordinates the supporting subgroup misses some value of some $r_h$. For a single coordinate this follows by telescoping the ratios to an anchor with the base label and using generation. For the other two tests apply the two-coordinate argument around (7) of [the simple crossing proof](simple-crossings.md) to the simple tables or to their cyclic counterparts. It uses only group cancellation, inversion of entries under reversal, coverage of individual labels, and normalization. If all ratios were linked by the automorphism, the tables themselves would be linked.

Take the last such step for each test. At least a fraction $1/L$ of any list has a common chosen step. Condition on all other odd rows. Later factors lie in the relevant subgroup, and earlier factors change its left coset. The condition on the remaining row is proper since the possible values include the identity and a value outside the subgroup. For the third test this condition is equality of two functions on distinct labels by taking the cyclic quotient. Thus (9) gives the required group tests with rate $\eta$. Use (2) with the conditional mean of the product of scalar weights given the group element as weight. As in the simple crossing proof, for the exceptional anchors use the trivial bound and Cauchy–Schwarz against the norms of the two test vectors at the independent endpoints. We obtain exponential decay for $\|K^{2L}\|$, and self-adjointness gives the assertion.

