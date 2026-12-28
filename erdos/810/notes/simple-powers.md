# A Fourier estimate in powers of a finite simple group

28 December 2026. A lemma for [permutations of words](simple-crossings.md) in problem 810.

## What has to be tested

Let $G$ be a fixed nonabelian finite simple group. On a vector $g\in G^s$ consider tests of two kinds.

* One coordinate $g_i$ belongs to a specified left coset of a proper subgroup of $G$.
* Two distinct coordinates satisfy $g_i=b\phi(g_j)$ for some fixed $b\in G$ and $\phi\in\operatorname{Aut}(G)$.

Tests are disjoint if they involve disjoint sets of coordinates. Let $\mu$ be a probability measure on $G^s$. Suppose, for a fixed $\eta>0$, that every list of $m$ disjoint tests has probability at most $e^{-\eta m}$ of passing all its tests. In particular any law satisfying $\mu(xH)\le [G^s:H]^{-\eta}$ for every subgroup $H$ and every left coset has the stated property, with $\eta$ replaced by $\eta\log 2$ if necessary.

**Theorem.** For nontrivial irreducible unitary representations $\rho_i$ of $G$, put $\rho(g)=\bigotimes_{i=1}^s\rho_i(g_i)$. For any complex weights $|w(g)|\le1$ there are $C,c>0$ depending only on $G,\eta$ such that
$$
              \left\|\mathbb E_\mu w(g)\rho(g)\right\|_{\rm op}\le Ce^{-cs}.
                                                                    \tag{1}
$$

It is enough to impose the tests entirely inside a specified set of at least $(1-\epsilon)s$ coordinates, where $\epsilon=1/(4\log_2 |G|)$. Outside that set the coordinates may have arbitrary dependence on those inside it. The result also holds as a sequential assertion if the test probabilities are bounded by $e^{o(s)-\eta m}$ uniformly in the lists. In that case the conclusion is exponential decay along the sequence. To prove all these statements it suffices to rule out a sequence $s\to\infty$ with these latter test bounds and with the norm at least $e^{-o(s)}$.

