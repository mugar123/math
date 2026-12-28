# Arbitrary selections on lines and projective transformations

28 December 2026. A restricted result for Erdős problem 810.

**Theorem.** Let $p\to\infty$ through primes. In a partially filled square with rows and columns identified with $\mathbb P^1(\mathbb F_p)$, suppose every symbol $z$ is supported on part of the graph
$$
                  y=p_z x=\frac{a_zx+b_z}{c_zx+d_z},
                  \qquad a_zd_z-b_zc_z\ne0 .
$$
If the number of symbols is $O(p)$ and every completely filled rectangle has four different symbols then the number of filled cells is $o(p^2)$.

The list of transformations and the selection inside each graph are arbitrary. In particular this covers affine bijections on a board of prime order by adjoining a point at infinity. It is the **symbol** that specifies a transformation from rows to columns. The [earlier result on linear group actions](linear-two.md) deals with transformations prescribed by the rows and a disjointness condition on whole sets. The [theorem on definable squares](two-swap-paths.md) imposes joint definability and an additional hypothesis on paths. Neither condition is imposed here. There is no known reduction of the general problem to the maps in this theorem.

**Corollary for lines.** One can also allow arbitrary affine lines, including horizontal and vertical ones. If the sizes of the horizontal symbols are $m_i$, then $\sum_i\binom{m_i}{2}\le\binom p2$. Indeed no pair of columns can occur twice among these contributions, as it would give a repeated symbol in a filled rectangle or duplicate a cell. By Cauchy–Schwarz and the bound on the number of symbols, $\sum_i m_i=O(p^{3/2})$. The same holds for vertical symbols by transposing. Drop those cells and apply the theorem to the rest.

## Preliminary reductions

Argue by contradiction along a sequence with at least $\delta p^2$ marks for fixed $\delta>0$. By averaging, keep $\gg p$ symbols with $\gg p$ marks each. At most boundedly many of these have the same transformation, by disjointness inside its graph. Retain one per transformation. At every further restriction below keep a fixed positive fraction of the list and only the cells of those symbols. Use common projective changes of row and column coordinates freely, since they only relabel the board.

We will use the notation and criterion of [the phase return argument](phase-return.md). The sets $D_z$ are the marked rows of symbol $z$ and $A$ is the indicator of all remaining marks. The hypothesis gives
$$
                      \Lambda(A,A;1_D,1_D)\le 1/(p+1),           \tag{1}
$$
since a pair with distinct rows of a symbol and both crosses marked would give a forbidden rectangle. The same applies with denominator $p$ on the affine board. The criterion will contradict (1) once the appropriate phase tests have been verified.

