# A crossing operator on the special linear group in dimension two

28 December 2026. A lemma for [linear permutations](linear-two.md). The representation dimension and the field can both grow.

Let $G=\operatorname{PGL}_2(q)$ and $S=\operatorname{PSL}_2(q)$, where $q\to\infty$ runs over prime powers. Let $A_i\in\operatorname{SL}_2(q)$ on a finite probability space of rows, and write $P_i\in S$ for their projective images. Suppose their image law $\mu$ on $S$ satisfies
$$
          \max_g\mu(g)\le C/q,\qquad
          \max_{J<S,\ g\in S}\mu(gJ)=o(1)                             \tag{1}
$$
for fixed $C$, with $J$ ranging over proper subgroups.

**Theorem.** For any nontrivial unitary irreducible representation $\rho$ of $\operatorname{SL}_2(q)$ and any Hermitian scalar kernel $w(i,j)$ with $|w|\le1$, the self-adjoint operator on row functions with values in the representation space given by
$$
           K v(i)=\mathbb E_j w(i,j)\rho(A_j^{-1}A_i)v(j)
$$
has $L^2$ operator norm $o(1)$, uniformly in $\rho,w$.

We use the [projective incidence lemma](projective-incidence.md). The qualitative escape in (1) can be arbitrarily slow. Our first step replaces it, in a path of fixed length, by a power bound after discarding events of total probability $o(1)$. The discarded probability is averaged over the endpoints. All remaining bounds on individual cosets hold at **every** pair of endpoints with unnormalized remaining mass.

## The path laws

Draw the rows $i_0,\ldots,i_l$ independently. Conditional on $i_0,i_l$ consider the product in $S$
$$
                Z_l=(P_{i_1}^{-1}P_{i_0})(P_{i_2}^{-1}P_{i_1})
                            \cdots(P_{i_l}^{-1}P_{i_{l-1}}).
$$
A restriction of a path law means keeping an event in this product probability space, without dividing by the surviving probability. We require average discarded mass $o(1)$. When bounding cosets we can regard $Z_l$ as taking values in $G$. A uniform bound on the mass of all left cosets of a conjugation-invariant family also bounds all right cosets, and survives multiplication on either side by fixed elements.

### An initial bound on atoms

We can restrict length two to have every atom of conditional mass at most $q^{-1/10}$. To see this let $a=P_{i_0}P_{i_2}^{-1}$, $h=P_{i_1}$. The case $a=1$ has probability $O(1/q)$ and can be dropped. For any nonidentity $a$ let $T(a)$ be the projective image of the invertible matrices in the linear span of the identity and a matrix for $a$. This is an abelian subgroup of order $O(q)$ and its right cosets are invertible parts of projective lines in $\mathbb P^3$. It is the image of the linear centralizer, since a nonscalar two by two matrix admits a cyclic basis. Its index in the projective centralizer is at most two, by the determinant constraint on a scalar multiple conjugate to the matrix.

Call an invertible part of a line heavy if its $\mu$ mass is at least $q^{-1/8}$. There are $O(q^{1/4})$ heavy lines. Each accounts for $\gg q^{-1/4}$ of the law of a pair of distinct independent samples, by the atom bound, and such a pair determines its line. Consequently the union of pairwise intersections of distinct heavy lines has mass $O(q^{-1/2})$. Outside this union at most one heavy line passes through $h$. If $T(a)h$ is that line, its right translate back by $h^{-1}$ determines $T(a)$, and $a$ must belong to it. This event has probability $o(1)$ by independence of $a,h$ and (1), conditioning on $P_{i_2}$ and using that $T(a)\cap S$ is proper for large $q$.

Discard all paths with $T(a)h$ heavy. For given endpoints each fibre of $h\mapsto h^{-1}a h$ is a union of at most two right cosets of $T(a)$. The conditional mass still in that fibre is at most $2q^{-1/8}\le q^{-1/10}$ for large $q$. This proves the initial bound.

## Controlling cosets across the middle edge

