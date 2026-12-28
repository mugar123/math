# A directional box estimate with rotations

28 December 2026. A tool for the [reflection case](affine-reflections.md) in problem 810.

Fix a prime $p$. Let $E$ be of order $k\to\infty$ in characteristic $p$, let $K$ be its quadratic extension, and write $\bar x=x^k$. Use
$$
       H=\{\mu\in K^\times:\mu\bar\mu=1\}, \qquad |H|=k+1.
$$
Let $V$ be a nonzero finite-dimensional vector space over $K$, with no bound on its dimension. The action $\rho$ of $H$ multiplies the coordinates by $\mu$ or $\mu^{-1}$, with a fixed choice per coordinate. Write $G=V\rtimes H$ for the group of affine maps of $V$ using these rotations. All bilinear forms below are over $\mathbb F_p$ and $e(t)=\exp(2\pi i t/p)$. All averages on finite groups or spaces are uniform.

For $F:V^2\to\mathbb C$ put
$$
       \eta_G(F)^8=\mathbb E_{g\in G}
                \|F(s,t)\overline{F(gs,gt)}\|_{\Box^2}^4 ,
$$
where $\|f\|_{\Box^2}^4=\mathbb E_{s,s'}|\mathbb E_t f(s,t)\overline{f(s',t)}|^2$. Call $h:V\to S^1$ an eigenphase if for a character $\chi$ of $H$,
$$
            h(\rho(\mu)z)=\chi(\mu)h(z) \quad (z\ne0).
$$
Allow an arbitrary unit value at zero. Its effect on bounded averages below is $o(1)$.

**Lemma.** Suppose $|F|\le1$ and $\eta_G(F)$ is bounded away from zero. Along a subsequence $F$ has correlation bounded away from zero with a phase
$$
                  f(s)g(t)h(s-t)e(B(s,t)),                         \tag{1}
$$
where $|f|=|g|=1$, $h$ is an eigenphase, and $B(\rho(\mu)s,\rho(\mu)t)=B(s,t)$ for every $\mu\in H$.

## Box norms and limits

The norm in the question is the ordinary three-dimensional box seminorm of the function $(s,t,g)\mapsto F(gs,gt)$, by translating two independent group elements to one relative element and making a common change of variables. In particular it satisfies the triangle inequality by the box Cauchy–Schwarz inequality and
$$
                         |\mathbb E F|\le \eta_G(F)\le \|F\|_8.
$$
Define the rectangle product
$$
           C_F(s,s',t,t')=F(s,t)\overline{F(s,t')F(s',t)}F(s',t').
$$
The eighth power of $\eta_G(F)$ is $\|\Pi_G C_F\|_2^2$, where $\Pi_G$ projects by applying the same uniformly random element of $G$ to the four arguments. This follows by expanding the box norm. It implies $\eta_G\le\eta_V$, with $V$ denoting just the translations. The latter is exactly the box norm along the three directions $(1,0),(0,1),(1,1)$ on $V^2$.

