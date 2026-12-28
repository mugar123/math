# Mixing in one or two projective groups over a prime field

28 December 2026. A group estimate for [pairs of crossed cells](projective-swaps.md). Here the successive factors are independent. Compare the [operator for paths with common endpoints](projective-operator.md), where the factors share indices.

Let $p$ run through growing primes, $S=\operatorname{PSL}_2(p)$ and $G=S$ or $S\times S$. Let $\nu$ be a symmetric probability measure on $G$. Assume

* the largest atom on each factor is $O(1/p)$,
* the largest mass of a coset of a proper subgroup of $G$ is $o(1)$.

**Lemma.** On any unitary representation of $G$ the operator $\mathbb E_{g\sim\nu}\rho(g)$ has norm $o(1)$ on the orthogonal complement of the invariants, uniformly over the representations.

## Discarding exceptional products

For some fixed length $l$ and some $\gamma>0$ the product law $\nu^{*l}$ has a submeasure of mass $1-o(1)$ putting at most $p^{-\gamma}$ on every coset of every proper subgroup. We give the argument, since no rate of decay in the second assumption is required.

Suppose a submeasure $\xi$ as above has already been constructed for length $k$, with a bound $p^{-\beta}$ on cosets of intersections of distinct subgroups in a conjugation-invariant family $\mathcal H$. Suppose also every member has proper normalizer in $G$. The next law comes from products $XgY$ with independent factors of laws $\xi,\nu,\xi$, respectively. Call right cosets $JX$ of members of $\mathcal H$ heavy if their $\xi$-mass is at least $t=p^{-\beta/3}$, and likewise for left cosets $YH$. Two distinct cosets of the same kind meet in a set of mass at most $p^{-\beta}$, being disjoint or a coset of an intersection. There are at most $2/t$ heavy cosets of each kind for large $p$. Indeed if there are $m$ and the mean multiplicity is $M$, then $M\ge mt$ and
$$
                     M^2\le M+m^2p^{-\beta}
                              \le M+ M^2 p^{-\beta}/t^2.
$$
Discard $X$ and $Y$ in intersections of distinct heavy cosets of their respective kinds, at cost $O(t^{-2}p^{-\beta})=o(1)$.

If $X,Y$ have heavy cosets $JX,YH$, discard also products with
$$
                   X^{-1}JX=gYH Y^{-1}g^{-1}.
$$
Given $X,Y$ this restricts $g$ to a coset of a proper normalizer whenever it is possible. It costs $o(1)$ by assumption. To bound the mass in a given coset $bH$ put $J=bHb^{-1}$. A surviving product $XgY\in bH$ must have at least one of $JX,YH$ light, by the discarded equality. The contribution with $JX$ light is at most $t$ by fixing $g,Y$ and looking at the required right coset of $X$. The contribution with $YH$ light is bounded by fixing $X,g$. This gives at most $2t\le p^{-\beta/4}$. The length is now $2k+1$. Any earlier uniform coset bounds for conjugation-invariant families persist, by conditioning on two factors before the new deletions.

Start with $\xi=\nu$ and the atom bounds on each projection. Treat one factor at a time by taking preimages of the following families in $S$.

1. For a nonscalar projective matrix $a\in\operatorname{PGL}_2(p)$ take the intersection of $S$ with the invertible part of the projective line spanned by $1,a$. These are subgroups because the two-dimensional matrix algebra is closed under multiplication and inversion of units. Distinct ones intersect trivially. They have order between $(p-1)/2$ and $p+1$ for large $p$, by considering respectively the split, irreducible or repeated-root characteristic polynomial and the index of $S$ in the projective group. They have proper normalizers by simplicity.
2. Take stabilizers of points on the rational projective line. Distinct ones intersect in a subgroup of the first family and again the normalizers are proper.