Let $\mathcal F$ be a conjugation-invariant family of subgroups of $G$. Suppose for a length $l$ we already have restricted path laws bounding the masses of cosets of intersections of **distinct** members of $\mathcal F$ by $q^{-\beta}$ for some fixed $\beta>0$. Also suppose that at an independent pair of rows $u,v$, for any choices $F_u,F_v\in\mathcal F$ with possible independent private randomness on each side,
$$
       \Pr\big(P_u F_v P_u^{-1}=P_v F_u P_v^{-1}\big)=o(1)          \tag{2}
$$
uniformly. Then at length $2l+1$ we can restrict the paths so that all cosets of members of $\mathcal F$ have mass at most $q^{-\beta/4}$. The bounds already obtained on cosets of any other conjugation-invariant family, including atoms, persist.

Indeed write the product as
$$
                            X (P_v^{-1}P_u) Y = X b Y,
$$
where $X,Y$ are the products on the two length $l$ subpaths, with $u$ the last row of the first and $v$ the first row of the second. Use the existing restrictions on both subpaths. Conditional on the outer two endpoints and on $u,v$ the two products are independent with the respective restricted subprobabilities. The old bounds persist by fixing one product and translating the coset for the other.


At each endpoint pair of a subpath, call its cosets of mass at least $t=q^{-\beta/3}$ heavy. Use right cosets for $X$ and left cosets for $Y$. Distinct such cosets on one side have intersection of mass at most $q^{-\beta}$, including the case of disjoint cosets of the same subgroup. There are at most $2/t$ of them for large $q$. In fact if their number is $m$ and the mean of their multiplicity function is $M$, Cauchy–Schwarz gives $m^2t^2\le M^2\le M+m^2q^{-\beta}$, and $M\ge mt$ gives $M^2\le M+M^2 q^{-\beta}/t^2$. The union of their pairwise intersections has mass $O(t^{-2}q^{-\beta})=o(1)$. Discard these intersections on both sides.

When $X$ lies in its unique heavy right coset $J X$, assign the label $F_u=X^{-1}JX$. When $Y$ lies in its unique heavy left coset $Y H$, assign $F_v=Y H Y^{-1}$. These labels are functions only of the random data on their own subpaths. Discard paths where both are assigned and the equality in (2) holds. This costs $o(1)$ on average since the two full subpaths are independent before conditioning. We may complete missing labels arbitrarily when invoking (2).

Now fix any target $gH$ with $H\in\mathcal F$. If $X b Y\in gH$, the left coset of $H$ containing $Y$ and the right coset of $J=gHg^{-1}$ containing $X$ cannot both be heavy after the exclusions. Otherwise
$$
                     X^{-1} J X=b\, Y H Y^{-1} b^{-1}
$$
would be exactly the discarded equality. The contribution with the $Y$ coset light is at most $t$ by fixing $X$ and using independence before the new exclusions. Fix $Y$ to bound the other contribution likewise. Thus the mass is at most $2t\le q^{-\beta/4}$, as claimed. We may process a bounded number of families at once at the same scale by taking the union of their discard events.

## The subgroup families

We now apply this step three times.