If a fixed positive fraction of the maps are in a coset of a split or nonsplit torus or of the group of translations, first keep those maps and translate on the left. In these cases use the full group acting regularly on all but at most two points of the line. For translations use the finite points, and for dilations use the nonzero finite points. The full nonsplit torus can be realized by multiplication in $\mathbb F_{p^2}^\times$ modulo base-field scalars on the one-dimensional base-field subspaces, also a regular action. Discard the exceptional points. Within this orbit a cell $(x,y)$ has symbol determined by $yx^{-1}$ in group coordinates. After inversion of the rows it gives a positive-density subset of an abelian group table with no repeated diagonal in a filled rectangle. This contradicts [Solymosi, Theorem 5](https://arxiv.org/abs/1309.0133).

If a fixed positive fraction sends a given point to a given point, keep it and send those two points to infinity. After dropping infinity the transformations are affine, say $p_z x=a_zx+b_z$. If the parameter pairs have a fixed positive fraction on one line, a vertical line gives parallel maps and hence a coset of translations. Any other such line gives maps sending one fixed finite point to another, hence after translations a list of dilations. Both were treated above. Otherwise the [spectral bound](affine-spectrum.md) and [invariant frequency argument](affine-invariants.md) give the first assumption of the phase return criterion with phases $e(txy)$. Its second assumption is proved in the affine section of [that criterion](phase-return.md). This rules out the affine case.

## The two group actions

Keep a single square class of determinants and translate on the left to take $p_z\in S=\operatorname{PSL}_2(p)$. By [Dickson's list as recorded by Giudici](https://arxiv.org/abs/math/0703685v1), the cases just treated allow us to assume that the uniform law on this list gives mass $o(1)$ to every coset of every proper subgroup of $S$, uniformly. Indeed point stabilizers and dihedral normalizers were treated above, bounded order subgroups cannot house a positive fraction of the distinct maps, and a prime field has no proper subfield.

Write $T$ for the mean pullback on ordered pairs of cells by
$$
      R_z(x,y)=(p_z^{-1}y,p_zx)
$$
acting on both cells at once. The square of $T$ is the averaging operator for the law of products
$$
          (p_j^{-1}p_i,p_jp_i^{-1})
             =(p_j^{-1},p_j)(p_i^{-1},p_i)^{-1}
$$
on the two coordinates, with $i,j$ independent. This is a symmetric law on $S\times S$, with largest projected atoms $O(1/p)$ and projected coset masses $o(1)$, by conditioning on the second factor.

There are two cases.

* If the product law gives mass $o(1)$ uniformly to all proper subgroup cosets, the [mixing lemma](projective-pairs.md) shows that $T^2$ is within $o(1)$ in operator norm of the projection onto $S\times S$ invariants.
* Otherwise, on a subsequence some coset of a graph of an automorphism receives a fixed positive mass, since these are the only proper subgroups surjecting to both factors. Fixing $i$ and conjugating the subgroup if needed gives a fixed positive fraction of the $(p_j^{-1},p_j)$ in a single such coset. Choose a representative $(p_0^{-1},p_0)$ from these points and multiply its inverse on the left. Thus for an automorphism $\alpha$ we have $p_0^{-1}p_j=\alpha(p_0p_j^{-1})$. Put $h_j=p_j p_0^{-1}$. These satisfy $h_j^{-1}=\beta(h_j)$ for one automorphism $\beta$ of $S$. We have kept a positive fraction of a list with vanishing proper coset masses, so the $h_j$ generate $S$ and $\beta^2=1$.

Over a prime field every automorphism of $S$ is conjugation by some $w\in\operatorname{PGL}_2(p)$. Here is a direct check. The Sylow $p$-subgroups correspond to points on the line via their unique fixed points. Indeed the translation group at infinity has order $p$, its normalizer is the point stabilizer, and the conjugates give the $p+1$ points. The resulting permutation of the line by an automorphism implements it by conjugation since the action is faithful. Composing with an element of the projective group, make that permutation fix $\infty,0,1$. It normalizes the translations, so acts additively on the prime field and fixes 1. It is the identity. The centralizer of $S$ on the line is trivial by double transitivity. Thus $w^2=1$ for the $\beta$ in the second case.

Relabel to replace $p_j$ by $w p_j p_0^{-1}=w h_j$, a projective involution. Discard a possible identity. With these new maps $T^2$ acts through the diagonal copy of $S$, since a product of two swaps now acts by the same map on rows and columns. Its law there has vanishing proper coset masses and largest atom $O(1/p)$, again by conditioning, since conjugation by $w$ preserves $S$. The [mixing lemma](projective-pairs.md) approximates $T^2$ by the projection onto these diagonal invariants.

## Testing the projections

For $F_B$ as in [the invariant frequency argument](affine-invariants.md), two applications of Cauchy–Schwarz as in [the simultaneous swap argument](two-swap-paths.md) give
$$
      |\Lambda(B,C;D,E)|^4\le\langle F_B,TF_C\rangle
                \le\|TF_B\|_2,\qquad
      \|TF_B\|_2^2=\|\Pi F_B\|_2^2+o(1),
$$
where $\Pi$ is the respective invariant projection. We take $B$ real of absolute value at most one.

In the first case $S$ acts doubly transitively on the projective line, as the stabilizer at infinity includes all translations. Thus on all pairs outside $x=x'$ or $y=y'$ the projection for $S\times S$ is constant. The excluded pairs have proportion $O(1/p)$, and the mean of $F_B$ is bounded by the cut norm of $B$ by fixing $x',y'$. This gives the first assumption of [the phase return criterion](phase-return.md) with the constant phase alone. Its second assumption holds as shown there.

In the second case the diagonal action preserves the cross ratio. For pairwise distinct finite points put
$$
  t=\frac{(x-y)(x'-y')}{(x-y')(x'-y)},\qquad
  \epsilon=\chi_2((x-x')(x-y)(x'-y)),
$$
where $\chi_2$ is the quadratic character. The two quantities together specify the orbit. Indeed there is a unique projective map taking one ordered triple of distinct points to another. It takes the fourth points to one another precisely when $t$ agrees, and changes $\epsilon$ by the quadratic character of its determinant, by the formula for a difference of two images. The same invariants can be used on projective points by writing differences as determinants of two homogeneous representatives. The factors from rescaling occur with even exponents in $\epsilon$. On the uniform ordered quadruples of pairwise distinct points these labels are uniform on $(\mathbb F_p^\times\setminus\{1\})\times\{\pm1\}$, since each orbit has size $|S|$ and both signs occur for each cross ratio.

Use as phases all $\chi(x-y)$ on finite unequal coordinates, with value one otherwise, for multiplicative characters $\chi$. Suppose $\sigma(B)=o(1)$ for these tests. Set
$$
     K_\chi(x,x')=\mathbb E_y B(x,y)B(x',y)\chi(x-y)\overline{\chi(x'-y)},
         \qquad a_\chi=\mathbb E_{x,x'}|K_\chi(x,x')|^2 .
$$
Here expectations are on the finite line and even the trivial character is extended by zero at zero. By the cut norm test after fixing a row and a column, $\max_\chi a_\chi\le\sigma(B)+O(1/p)=o(1)$. Also
$$
                           \sum_\chi a_\chi\le2.
$$
Indeed expand and use character orthogonality. When the four differences are nonzero only $t=1$ contributes, which requires $x=x'$ or $y=y'$.

Expand the conditional mean of $F_B$ on these orbits in characters of $\mathbb F_p^\times\times\{\pm1\}$, giving it value zero at $t=1$. The Fourier coefficients against $\chi(t)$ and $\chi(t)\epsilon$, in modulus, are bounded respectively by
$$
                          a_\chi+O(1/p),\qquad
                  \sqrt{a_\chi a_{\chi\chi_2}}+O(1/p).
$$
For the first bound expand the squared modulus defining $a_\chi$. For the second, the extra factors in $y$ change the first inner sum to $K_{\chi\chi_2}$ and the sum in $y'$ stays $\overline{K_\chi}$. The factor $\chi_2(x-x')$ has modulus at most one. Apply Cauchy–Schwarz. Complex conjugation conventions do not affect the bounds since $B$ is real. Repeated coordinates, infinite coordinates and the measure normalization cost $O(1/p)$ per coefficient.

By Parseval the squared norm is $o(1)$, since $\sum_\chi a_\chi^2\le2\max_\chi a_\chi$ and $\sum_\chi a_\chi a_{\chi\chi_2}$ has the same upper bound. The omitted repeated-coordinate orbits contribute $O(1/p)$. Hence $\|\Pi F_B\|_2=o(1)$ in this case too. This proves the first assumption of [the phase return criterion](phase-return.md), and its section on projective involutions proves the second. In every case (1) is impossible. This completes the proof.
