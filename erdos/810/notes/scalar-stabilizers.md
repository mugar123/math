# Two bounds for scalars of small additive growth

28 December 2026. Auxiliary facts for lists of affine maps with no prescribed ordering of their slopes. Throughout, $p$ tends to infinity through primes and all doubling constants are fixed. We use $O(1)$ for bounds independent of $p$.

Given a nonempty set $X$ in a vector space over $\mathbb F_p$, define
$$
          G_C(X)=\{\lambda\in\mathbb F_p:|X+\lambda X|\le C|X|\}.
$$
Assume $|X+X|\le K|X|$. We will use the following elementary rules of additive combinatorics.

* All fixed iterated sums and differences of $X$ have size $O(|X|)$, by the Plünnecke–Ruzsa inequalities. All uses of this fact below are with fixed numbers of summands.
* The scalars obtained from $G_C(X)$ and $1$ by a bounded number of field operations, with division only by nonzero scalars, belong to $G_{C'}(X)$ for a fixed $C'$. For multiplication use
  $$
           |X+\lambda\mu X|\le |X-\lambda X|\ |\lambda X+\lambda\mu X|/|X|
  $$
  for $\lambda\ne0$, by the Ruzsa triangle inequality. The minus version of a small sum follows by the same inequality using $-X$ as intermediate set and small doubling. Inversion follows by scaling. To add or subtract, each $\lambda X$ can be covered by at most $C$ translates of $X-X$, by taking a maximal disjoint family of translates of $X$ by elements of $\lambda X$. Apply the first rule to $X+\lambda X\pm\mu X$.

References for these rules and the Balog–Szemerédi–Gowers theorem used in the applications are Tao and Vu, *Additive Combinatorics*, Chapters 2 and 6.

## A proper scale on the line

**Lemma 1.** Suppose $X\subset\mathbb F_p$ and $N=|X|\to\infty$ with $N=o(p)$. Then $|G_C(X)|=o(N)$.

For any fixed $C'$ each $\lambda\in G_{C'}(X)$ gives at least $N^3/C'$ solutions of $x+\lambda y=x'+\lambda y'$ in $X^4$, by Cauchy–Schwarz. Only $N^2$ of these have $y=y'$. Every remaining quadruple determines its scalar. Thus $|G_{C'}(X)|\le 2C'N$ for large $N$.

Suppose $D=G_C(X)$ has size at least $cN$ along a subsequence. Let $R=(D-D)/(D-D)$, omitting zero denominators. By the rules above $R$ has size $O(N)$, so it is a proper subset of the prime field. There exists $s\in R$ with $s+1\notin R$, since addition by one is transitive. The map $(x,y)\mapsto x+(s+1)y$ is injective on $D^2$. But its image lies in $G_{C''}(X)$ for some fixed $C''$ and hence has only $O(N)$ elements. This contradiction proves the lemma.

## The scale of a line inside a plane

**Lemma 2.** Suppose $X\subset\mathbb F_p^2$, $c p\le |X|\le C_0p$ with $c>0$, and each affine line meets $X$ in $o(p)$ points uniformly. Then $|G_C(X)|=O(1)$.

Suppose to the contrary that $|G_C(X)|$ tends to infinity on a sequence. Use [Green and Ruzsa's Freiman theorem](https://arxiv.org/abs/math/0505198) and [Tao and Vu, Corollary 1.18](https://arxiv.org/abs/math/0701005v2). After translation and passage to a subsequence we can take $X\subset P$ with $P$ a symmetric coset progression of bounded rank and size $O(|X|)$, proper after every fixed dilation for all sufficiently large indices. Translation leaves $G_C(X)$ unchanged.

Here is the detail about subsequences. The first theorem gives a covering progression of bounded rank and size $O(|X|)$, which can be symmetrized with a bounded factor. Among all subsequences and all such progressions choose the smallest possible rank $d$. If properness after a fixed positive integer dilation fails infinitely often, pass to those indices and apply Corollary 1.18 with that dilation as the fixed parameter $t$. It gives a covering progression of size still $O(|X|)$ and lower rank, since the larger dilation in its last assertion is also improper. A rank zero progression is already proper. This proves the claimed choice. In particular any fixed bounds depending on the size ratio and rank can now be used in properness tests without circularity.

The subgroup of $P$ must be zero, since otherwise $P$ of size $O(p)$ is a union of boundedly many parallel lines. Write
$$
                       P=\sum_{j=1}^d[-L_j,L_j]v_j
$$
with integer intervals. Let $L$ be the longest length parameter, tending to infinity, and $v$ its step. Write $jP$ for the $j$-fold sum for a positive integer $j$. For any $\lambda\in G_C(X)$ the covering argument above covers $\lambda X$ by at most $C$ translates of $X-X$. It covers $P$ by $O(1)$ translates of $X-X$ since $P+X\subset 2P$ has size $O(|X|)$. Combining them,
$$
                       \lambda P\ \subseteq\ T_\lambda+4P,\qquad
                       |T_\lambda|\le B
$$
for a fixed integer $B$. In particular the points $\lambda n v$ for $n$ in a subset $I\subset [0,L]$ of at least $(L+1)/B$ integers belong to the same translate of $4P$.

Set $M=\max I-\min I$, so $M\gg L$. We claim that every multiple of some $b$ with $1\le b\le 2B$ in $[0,M]$ is a sum of at most $m=O_B(1)$ members of $I-I$. In $\mathbb Z/M\mathbb Z$ the image of $I-I$ has size at least $M/(2B)$ and generates a subgroup of index $b\le2B$. Its Cayley graph on that subgroup has bounded diameter. Along a shortest path the balls of radius one at every third vertex are disjoint, and each contains at least $M/(2B)$ points. Thus every multiple of $b$ in the interval has the required representation modulo $M$. Lift back to integers by adding a bounded number of terms $\pm M\in I-I$. This proves the claim.

The vectors $\lambda j b v$ for $0\le j\le M/b$ therefore belong to $8mP$. By properness of $24mP$, consecutive coordinate vectors in the progression differ by the coordinate vector of $\lambda b v$. This last vector has all coordinates $O_B(1)$ since $(M/b)$ times it lies in the box of side parameters $8m L_j\le8m L$. There are boundedly many possible vectors and boundedly many $b$. Since $v\ne0$ and $0<b<p$ for large $p$, these data determine $\lambda$. This contradiction proves Lemma 2.