1. For the first family use the groups $T(a)$, $a\ne1$, above. Distinct ones intersect trivially, since their projective lines contain the identity. Each is associated equivariantly with a single eigenpoint or an unordered pair of eigenpoints on the line over the algebraic closure, according as its nonscalar matrices have one or two eigenpoints. They have the same eigenpoints because they are nonconstant linear polynomials in the same matrix. Thus (2) follows from the incidence lemma, allowing either type of label by considering both types separately.
2. Use the stabilizers $B_z$ in $G$ of rational points $z$. Distinct ones intersect in a split torus of the first family. The unique common fixed point of each $B_z$ is $z$, so (2) again follows from the incidence lemma.
3. For each fixed extension degree $k$ with $2\le k\le60$ and $q=s^k$, use the conjugates of $H=\operatorname{PGL}_2(s)$ in $G$. Process these families simultaneously, one per occurring $k$. The conjugate by $g$ is the fixed subgroup of the automorphism $x\mapsto z_g F(x)z_g^{-1}$, where $F$ raises entries to the power $s$ and $z_g=g F(g)^{-1}$. Two distinct conjugates intersect in the projective centralizer of $z_{g'}z_g^{-1}\ne1$ in the sense of containment. This centralizer is covered by at most two cosets of a group in family 1. Moreover $H$ is self-normalizing. If two conjugates agree, that same element centralizes the whole conjugate subgroup and hence is the identity. Indeed the centralizer of $H$ is trivial, as commuting with all translations forces a translation and commuting also with a nonidentity dilation forces the identity for $s>2$. Thus conjugates are parametrized equivariantly by $gH$, so (2) is the subfield assertion of the incidence lemma.

Here the lengths are $2,5,11,23$. Constant factors in the intersection bounds can be absorbed by decreasing a positive exponent. Other proper subfields of degree $k>60$ have projective groups of order at most $q^{3/k}$ and their cosets have remaining mass at most $q^{3/k-1/10}\le q^{-1/20}$ by the atom bound.

By Dickson's classification, for large $q$ every proper subgroup of $S$ lies in a rational point stabilizer, a normalizer of a split or nonsplit torus, a conjugate in $G$ of a proper subfield group as above, or a group of order at most $60$. See [Giudici, Theorems 2.1 and 2.2 and Lemma 2.3](https://arxiv.org/abs/math/0703685v1). The dihedral groups in the list preserve the pair of eigenpoints of the cyclic rotation subgroup and are covered by two cosets of its $T(a)$. The two classes of square-subfield groups for odd $q$ are conjugate in $G$. In particular the restricted law at length 23 has, for some absolute $\gamma>0$ and all large $q$, mass at most $q^{-\gamma}$ on every coset of every proper subgroup of $S$.

Here is a direct check of the subfield embedding implicit in the list. An abstract copy of $\operatorname{PSL}_2(s)$ or $\operatorname{PGL}_2(s)$ in characteristic $p$, with $s$ a power of $p$ dividing $q$ and $\mathbb F_s\subset\mathbb F_q$, has $s+1$ Sylow $p$-subgroups, each of order $s$. In its usual degree $s+1$ action these are the groups of translations fixing the respective points, permuted doubly transitively by conjugation. In the embedding in $G$ each fixes a unique rational point. Indeed a $p$-group acts on the $q+1$ points with a fixed point, and after sending it to infinity the group consists of translations. Distinct Sylow subgroups cannot have the same point since they would generate a $p$-subgroup of the copy. Normalize three of these points to $\infty,0,1$. The points are $U\cup\{\infty\}$ for an additive group $U$ of order $s$, using the Sylow group at infinity on the orbit of zero. The pointwise stabilizer of infinity and zero acts by scalars, has order $s-1$ or $(s-1)/2$, and preserves $U$. Its scalars lie in $\mathbb F_s$ and generate that field since $(s-1)/2>\sqrt{s}-1$. As $1\in U$, it follows that $U=\mathbb F_s$. Every projective linear map preserving this subline is defined over $\mathbb F_s$ projectively, by its images on three points. This places the copy in the required conjugate.

## The weighted Fourier step

Lift the restricted law at each pair of endpoints to the actual product in $L=\operatorname{SL}_2(q)$ of the factors $A_{i_a}^{-1}A_{i_{a-1}}$. Every proper subgroup of $L$ projects to a proper subgroup of $S$. Indeed a proper one projecting onto $S$ would have index two since the centre has order at most two. This is impossible for $q>3$. The upper and lower elementary unipotents generate $L$ by Gaussian elimination and each is a commutator with $\operatorname{diag}(t,t^{-1})$ for $t^2\ne1$, as conjugation multiplies its parameter by $t^2$ or $t^{-2}$. The lifted subprobability $\xi$ therefore gives every coset of every proper subgroup of $L$ mass at most $q^{-\gamma}$.

We claim that for every such $\xi$ and $|b|\le1$,
$$
            \left\|\sum_{x\in L} \xi(x)b(x)\rho(x)\right\|_{\rm op}
                        \le q^{-c}                                     \tag{3}
$$
for some $c=c(\gamma)>0$ and all large $q$. Every nontrivial irreducible representation of $L$ has dimension at least $(q-1)/2$. The group of upper unipotents must act nontrivially since its conjugates generate. Its nontrivial additive characters occur in orbits under the square multipliers from diagonal conjugation, each of size at least $(q-1)/2$. A nonidentity multiplier fixes no nontrivial additive character.

For clarity we give the approximate group argument for (3). It is the general part of [the proof for powers of a simple group](simple-powers.md), with the product theorem for $L$ at the end. If (3) fails along a sequence with norm $q^{-o(1)}$, the mass of $\xi$ is also $q^{-o(1)}$. Divide by that mass, writing $\sigma$ for the resulting probability, with coset bound $q^{-\gamma+o(1)}$. The law $\nu$ of $x^{-1}y$ for independent $\sigma$ samples inherits that bound. Let $T=\mathbb E_\sigma b(x)\rho(x)$, $\lambda=\|T\|$, and choose a unit vector $v$ with $T^*Tv=\lambda^2 v$. Then $f(g)=\langle v,\rho(g)v\rangle$ satisfies
$$
      \mathbb E_{h\sim\nu}|f(gh)|\ge\lambda^2|f(g)|,\qquad
      \sum_{g\in L}|f(g)|^2=|L|/\dim\rho=O(q^2).
$$
These follow by expanding $T^*T$ and by Schur orthogonality.

Put $\alpha_0=\lambda^2/2$, $\alpha_{j+1}=\alpha_j^2/2$ and $D_j=\{g:|f(g)|\ge\alpha_j\}$. Take $l\to\infty$ so slowly that $\alpha_l=q^{-o(1)}$. For some $j<l$ we have $|D_{j+1}|\le q^{o(1)}|D_j|$, since $1\in D_0$ and $|L|<q^3$. Write $D=D_j$, $D'=D_{j+1}$. A fraction at least $\alpha_{j+1}$ of pairs $a,b$ drawn uniformly in $D$ have $a^{-1}b\in D'$. Indeed adjust phases of $\rho(a)v$ so that inner products with $v$ are positive. The squared norm of the mean of these vectors is at least $\alpha_j^2$ and at most the mean of $|f(a^{-1}b)|$. Also for each $a\in D$ we have $\Pr_{h\sim\nu}(ah\in D')\ge\alpha_{j+1}$ by the displayed inequality.

By [Tao, Theorem 5.4, (ii) to (iv)](https://arxiv.org/abs/math/0601431), applied to $D^{-1},D$, there is a $q^{o(1)}$-approximate subgroup $B$ of size at most $q^{o(1)}|D|\le q^{2+o(1)}$ with $|D\cap zB|\ge q^{-o(1)}|D|$ for some $z$. We can conjugate $B$ to convert a right translate into a left one, include the identity and symmetrize the translating set in the covering of $B^2$ at constant cost. Put $D_* = D\cap zB$. We have $\mathbb E_\nu |D_*h\cap D'|\ge q^{-o(1)}|D|$. For independent $h,h'$ of law $\nu$, Cauchy–Schwarz over $D'$ gives
$$
              \mathbb E|D_*h\cap D_*h'\cap D'|
                         \ge q^{-o(1)}|D|^2/|D'|
                         \ge q^{-o(1)}|D|.
$$
An intersection implies $hh'^{-1}\in B^2$. Thus $\nu(B^2 h')\ge q^{-o(1)}$ for some $h'$. The coset bound implies that $B$ generates $L$, and its singleton case gives $|B|\ge q^{\gamma-o(1)}$ since $|B^2|\le q^{o(1)}|B|$.

Apply [Breuillard, Green and Tao, Theorem 2.3](https://arxiv.org/abs/1005.1881v1) to the generating approximate subgroup of $\operatorname{SL}_2(\mathbb F_q)$. In this fixed dimension it gives either $|B|\le q^{o(1)}$ or $|B|\ge q^{3-o(1)}$. Both contradict the bounds above. This proves (3).

## Returning to the rows

The kernel of $K^{23}$ at its two endpoints averages the represented product with weights equal to the products of the edge weights. On retained paths we can condition these weights on the group element. Their absolute value is at most one, so (3) bounds each such kernel by $q^{-c}$ in operator norm. On discarded paths the norm at a pair of endpoints is bounded by the conditional discarded mass $e$. The average of $e^2$ is at most the average of $e$, which is $o(1)$. For unit row functions $f,g$, the contribution to their pairing is at most
$$
          \mathbb E_{i,j}e(i,j)\|f(i)\|\|g(j)\|
                             \le (\mathbb E e^2)^{1/2},
$$
using independence of the two outer endpoints. Thus $\|K^{23}\|=o(1)$ and self-adjointness gives the result.