We use the inverse theorem for those three dependent directions, due to Astra, in [Ziegler, Theorem 1.1](https://arxiv.org/abs/2612.23315v2), changing $t$ to $-t$. For fixed $p$, positive $\eta_V$ bounded away from zero on functions bounded by one gives correlation bounded away from zero with a phase of the form (1) with **arbitrary** unit $h$ and bilinear $B$. We call these the translation phases. The ones satisfying the restrictions in the lemma are the rotation phases.

Here are details on the limit convention in the proof. Fix a nonprincipal ultrafilter on a sequence where $\eta_G(F)$ stays positive. Use a probability space for bounded sequences of functions on the finite domains, with integrals given by ultralimits. Concretely, give the product of the closed discs of the respective sup bounds the law determined by the joint limiting distributions on finite sets of functions. The laws are consistent and extend to the product sigma algebra. Each bounded sequence represents a coordinate function. All finite algebraic identities hold almost surely and all finite $L^a$ norms for $1\le a<\infty$ pass to this limit. We use the completion modulo null sets. Every bounded measurable function on this space can itself be represented by a bounded sequence with the same bound. Indeed finite-coordinate continuous functions are dense in $L^2$, and their finite representatives can be clipped to the bound. For approximants of successive $L^2$ distances at most $2^{-j}$ choose nested sets of indices in the ultrafilter on which the first $j$ successive distances are at most twice their bounds. On each index $n$ take the approximant for the largest such $j\le n$, using the first approximant if needed. Telescoping the distances gives the required representation.

Both seminorms are well defined on bounded functions in this limit and continuous in $L^8$. For any multiplicative group of unit phases the closed linear span is a conditional expectation factor, in the sense that it is $L^2$ of the sigma algebra they generate. The finite linear combinations are also dense there in $L^8$, by trigonometric approximation on finite products of circles and approximation by finite-coordinate functions. We write $P_{\rm tr},P_{\rm rot}$ for conditional expectations onto the translation and rotation phase factors on $V^2$, respectively. Both preserve the bound one.

We need two elementary facts in the limit.
* If $P_{\rm tr}F=0$ then $\eta_G(F)=0$, by the inverse theorem just stated and $\eta_G\le\eta_V$. A positive lower bound would give a sequence of witnesses. Their arguments can be aligned by constants.
* If $\eta_G(F)=0$ then $P_{\rm rot}F=0$. Multiplication by a rotation phase preserves $\eta_G$ in the limit. For each affine group element the multiplicative difference of the phase against its translate factors into a function of $s$ times a function of $t$, except possibly at $s=t$. Indeed the bilinear part cancels by invariance and the difference variable rotates. The exceptional set has density at most $1/|V|$. Multiplication by separate unit functions preserves the two-dimensional box norm. Now use $|\mathbb E F|\le\eta_G(F)$ after modulation.

The rest of the proof shows that for each translation phase $\psi$,
$$
                         \eta_G(\psi-P_{\rm rot}\psi)=0.          \tag{2}
$$
By the triangle inequality, $L^8$ density and contractivity of conditional expectation, (2) then holds for all bounded functions on the translation factor. Apply this to $P_{\rm tr}F$ and use the first fact and nesting of the factors. A positive value of $\eta_G(F)$ forces $P_{\rm rot}F\ne0$, which gives the lemma.

## The alternating part

Write the translation phase as in (1). We can assume its $\eta_G$ is positive in the limit since otherwise (2) follows from the second fact. Set $A=B-B^\top$ and write $B_\mu(s,t)=B(\rho(\mu)s,\rho(\mu)t)$ and similarly for $A$. For bounded $|a|\le1$ and any bilinear $D$ we have
$$
          \|a(s-t)e(D(s,t))\|_{\Box^2}^4
              \le p^{-\operatorname{rank}(D-D^\top)/2}.          \tag{3}
$$
In the product for the two rows $s+d,s$ put $z=s-t$. Up to a constant in the inner mean the resulting expression is $a(z+d)\overline{a(z)} e(-D(d,z))$. Apply [the twisted shift estimate (1)](affine-rank.md) to the mean squared modulus. For an element of $G$ of rotation $\mu$, the difference of the translation phase has precisely the form in (3) with $D=B-B_\mu$, up to separate unit factors. Thus for a positive fraction of $\mu$ the rank of $A-A_\mu$ is bounded.

Let $H_0$ be generated by these rotations. Its order is $\gg k$ and every element is a product of boundedly many of them and their inverses. Indeed the translates of the symmetric generating set with identity at every third vertex of a geodesic in the Cayley graph are disjoint. The same rank bound, up to a constant, follows on $H_0$ by telescoping.

We claim that $A$ differs by bounded rank from an invariant alternating form $A_0$. Regard $A$ as a map $V\to V^*$, with graph $U$ in $V\oplus V^*$ and with the contragredient action on $V^*$. Use the subspace distance
$$
                 d(U,W)=\dim U+\dim W-2\dim(U\cap W).
$$
All $H_0$-translates of $U$ are within bounded distance of $U$, since for graphs the distance is twice the rank of the difference. Minimize the mean distance of a subspace to the translates. There is a largest minimizer. Indeed distance to a fixed subspace is submodular on the lattice of subspaces, by the dimension formula and
$(U_1\cap W)+(U_2\cap W)\subseteq(U_1+U_2)\cap W$.
Thus the sum and intersection of minimizers are again minimizers. The largest one is invariant under $H_0$ and has bounded distance to $U$, by comparison with $U$ and the triangle inequality for $d$.

The invariant subspace so obtained projects onto $V$ with zero kernel. The codimension of the image and dimension of the kernel are bounded by the distance to $U$. A nonzero invariant subspace of $V$ or $V^*$ has unbounded dimension, since every nonzero vector has orbit of size $|H_0|$ there. For the image use its annihilator. Thus we have the graph of an invariant bilinear form $A_0$ differing from $A$ by bounded rank. It is skew-symmetric, since $A_0+A_0^\top$ is invariant of bounded rank and hence zero. In characteristic two, $x\mapsto A_0(x,x)$ is then an invariant linear functional and vanishes as well.

Invariance extends from $H_0$ to $H$. The prime-field span of $H_0$ is a subfield of $K$, since $H_0$ is a multiplicative subgroup. A proper subfield other than $E$ has size at most $k^{2/3}$ and $E$ meets $H$ in at most two elements. Hence the span is all of $K$ for large $k$. The identity
$$
                   A_0\rho(\mu)=\rho(\mu^{-1})^* A_0
$$
extends linearly, since the $\mu^{-1}$ entries are $\bar\mu$ and conjugation is linear over the prime field. Here $\,^*$ denotes the dual map.

Choose an invariant $B_0$ with $B_0-B_0^\top=A_0$ by first taking a triangular lift and then averaging over $H$. Its order is prime to $p$. As in the proof of [Lemma 1 of the rank estimates](affine-rank.md), $B-B_0$ is a sum of a symmetric form and a form of bounded rank. For the symmetric form $S$ write
$$
                  e(S(s,t))=Q_S(s)Q_S(-t)\overline{Q_S(s-t)}
$$
using a quadratic refinement. The phase for the bounded rank remainder expands as a bounded linear combination of a bounded number of products of a row and a column phase, by Fourier expansion on the bounded number of linear labels determining it. Thus it suffices to prove (2) for arbitrary translation phases with invariant bilinear part.

## The difference variable

Consider on $V$ the factor generated by products of eigenphases and additive characters. We prove that whenever $|a|\le1$ and $a$ is orthogonal to this factor in the limit,
$$
                             \eta_G(a(s-t))=0.                    \tag{4}
$$
In fact, by the Fourier formula for the box norm of a difference kernel,
$$
       \eta_G(a(s-t))^8
        =\mathbb E_{\mu\in H}\sum_{\xi\in V^*}
                |\langle a,U_{\xi,\mu}a\rangle|^4,\qquad
       U_{\xi,\mu}a(z)=e(\xi(z))a(\rho(\mu)z).
$$
For each $\mu$ the sum of squares is at most one by Parseval. The operators give a unitary representation of the semidirect product with multiplication
$$
          (\xi,\mu)(\xi',\mu')
                      =(\xi+\rho(\mu)^*\xi',\mu\mu').
$$
The dual actions commute since $H$ is abelian.

If (4) fails, there is a set $S$ of $\gg k$ group elements with distinct rotation coordinates and $|\langle a,U_s a\rangle|\ge c>0$. Multiply the vectors $U_s a$ by unit constants to align these inner products. Their sum has norm at least $c|S|$, so $\gg |S|^2$ pairs $s,t$ have $|\langle a,U_{s^{-1}t}a\rangle|\ge c^2/2$. The set of such products has size $O(k)$, by the sum of squares bound. By the noncommutative Balog–Szemerédi–Gowers theorem [Tao, Theorem 5.4](https://arxiv.org/abs/math/0601431), $\gg k$ members of $S$ lie in a left translate of a bounded-constant approximate group $P$ of size $O(k)$. One can invert and conjugate to arrange a left translate. In particular $|P^j|=O_j(k)$ for each fixed $j$, and its projection to $H$ has size $\gg k$.

Act on $V^*$ by the affine maps $v\mapsto \xi+\rho(\mu)^*v$. There is no nonidentity translation in $P^4$. Otherwise conjugating by $P$ gives $\gg k$ translations in $P^6$ since distinct rotations act differently on a nonzero vector. Multiplying by $P$ gives $\gg k^2$ elements of $P^7$. All commutators of elements of $P$ are translations, so $P$ commutes. One member has a nonidentity rotation and a unique fixed point. Thus $P$ fixes that point, and the translate sends one point $v$ to one point $w$. For $\gg k$ choices of $\mu$ it follows that
$$
          |\langle a e(-w), (a e(-v))\circ\rho(\mu)\rangle|\ge c,
$$
where $e(-w)(z)=e(-w(z))$.

The average over $H$ of the squared modulus of this inner product is the sum, over characters $\chi$ of $H$, of the squared inner products of the two projections to their $\chi$-eigenspaces. It is at most the largest squared norm of such a projection of $a e(-w)$ since $\|a e(-v)\|_2\le1$. Hence one projection has squared norm bounded below. This projection has absolute value at most one by the character averaging formula, and is a linear combination of two eigenphases with bounded coefficients up to a change at zero. Indeed on a representative of each nonzero orbit express its value as the average of two unit values and extend by the character. It has positive correlation with $a e(-w)$, contradicting orthogonality. This proves (4).

Finally project $h$ in (1) to this difference-variable factor. The projected part times the remaining terms in (1) belongs to the rotation factor because characters of $s-t$ split into row and column characters. This statement follows by finite linear approximation, since pullback along the difference map preserves all $L^a$ norms. For the residual, divide by two to use (4) and multiply back. The row, column and invariant bilinear terms preserve $\eta_G$, so the resulting residual has zero seminorm and is orthogonal to the rotation factor. This is (2) and completes the proof.