We use the polynomial Balog–Szemerédi–Gowers theorem for groups in [Tao, *Product set estimates for non-commutative groups*, Theorem 5.4](https://arxiv.org/abs/math/0601431) and the [polynomial Freiman–Ruzsa theorem in characteristic two of Gowers, Green, Manners and Tao, Theorem 1.2](https://arxiv.org/abs/2311.05762). The two results are used for different groups.

## An approximate subgroup seen by the measure

Write $T=\mathbb E_\mu w(g)\rho(g)$, let $\lambda=\|T\|\ge e^{-o(s)}$, and take a unit eigenvector $v$ for the top eigenvalue $\lambda^2$ of $T^*T$. Write $\nu$ for the law of $g^{-1}g'$ with $g,g'$ independent of law $\mu$. It also satisfies the test bounds, by fixing $g$ and translating the tests. With $f(x)=\langle v,\rho(x)v\rangle$, we have
$$
         \mathbb E_{h\sim\nu} |f(xh)|\ge\lambda^2 |f(x)|,
  \qquad \mathbb E_{x\ {\rm uniform}} |f(x)|^2=(\dim\rho)^{-1}\le2^{-s}.
                                                                    \tag{2}
$$
For the inequality expand $\langle v,\rho(x)T^*Tv\rangle$ and use the triangle inequality. The second assertion follows by Schur orthogonality for a direct product. A nonabelian simple group has no nontrivial one-dimensional representations.

Let $\alpha_0=\lambda^2/2$, $\alpha_{j+1}=\alpha_j^2/2$ and $S_j=\{x:|f(x)|\ge\alpha_j\}$. For independent uniform $x,y$ in $S_j$,
$$
                     \Pr(x^{-1}y\in S_{j+1})\ge \alpha_j^2/2.
$$
Indeed, adjust the phases of $\rho(x)v$ to make their inner products with $v$ nonnegative. The squared norm of the mean of the adjusted unit vectors is at least $\alpha_j^2$ and at most $\mathbb E|f(x^{-1}y)|$. Also for every $x\in S_j$,
$$
                     \Pr_{h\sim\nu}(xh\in S_{j+1})\ge \alpha_j^2/2,
$$
by (2), since $\lambda^2\alpha_j\ge\alpha_j^2$ and $|f|\le1$.

Choose $l\to\infty$ so slowly that $\alpha_l=e^{-o(s)}$. Some $j<l$ has $|S_{j+1}|\le e^{o(s)}|S_j|$, since $1\in S_0$ and $|S_l|\le |G|^s$. Write $S=S_j$ and $S'=S_{j+1}$. Apply Tao's theorem, (ii) to (iv), to $S^{-1},S$ with the pairs whose product lies in $S'$. It gives an $e^{o(s)}$-approximate group $H$ of size $e^{o(s)}|S|$ and a right translate $Hy$ meeting $S$ in at least $e^{-o(s)}|S|$ points. Conjugate the approximate group so that the translate is of the form $zH$. By Definition 3.8 there, $H$ is symmetric and $H^2$ is covered by $e^{o(s)}$ left translates of $H$. Adjoin the identity to $H$ if needed, adding the identity to the translating set. This preserves the estimates, since the only extra products are covered by the enlarged $H$ itself. In particular for every fixed $t$ we have $|H^t|\le e^{o(s)}|H|$. By (2),
$$
                        |H|\le e^{o(s)} |G|^s 2^{-s}.                \tag{3}
$$

Set $B=S\cap zH$. We have $\mathbb E_{h\sim\nu}|Bh\cap S'|\ge e^{-o(s)}|S|$. By Cauchy–Schwarz over $S'$, two independent $h,h'$ have $Bh\cap Bh'\ne\varnothing$ with probability at least $e^{-o(s)}$. Indeed their expected intersection size inside $S'$ is at least $e^{-o(s)}|S|^2/|S'|$ and is at most $|S|$ times the probability in question. Thus $hh'^{-1}\in H^2$ with at least this probability. We can fix $h'$ and then condition $\nu$ on $H^2 h'$. Translating back on the right, we obtain a probability law $\xi$ on $H^2$ with
$$
              \Pr_\xi(\text{all tests pass})\le e^{o(s)-\eta m}.    \tag{4}
$$
Right translations preserve the class of tests, using conjugation for a subgroup and absorbing inner automorphisms in $\phi$.

We now show that (3) and (4) are incompatible. This step uses the simplicity of $G$.

## Making constants and Boolean masks

We recall a fact about direct products. A subgroup of $G^r$ surjecting to each coordinate is a product of copies of $G$ on a partition of the coordinates, up to applying an automorphism separately at each coordinate. To see this, induct on $r$, projecting away the last coordinate. The kernel, contained in the last $G$, is normal in that $G$ and hence either full or trivial. In the latter case the last coordinate is given by a surjective homomorphism from a direct product of copies of $G$ to $G$. Its factor images commute and are normal, so exactly one image is full and the map on that factor is an automorphism.

It follows that any function $F:G^m\to G$ with $m$ fixed is given by a group word in $m$ variables and constants from $G$. Apply the preceding fact to the group of functions generated by the projections and the constants, in the product indexed by $G^m$. No two different inputs are linked by an automorphism on this subgroup. The constants would force the automorphism to be the identity and the projections would then distinguish the two inputs. The word lengths needed for fixed $m,G$ are bounded.

Take $l_s\to\infty$ sufficiently slowly. Among $l_s$ independent samples from $\xi$ we may find a tuple generating $G$ in each of $d\ge(1-\epsilon)s-o(s)$ tested coordinates. For any fixed $\tau>0$, the probability of failing in at least $\tau s$ tested coordinates is at most
$$
           2^s M^s \big(e^{o(s)-\eta\tau s}\big)^{l_s},
$$
where $M$ is the number of proper subgroups of $G$. Choose the coordinates and the proper subgroups containing all their respective samples, then use (4). This probability tends to zero, which gives the claim by a diagonal choice of the tolerated fraction of failures.

Project to the $d$ successful coordinates and twist them by automorphisms so that the subgroup generated by the samples contains every constant vector. Write $A$ for the resulting projection of $H^2$, and $\xi'$ for the image of $\xi$. Tests on these coordinates pull back to tests on the original coordinates. The word lengths in the samples needed to make the constants in the projected product are bounded in terms of $l_s,G$ only. Indeed there are at most $|G|^{l_s}$ distinct coordinate patterns in the twisted samples. A group generated by these vectors has size at most $|G|^{|G|^{l_s}}$. Let $L$ be this bound.

By taking $l_s$ sufficiently slow we can arrange a sequence $R_s$ with $R_s/L\to\infty$ and
$$
           |A^r|\le e^{o(s)}|G|^s 2^{-s}\qquad(1\le r\le R_s).        \tag{5}
$$
In detail, if $K_s=e^{o(s)}$ is the covering constant of $H^2$ by translates of $H$, then $|A^r|\le K_s^{2r-1}|H|$. First let $R_s\to\infty$ with $R_s\log K_s=o(s)$, then choose $l_s\to\infty$ with $L=o(R_s)$.

Fix any $u\ne1$ in $G$. For positive integers $t$ define a set of masks
$$
                  B_t=\{b\in\mathbb F_2^d:u^b\in A^t\},
$$
where powers are taken separately in each coordinate. The sets are nested. The word property, with each constant costing at most $L$ factors, gives an integer $C_0\ge2$ depending only on $G$ with the following properties.

* For every $a\in A$ and $g\in G$ the indicator vector $1_{a=g}$ lies in $B_{C_0 L}$.
* For $t\ge L$, if $b,c\in B_t$ then $b+c$ and $bc$ both lie in $B_{C_0 t}$, where $bc$ is coordinatewise multiplication over $\mathbb F_2$.

For example, on $\{1,u\}^2$ specify the truth table of each operation and extend it arbitrarily to $G^2$. No assumption about the order of $u$ is needed. By the bound $|B_t|\le2^d$ there is some $t\ge C_0 L$ with $t=o(R_s)$ and
$$
                         |B_{C_0^2 t}|\le e^{o(s)}|B_t|.             \tag{6}
$$
Indeed use geometrically increasing $t$ up to $\sqrt{L R_s}$ and pigeonhole the logarithmic increments. Write $B=B_t$. It contains zero, and $|B+B|$ and $|B+bB|$ for each $b\in B$ are at most $e^{o(s)}|B|$.

We next show $|B|=2^{d-o(s)}$. This is where the two-coordinate tests enter.


## Almost invariant binary subspaces

By the polynomial Freiman–Ruzsa theorem in characteristic two, $B$ is covered by $e^{o(s)}$ cosets of a subspace $V$ of size at most $|B|$. In particular $|V|=e^{o(s)}|B|$. Some coset contains a subset of $B$ of size $e^{-o(s)}|V|$. After translation let this subset be $D\subset V$. For each $b\in B$ write $P_b$ for the diagonal binary matrix with diagonal $b$. We have
$$
                  \dim(V+P_b V)-\dim V=o(s)                        \tag{7}
$$
uniformly in $b$. In fact $|D+P_b D|=|D+bD|\le |B+bB|\le e^{o(s)}|V|$. The map $(x,y)\mapsto x+P_b y$ on $V^2$ has fibres of size $|V|^2/|V+P_b V|$ over its image. Restricting to $D^2$ gives the lower bound $e^{-o(s)}|V+P_b V|$.

Put $k=\dim V$. After a coordinate permutation, write
$$
                        V=\{(x,xM):x\in\mathbb F_2^k\}
$$
with row vectors and a $k$ by $d-k$ matrix $M$. For $b=(b_1,b_2)$, (7) reads
$$
                     \operatorname{rank}(P_{b_1}M+MP_{b_2})=o(s).   \tag{8}
$$
Indeed the map $(x,y)\mapsto y+xM$ has kernel $V$. By subadditivity of rank (8) holds also for $b$ in $B+B$, hence in $D+D$.

Let $m=\operatorname{rank}M$. Suppose on a subsequence $m\ge c_0s$ for some $c_0>0$. Take an invertible submatrix $T=M_{I,J}$ of size $m$. In what follows $b_I$ denotes the restrictions of $b$ to these first-part coordinates and $b_J$ to the corresponding second-part coordinates. We have
$$
             \operatorname{rank}(T^{-1}P_{b_I}T+P_{b_J})=o(m)
                    \quad(b\in B\ \text{or}\ b\in D+D).             \tag{9}
$$

Every $x\in\mathbb F_2^m$ is within Hamming distance $o(m)$ of some $b_I$ with $b\in D+D$, uniformly in $x$. To see this, the projection of $D$ onto $I$ has size at least $2^{m-o(m)}$ since the projection on $V$ is onto with equal fibres. The distance from a uniform point to this projected set is a function changing by at most one per bit. By the bounded differences inequality, its mean is $o(m)$, since it is zero with probability $e^{-o(m)}$. A uniform point and its translate by $x$ therefore have sum of expected distances $o(m)$. Take a realization with sum at most this expectation and add the two nearby projected points.

Consequently there is a function $F:\mathbb F_2^m\to\mathbb F_2^m$ such that
$$
         \max_x\operatorname{rank}(T^{-1}P_xT+P_{F(x)})=o(m).        \tag{10}
$$
Replacing a diagonal by one at Hamming distance $a$ costs rank at most $a$. We give the short stability argument showing that $F$ agrees with a coordinate permutation up to a uniform Hamming error $o(m)$.

By subadditivity applied to (10) at $x,y,x+y$,
$$
            \max_{x,y}|F(x)+F(y)+F(x+y)|=o(m),
            \qquad \max_x\big||F(x)|-|x|\big|=o(m),                 \tag{11}
$$
where bars on binary vectors mean Hamming weight. The second assertion follows by taking ranks on each side of the approximation. For a bit $f$ of $F$, let $\epsilon_f$ be the probability of failing additivity on a uniform pair $x,y$. For $\chi=(-1)^f$ we have
$$
         1-2\epsilon_f=\sum_a\widehat\chi(a)^3
                           \le\max_a\widehat\chi(a)
$$
by Fourier expansion and Parseval. Thus $f$ differs from a linear bit with probability at most $\epsilon_f$. Summing over the coordinates gives a linear map $L_0$ with $\mathbb E_x |F(x)+L_0(x)|=o(m)$. The same bound holds uniformly, by applying the first part of (11) at fixed $x$ and uniform $y$ and using linearity at $y,x+y$.

Write the output bits of $L_0$ as sums of $w_j$ input bits. Since $L_0$ preserves weight up to a uniform $o(m)$ error, testing uniform input shows that only $o(m)$ of the $w_j$ are zero. On independent bits of probability $1/4$, the mean of bit $j$ is $(1-2^{-w_j})/2$, at least $3/8$ when $w_j\ge2$ and $1/4$ when $w_j=1$. Thus only $o(m)$ bits have $w_j\ge2$. Test the indicator of the inputs unused by all weight-one outputs. Its image has weight $o(m)$, so there are only $o(m)$ such inputs. Keep one weight-one output per used input, then complete arbitrarily to a coordinate permutation $\pi$. We have proved
$$
                          \max_x|F(x)+\pi x|=o(m).
$$

Combining (9) and (10), $|b_J+\pi b_I|=o(m)$ for **every** $b\in B$, with the same permutation. Apply this to all masks $1_{a=g}$ as $g$ ranges over the fixed group. Every $a\in A$ then satisfies $m-o(m)$ of the same $m$ disjoint tests of equality between paired coordinates in $I,J$. Summing (4) over the $e^{o(m)}$ possible exception sets gives probability $o(1)$ under $\xi'$, a contradiction.

We conclude $\operatorname{rank}M=o(s)$. It follows that the projection of $B$ onto the last $d-k$ coordinates has size $e^{o(s)}$, by projecting the coset cover. The same holds for $A$, since each vector is specified by its $|G|$ masks. But any particular projection of $A$ to these coordinates has probability at most $e^{o(s)-\eta(d-k)}$ under $\xi'$, by the singleton tests using the trivial subgroup. Hence $d-k=o(s)$. This proves $|B|=2^{d-o(s)}$.

## Contradiction by encoding the group

Fix $p$ so large that there is a map $F_0:\{0,1\}^p\to G$ with every fibre of size at most $2^p |G|^{-1}2^{1/3}$. Use fibres of the two integer sizes nearest to $2^p/|G|$. On $p$ masks in $B$ apply this map coordinate by coordinate. Every output lies in $A^{C_p t}$ for a fixed $C_p$, by the word property and $t\ge L$. The number of outputs is at least
$$
          \frac{|B|^p}{(2^p |G|^{-1}2^{1/3})^d}
                            = |G|^d 2^{-d/3-o(s)}
                            \ge |G|^s 2^{-7s/12-o(s)},
$$
because $(s-d)\log_2|G|\le s/4+o(s)$. Since $C_p t\le R_s$ for large $s$, this contradicts (5) and proves (1).

The use of a simple group was specific. It supplied all the word functions with constants. In an abelian group, constraints involving many coordinates can be invisible to all the tests above, and a character trivial on the resulting subgroup gives norm one.