By [Dickson's list in Giudici, Theorems 2.1 and 2.2](https://arxiv.org/abs/math/0703685v1), these bounds handle all proper subgroups in either factor after decreasing the exponent. Over a prime field the remaining possibilities are bounded order groups and dihedral normalizers of tori, each of the latter covered by two cosets from the first family.

For $S\times S$, any proper subgroup surjecting to both factors is a graph $\{(x,\alpha(x))\}$ of an automorphism. Indeed the kernel in either coordinate projects to a normal subgroup in the other, so simplicity forces both kernels trivial. Graphs of distinct automorphisms intersect in a subgroup projecting into a proper subgroup of the first factor. They have proper normalizers since conjugation in the first factor alone need not preserve them. One more application of the step gives the claimed submeasure.

## Product growth and the Fourier bound

We record a consequence of [Breuillard, Green and Tao, Theorem 2.3](https://arxiv.org/abs/1005.1881v1). A $p^{o(1)}$-approximate subgroup of $S$ generating $S$ has size either $p^{o(1)}$ or $p^{3-o(1)}$, in the sense that no fixed intermediate range persists on a subsequence. One can apply the theorem in $\operatorname{SL}_2(p)$ to the full preimage, which generates the full group since it contains the centre.

For $S\times S$ let $B$ be a $p^{o(1)}$-approximate subgroup generating the full product with both projections of size $p^{3-o(1)}$. We claim $|B|\ge p^{6-o(1)}$. Each projection cubed equals $S$. To verify this, the least dimension of a nontrivial representation of $S$ is at least $(p-1)/2$, by restricting to translations and conjugating their characters by the square dilations, as in [the earlier group estimate](projective-operator.md). By Schur orthogonality the normalized convolution of two mean-zero functions has $L^2$ norm at most the product of their $L^2$ norms divided by the square root of that dimension bound. For a subset of density $\alpha=p^{-o(1)}$ this gives every triple-product value normalized count at least $\alpha^3-\alpha^{3/2}/\sqrt{(p-1)/2}>0$, by Cauchy–Schwarz against a translate of the indicator.

If $B^9$ has no nonidentity element with trivial first coordinate, lifts in $B^3$ of each first coordinate are unique and multiplication of any two agrees with the lift of the product. This makes $B$ a subset of a graph of a homomorphism, contrary to generation. Hence $B^9$ contains $(1,g)$ with $g\ne1$. Conjugate using $B^3$ to obtain every conjugate of $g$ in the second coordinate inside $B^{15}$. There are $\gg p^2$ of them since a nonidentity projective centralizer is contained in at most two cosets of a subgroup from family 1, as checked in [the earlier group estimate](projective-operator.md).

For completeness $K=\{x:(1,x)\in B^{15}\}$ is a $p^{o(1)}$-approximate subgroup of $S$. Use a cover of $B^{30}$ by $p^{o(1)}$ translates of $B$. Each translate meeting $\{1\}\times K^2$ there is, on that intersection, contained in the product of one point of the intersection with $B^2\cap(\{1\}\times S)$. This gives the required cover by translates of $K$. Since the conjugates generate $S$, the single-factor result gives $|K|=p^{3-o(1)}$. Multiplying by $B$ gives $|B^{16}|\ge p^{6-o(1)}$, as claimed by approximate closure.

Now let $\xi$ be the submeasure from the first part. We show that its Fourier operator has norm $o(1)$ on any nontrivial irreducible representation. Suppose otherwise and normalize $\xi$ to a probability $\sigma$. Write $\lambda$ for the norm of the resulting operator $T$ in a violating representation, $v$ for a unit vector with $T^*Tv=\lambda^2v$, $f(g)=\langle v,\rho(g)v\rangle$, and $\omega$ for the law of $x^{-1}y$ for independent $\sigma$ samples. Then
$$
     \mathbb E_{h\sim\omega}|f(gh)|\ge\lambda^2|f(g)|,\qquad
     \sum_{g\in G}|f(g)|^2\le 2|G|/(p-1).
$$
The second inequality follows by Schur orthogonality and the same dimension bound in either group. The first is obtained by expanding $T^*T$.

Apply the level-set argument in [the weighted Fourier step](projective-operator.md). We give the details to specify the size bounds in the product. Take $\alpha_0=\lambda^2/2$, $\alpha_{j+1}=\alpha_j^2/2$, and $D_j=\{g:|f(g)|\ge\alpha_j\}$. Among the first $m\to\infty$ steps with $m$ so slow that $\alpha_m\ge p^{-o(1)}$, there is a step $D=D_j,\ D'=D_{j+1}$ with $|D'|\le p^{o(1)}|D|$, by $1\in D_0$ and $|G|\le p^6$. A proportion at least $\alpha_{j+1}$ of pairs $a,b\in D$ have $a^{-1}b\in D'$. Indeed adjust the phases of $\rho(a)v$ to have inner product at least $\alpha_j$ with $v$ and square the norm of their mean. Also for every $a\in D$, $\Pr_{h\sim\omega}(ah\in D')\ge\alpha_{j+1}$.

[Tao's noncommutative Balog–Szemerédi–Gowers theorem, Theorem 5.4](https://arxiv.org/abs/math/0601431), gives a $p^{o(1)}$-approximate subgroup $B$ of size at most $p^{o(1)}|D|\le |G|p^{-1+o(1)}$ and a set $D_*=D\cap zB$ with $|D_*|\ge p^{-o(1)}|D|$ for some $z$. We can conjugate the approximate subgroup to obtain a left translate. Then $\mathbb E_\omega |D_*h\cap D'|\ge p^{-o(1)}|D|$. Squaring and using Cauchy–Schwarz on $D'$ gives for independent $h,h'$ of law $\omega$
$$
           \mathbb E |D_*h\cap D_*h'\cap D'|\ge p^{-o(1)}|D|.
$$
An intersection requires $hh'^{-1}\in B^2$. Thus $\omega(B^2h')\ge p^{-o(1)}$ for some $h'$. The coset bounds for $\xi$ carry over to $\omega$ with a factor $1+o(1)$ by conditioning. Hence $B$ generates $G$, and each projection of $B$ has size at least $p^{\gamma-o(1)}$, using cosets of the respective projection kernel and approximate closure. The projections are approximate subgroups, so by single-factor growth each has size $p^{3-o(1)}$. In the product use the claim above. In either case this contradicts the upper bound for $|B|$.

The discarded mass costs $o(1)$ in operator norm. This proves the norm estimate for the fixed power $l$ of the original averaging operator on every nontrivial irreducible. Symmetry gives it for the first power as well. Orthogonal decomposition completes the proof.
