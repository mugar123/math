# Returning to the same phase intervals in a rectangle

28 December 2026. A counting argument for the [affine](affine-invariants.md) and [projective](projective-swaps.md) cases. The weighting of the row classes is adapted from [the coordinator's argument for a common residual](../team/810/orquestador/recurrencia_intercambios.md). We have to account also for phases depending jointly on the row and column.

Use sets $X,Y$ of size $n$ and a list of $r\asymp n$ bijections $p_z:X\to Y$. Take arbitrary $D_z\subseteq X$ such that the marked cells $(x,p_z x)$, $x\in D_z$, are all distinct across the list. Let $A$ be their union and assume $|A|\ge\delta n^2$ for a fixed $\delta>0$. We write $A$ also for its indicator. The variables $x,u$ and the label $z$ are uniform independent.

Let $\mathcal F$ be a family of complex phases $\phi(x,y)$ of modulus one, containing 1. Put
$$
 \sigma(B)=\sup_{\phi\in\mathcal F}\|B\phi\|_\square,\qquad
 \Lambda(B,C;D,E)=\mathbb E_{z,x,u} B(x,p_z u)C(u,p_z x)D(x,z)E(u,z).
$$
Use the cut norm with complex multipliers of modulus at most one. All four arguments of $\Lambda$ are real functions bounded in absolute value by one.

## The criterion

Assume the following on the sequence as $n\to\infty$.

1. For $\sigma(B)=o(1)$ we have $\Lambda(B,C;D,E)=o(1)$, uniformly in the other arguments. This also applies to every subsequence. By symmetry one can interchange $B$ and $C$.
2. There are weights as follows for any bounded list $\phi_1,\ldots,\phi_j$ from $\mathcal F$, any fixed angular tolerance $\rho>0$ (angles in turns), and any partition $\mathcal I$ of the rows into a bounded number of classes. The data may vary with $n$. We require symmetric nonnegative $w_z(x,u)$ bounded by a constant depending on these bounds and $\rho$. A positive weight requires, for every phase on the list, that both
$$
     \phi(u,p_z x)/\phi(x,p_z x),\qquad
     \phi(x,p_z u)/\phi(u,p_z u)                             \tag{1}
$$
have angular distance at most $\rho$ to 1. For every $M_z\subseteq D_z$ and every row class $I$ we require
$$
 \mathbb E_{z,x,u}1_{x,u\in M_z\cap I}w_z(x,u)
           \ \ge\ \mathbb E_z (|M_z\cap I|/n)^2-o(1).          \tag{2}
$$
In the other direction, for any set $U\subseteq X\times Y$ we require
$$
  \mathbb E_{z,x,u}1_{x,u\in M_z\cap I}w_z(x,u)1_U(u,p_zx)
        \ \le\ C_0 \frac{|I|}{n}\frac{|U\cap(I\times Y)|}{n^2}
                      +o(1)                                    \tag{3}
$$
where $C_0$ is fixed independently of the list, tolerance and partition. The errors must be uniform for fixed bounds. These properties need hold only for marks after deleting a specified $o(n^2)$ exceptional set. In that case we keep the original mask $A$ and require $M_z$ to avoid those marks.

**Lemma.** Under these assumptions the normalized number of repeated diagonal pairs with both crosses occupied is bounded away from zero,
$$
                    \Lambda(A,A;1_D,1_D)\gg1,
$$
where $1_D(x,z)=1_{x\in D_z}$. This includes repetitions, whose contribution is at most $1/n$. In particular such a list of dense marks cannot have every full rectangle rainbow.

## Proof

Suppose on a subsequence $\Lambda(A,A;1_D,1_D)=o(1)$. Choose constants $L\ge1$ and $\delta_0>0$ such that $L^{-1}n\le r\le Ln$ and $\delta_0=\delta/(2L)$. Put $\kappa=\delta/4$. We will use a small constant $\eta>0$ depending only on $\delta_0,\kappa,C_0$.

Build nested partitions $\mathcal P_j$ of the cells by row classes and column classes and by angular intervals for finitely many phases. Use the same length intervals for any one phase, with an arbitrary rotation of the endpoints. Write $A_j$ for the average on each atom. Arrange that
$$
                          \sigma(A-A_j)\le 1/j
$$
with complexity bounded for each fixed $j$. Indeed at each failure choose a witnessing phase and two multipliers. Round the two multipliers in the closed complex unit disc with mesh at most $1/(10j)$ and the phase to unit values in angular intervals of chordal diameter at most $1/(10j)$. The product changes by at most $3/(10j)$. Refine the partition to record these three choices. The gain in the squared norm of the projection is at least $1/(4j^2)$ by Cauchy–Schwarz. Start each stage with the preceding partition and stop when no test fails. The projections have squared norms at most one.

We can and do choose the rotation at each phase refinement so that at most a fraction $\delta\,2^{-s}/8$ of all cells are within $\rho_s$ of a new interval endpoint, where $s\ge1$ counts these refinements over all stages. Take $\rho_s$ equal to $\delta\,2^{-s}/16$ times the interval length. Averaging over a uniform rotation gives the assertion whatever the distribution of values of the phase. The approximation estimate in the preceding paragraph holds with any rotation.

Pass to a further subsequence where $\|A_j\|_2^2$ has a limit $e_j$ for every fixed $j$. These limits increase to $e_*\le1$. For a choice $j(n)$ tending to infinity sufficiently slowly the functions $W=A_{j(n)}$ satisfy
$$
   \sigma(A-W)=o(1),\qquad \|W-A_j\|_2^2\longrightarrow e_*-e_j
$$
for each fixed $j$, by nesting and choice of the diagonal sequence. The first assumption gives $\Lambda(W,W;1_D,1_D)=o(1)$ by two replacements.

Choose $j$ so that $\|W-A_j\|_2\le\eta$ for all large indices. Remove from consideration all marked cells with $A_j<\kappa$. There are at most $\kappa n^2$ since $A_j$ is a conditional mean. Remove also the marks close to interval endpoints as above and the allowed $o(n^2)$ exceptions. The remaining sets $M_z$ satisfy $\mathbb E_z |M_z|/n\ge\delta_0$. Apply the second assumption to the recorded phases in $\mathcal P_j$, the minimum of the prescribed tolerances (take a fixed positive tolerance if there are no phases), and its row classes $\mathcal I$. The tolerance has a fixed positive lower bound for this $j$. For any positively weighted pair in $M_z\cap I$, the cell $(u,p_zx)$ is in the same atom of $\mathcal P_j$ as $(x,p_zx)$, and the same holds for the other cross and the other mark.

Set $U=\{A_j\ge\kappa,\ W<\kappa/2\}$, of density at most $4\eta^2/\kappa^2$. Ignore classes $I$ of density $s_I=|I|/n$ below $\delta_0/(2|\mathcal I|)$. They have total density at most $\delta_0/2$. Multiply (2) by $1/s_I$ and sum over the retained classes. The weighted count is at least $\delta_0^2/4-o(1)$ by Cauchy–Schwarz. By (3) and symmetry the cost in this count of deleting pairs with either cross in $U$ is at most
$$
                    8C_0\eta^2/\kappa^2+o(1).
$$
Choose $\eta$ initially so that this is at most $\delta_0^2/8+o(1)$. Both values of $W$ on the retained crosses are at least $\kappa/2$. Since the weights including $1/s_I$ are now bounded for the chosen $j$, this gives $\Lambda(W,W;1_D,1_D)\gg1$, a contradiction.

## Weights from characters

In the applications take a fixed list $\chi_1,\ldots,\chi_j$ of characters on a finite abelian group $G$. On the circle $\mathbb R/\mathbb Z$ use a triangular bump at zero supported at distance at most $\min(\rho,1/4)$. Normalize it to integral one. Its Fourier coefficients are nonnegative and absolutely summable, since it is the convolution of a normalized interval with its reflection. Evaluate the bump on the arguments in turns of the $\chi_i(g)$ and multiply the $j$ values. Divide the product by its mean on $G$. This mean is at least one, since the nonnegative Fourier expansion includes the product of the constant terms. The resulting even function has an expansion
$$
                     P(g)=\sum_\chi b_\chi\chi(g),
          \qquad b_\chi\ge0,\quad b_1=1,\quad
          b_{\bar\chi}=b_\chi,\quad \sum_\chi b_\chi=O_{j,\rho}(1).
$$
In additive notation evenness means $P(g)=P(-g)$, and in multiplicative notation it means $P(g)=P(g^{-1})$. Repeated or dependent characters are allowed. The estimates below hold for each individual frequency with uniform errors, so the bound for the sum of coefficients suffices. For an empty list take $P=1$.

## Affine maps

Let $X=Y=\mathbb F_p$ with $p$ prime. Take $p_zx=a_zx+b_z$ with $a_z\ne0$, and largest slope mass $o(1)$. Use the phases $e(txy)$, $t\in\mathbb F_p$, where $e(t)=\exp(2\pi i t/p)$. Take $P$ from the additive characters $e(t_j\,\cdot)$ on the phase list. With $y=p_zx$ and $v=p_zu$, put
$$
                  w_z(x,u)=P((u-x)y)\,P((u-x)v).
$$
The symmetry and support condition (1) follow from evenness and the definition of the phases.

Expand the two factors with frequencies $k,l$. The exponent is
$$
       k(u-x)(a_z x+b_z)+l(u-x)(a_z u+b_z).
$$
For $k=l$ it is a difference of values of $k(a_z t^2+2b_z t)$ at $u$ and $x$. This gives a nonnegative contribution to (2) at each $z$, with the term $k=l=0$ giving exactly the main term. For $k\ne l$ the coefficient of $ux$ is nonzero, so the average against any separate bounded weights on $x,u$ is at most $1/\sqrt p$ in modulus by character orthogonality and Cauchy–Schwarz. This proves (2).

For (3) retain the condition $u\in I$ but drop $u\in M_z$ by nonnegativity. For fixed $y$ sum over pairs $(x,z)$ with $x\in M_z\cap I$, $y=p_z x$. They have distinct $x$ by disjointness of marks, and distinct $z$ by the bijections. We need an upper bound on
$$
             \frac1r\sum_{(x,z)} w_z(x,u)                         \tag{4}
$$
tested against $1_U(u,y)1_I(u)$ and averaged over uniform $y,u$. Indeed changing the sum in $x$ to a sum in $y$ for each $z$ gives this normalization.

At fixed $y,k,l$ with $l\ne0$, the summands in the character expansion are quadratic phases in $u$ with leading coefficient $l a_z$. The mean square of their sum divided by $r$ in (4), that is the square with normalization $1/r^2$, is $o(1)$ over $u$. Pairs of identical leading coefficient are $o(r^2)$ by the slope hypothesis. Otherwise the inner average has modulus $1/\sqrt p$ by the quadratic Gauss sum bound, which follows by squaring and differencing since $p$ is odd for large indices. This disposes of all terms with $l\ne0$.

For $l=0$ sum the first factor back to $P$. The contribution to (4) is at most
$$
                      \frac1r\sum_{x\in I} P((u-x)y)
                           =\frac{|I|}{r}+o_{L^1(u,y)}(1).
$$
Indeed for $k\ne0$ the term with $e(k(u-x)y)$ has mean square $|I|/r^2$ by averaging over $y$. This proves (3) with $C_0$ any fixed upper bound on $p/r$.

Consequently [the estimate for the invariant frequencies](affine-invariants.md) and this criterion rule out positive density of rainbow selections whenever the distinct affine parameters satisfy (1) of [the spectral lemma](affine-spectrum.md). The complementary case of a rich line of parameters reduces to a group table, as explained in [the projective application](projective-swaps.md).

## Projective involutions

Now $X=Y=\mathbb P^1(\mathbb F_p)$, $p$ a growing odd prime, $n=p+1$. Suppose the maps are distinct projective involutions, excluding the identity. Represent each by
$$
      p_z x=\frac{a_zx+b_z}{c_zx-a_z},\qquad
      Q_z(t)=c_z t^2-2a_z t-b_z .
$$
Indeed the matrix of a nonscalar projective involution has trace zero by Cayley–Hamilton. The homogeneous quadratic associated to $Q_z$ has two distinct roots on the projective line over the algebraic closure, by invertibility. It determines the involution, since $2$ is invertible. We may delete the bounded number of marks for each $z$ with an infinity coordinate or $p_zx=x$.

The phases are $\chi(x-y)$ on finite unequal coordinates for all multiplicative characters of $\mathbb F_p^\times$. Set them to one on the remaining cells. Use the multiplicative function $P$ above. For $x,u$ with finite nonfixed graphs put $y=p_z x,v=p_z u$ and
$$
       w_z(x,u)=P\left(\frac{u-y}{x-y}\right)
                 P\left(\frac{x-v}{u-v}\right).
$$
Take weight zero if a numerator vanishes or if a graph is exceptional. These weights are symmetric and obey (1). The two arguments simplify to
$$
       \frac{H_z(x,u)}{Q_z(x)},\qquad \frac{H_z(x,u)}{Q_z(u)},
       \qquad H_z(x,u)=c_zxu-a_z(x+u)-b_z .
$$

In the character expansion with $\chi,\psi$, terms with $\chi\psi=1$ are nonnegative after summation in (2), up to a cost $O(1/p)$ for the excluded numerator zeros. Indeed they factor as conjugate weights in $x$ and $u$. This includes the constant term giving the main term. For a nontrivial $\chi\psi$, its value on $H_z(x,u)$ is a factor depending on $x$ times $(\chi\psi)(u-p_z x)$, extending nontrivial characters by zero at zero. This last matrix has normalized operator norm $O(p^{-1/2})$ on the finite nonexceptional coordinates. Its distinct rows have inner product $-1/p$ with normalization $1/p$, by taking the ratio of two linear factors, and diagonal inner products are $(p-1)/p$. We use here the unrestricted $u$ on the finite line before restricting to the sets in the test. This proves (2).

For (3) use (4) with finite $u,y$ as for the affine case. Apart from the excluded $u$ (at most a fixed number per pair), the summand for $\chi,\psi$ is a constant of modulus one depending on $x,z$ times
$$
                  (\chi\psi)(u-y)\ \overline{\psi(Q_z(u))}.
$$
If $\psi$ is nontrivial these terms average to $o(1)$ in $L^2(u)$ at fixed $y$. In fact after squaring, distinct $z,z'$ give inner averages of size $O(p^{-1/2})$. The common $(\chi\psi)(u-y)$ drops out, and the character on $Q_z/Q_{z'}$ has this bound by the Weil estimate. Explicitly for order $m>1$ of $\psi$ use $Q_z Q_{z'}^{m-1}$, with at most four distinct roots. Some finite root lies in just one of the two quadratics since their projective root sets differ. Its multiplicity is $1$ or $m-1$, so the polynomial is no constant times an $m$th power. See Lidl and Niederreiter, *Finite Fields*, Theorem 5.41. Changes at a bounded number of points cost $O(1/p)$, and equal indices have total weight $O(1/r)$.

For $\psi=1$, after recombining the first factor use the upper bound
$$
               \frac1r\sum_{x\in I,\ x\ne y,\infty}
                          P\left(\frac{u-y}{x-y}\right)
                      \le \frac{|I|}{r}+o_{L^1(u,y)}(1)
$$
outside $u=y$. Here the notation excludes both $x=y$ and $x=\infty$. Each nonconstant term has mean square $O(p/r^2)$ by the same orthogonality of translates of a nontrivial multiplicative character, this time in $y$. Exceptional $u$ discarded at individual summands have total normalized cost $O_{j,\rho}(1/p)$. This proves (3) with $C_0$ any fixed upper bound on $n/r$.

## The constant phase alone

When the only test phase needed is 1, use $w_z=1$. Then (2) is exact and (3) follows by discarding $u\in M_z$, changing variables to $y=p_z x$, and noting that for each $y$ at most $|I|$ terms from $x\in I\cap M_z$ remain. The same row normalization works in all three cases.
