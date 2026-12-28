# Projective transformations over arbitrary finite fields

28 December 2026. A restricted result for Erdős problem 810.

**Theorem.** Let $F$ range over finite fields of orders $q\to\infty$. Identify both sides of a square array with $\mathbb P^1(F)$. Suppose there are $O(q)$ symbols and that for each symbol $z$ its cells lie on the graph of some $p_z\in\operatorname{PGL}_2(F)$. If every filled rectangle has four distinct symbols then there are $o(q^2)$ occupied cells.

As in [the prime field result](projective-swaps.md), the list and the selection on each graph are arbitrary. A bounded number of graphs per symbol is also allowed by splitting symbols. The same holds for a bounded number of different field automorphisms in semilinear maps, by first separating the lists and changing one coordinate. The proof below does not address unboundedly many different automorphisms or general permutations.

We use three earlier arguments. The [affine theorem](affine-extensions.md) treats the case of one prescribed image. Its local translation lemma will also apply on sublists much smaller than the board. The [mixing argument](projective-pairs.md) works over all finite fields with one addition, given below. Finally the [metric return criterion](../team/810/orquestador/retorno_metrico.md) handles involutions even when the action exchanging the two coordinates involves a field automorphism.

## Mixing and the two alternatives

We record the details with a field $E$ of size $s\to\infty$, which will sometimes be a subfield of $F$. Put $S=\operatorname{PSL}_2(E)$. In the lemma on [mixing in one or two groups](projective-pairs.md) replace the growing prime by $s$. Thus the largest projected atom of a symmetric probability measure on $S$ or $S^2$ must be $O(1/s)$ and its mass on every coset of every proper subgroup must be $o(1)$ uniformly. The conclusion that the average has norm $o(1)$ off the invariants still holds.

Here is the addition to the proof. In the step on discarding exceptional products, after the two families of lines through the identity and rational point stabilizers, take the intersections with $S$ of the conjugates of $\operatorname{PGL}_2(E_0)$ for each proper subfield $E_0$ of index $k=[E:E_0]$ with $2\le k\le 6$. Use conjugation in $\operatorname{PGL}_2(E)$ and treat each $k$ separately. For a fixed $k$ two different such groups intersect inside at most two cosets of a group of the first family. Indeed the full conjugates are fixed subgroups of the maps
$$
     x\longmapsto z_g \varphi(x) z_g^{-1},\qquad
     z_g=g\varphi(g)^{-1},
$$
where $\varphi$ raises entries to the power $|E_0|$. Distinct groups give distinct $z_g$, so their intersection centralizes a nonidentity projective matrix. Its projective centralizer is covered by at most two translates of the invertible part of the linear span of that matrix and the identity, by the determinant constraint and the two-dimensional linear centralizer. Intersecting with $S$ preserves this covering by the corresponding cosets in $S$. The groups in this new step are nontrivial and proper for large $s$, so have proper normalizers by simplicity. For $k>6$ use the original projected atom bound and the order $<s^{3/k}$ directly, also valid for the restricted convolution laws. This completes the list by [Dickson's classification](https://arxiv.org/abs/math/0703685v1), as detailed in [the subgroup argument](projective-operator.md). There are boundedly many additional steps before processing the graphs of automorphisms. The product growth and Fourier proof uses only simplicity, the same centralizer bound, the representation dimension bound $(s-1)/2$ and the product theorem over finite fields. All are valid in this setting.

Suppose now that a list of $r\gg s$ distinct maps in $\operatorname{PGL}_2(E)$ has uniform mass $o(1)$ on all cosets of proper subgroups of $S$, allowing cosets in the full projective group. Keep one determinant class and translate to take the list inside $S$. Let
$$
  R_z(x,y)=(p_z^{-1}y,p_zx)
$$
on the board and let $T$ average simultaneous pullbacks by $R_z$ on two cells. The action can be on the whole projective line over $E$ or on the points of degree two over $E$. The latter set is preserved by $S$. By the same calculation as [over prime fields](projective-swaps.md), $T^2$ averages products of the form
$$
        (p_j^{-1},p_j)(p_i^{-1},p_i)^{-1}
$$
acting on respective row and column coordinates, with independent uniform $i,j$. Each projection has largest atom $O(1/s)$ and uniformly vanishing mass on proper subgroup cosets. If the joint law also has vanishing proper coset masses, then $T^2$ is within $o(1)$ in operator norm of the independent $S\times S$ projection.

Otherwise, after a further positive restriction and a common change of row coordinates, we have maps $h_z=p_zp_0^{-1}$ in $S$ with
$$
                   h_z^{-1}=\beta(h_z),\qquad \beta^2=1             \tag{1}
$$
for an automorphism $\beta$ of $S$. Indeed the subgroup must surject onto both factors and so is a graph, by simplicity. Fix one index to get a positive fraction of $(p_z^{-1},p_z)$ in one coset, and take $(p_0^{-1},p_0)$ in it. Left multiplication by its inverse gives $p_0^{-1}p_z=\alpha(p_0p_z^{-1})$ for some automorphism $\alpha$. Conjugating by $p_0$ and inverting gives (1) with $\beta$ the composition of $\alpha$ with that conjugation on the output. The square fixes all $h_z$, which generate $S$ by the coset hypothesis.

Every such $\beta$ is implemented by a permutation $w$ of the projective line over $E$. In fact it permutes the Sylow subgroups for the defining prime, which are the translation groups based at the respective points. The resulting permutation intertwines the faithful action of $S$ with its transform by $\beta$. In particular $w^2=1$. Also $w$ is semilinear. After composing with a projective map make it fix $\infty,0,1$. It normalizes the translations and the square dilations, so is additive on $E$ and satisfies $w(ax)=w(a)w(x)$ for every nonzero square $a$, by evaluating the conjugate dilation at 1. This identity extends to every $a$ by additivity since in odd characteristic every element is a difference of two squares, and in even characteristic all elements are squares. Undo the projective change. Consequently the original $w$ is a projective map composed with a field automorphism whose square is the identity.

## Independent mixing

Write $n$ for the size of the set on which $S$ acts. In the alternative of independent mixing assume $r\asymp n$ and the action transitive. Write $D_z$ for the marked rows of symbol $z$ and $A$ for the union of the marks. We claim these marks cannot be both dense and rainbow. Use the cut norm given by the supremum of the absolute average against two separate complex multipliers of modulus at most one. For real functions of absolute value at most one set
$$
  \Lambda(B,C;D,L)=\mathbb E_{z,x,u} B(x,p_z u)C(u,p_z x)D(x,z)L(u,z),
  \qquad
  F_B(x,x',y,y')=B(x,y)B(x',y)B(x,y')B(x',y').
$$
The [two Cauchy inequalities](two-swap-paths.md) give
$$
   |\Lambda(B,C;D,L)|^8\le\|T F_B\|_2^2
                      =\|\Pi F_B\|_2^2+o(1)
$$
where $\Pi$ averages independent group elements on the rows and columns. If $\|B\|_\square=o(1)$ in cut norm then $\|\Pi F_B\|_2=o(1)$. To see this it suffices to project in the rows alone. For fixed $y,y'$ put $c(x)=B(x,y)B(x,y')$. The squared norm of the projected function $c(x)c(x')$ equals
$$
   \mathbb E_{g\in S}\left|\mathbb E_x c(x)c(gx)\right|^2
                  \le |\mathbb E c|^4 + 2/(s-1).
$$
Indeed subtract the mean and use Schur orthogonality on the mean-zero representation, as in [the pair calculation](../team/810/obstruccion/mezcla.md). The average over $y,y'$ of $|\mathbb E c|^2$ is at most the cut norm, by fixing one row and one column in the expansion. Thus the [phase return criterion with only the constant phase](phase-return.md) gives
$$
       \Lambda(A,A;1_D,1_D)\gg1
$$
if $A$ has positive density. A rainbow selection has this average at most $1/n$.


## The subfield case

Assume a sequence contradicts the theorem and restrict to $\asymp q$ distinct maps with at least $\delta q$ marks each, for a fixed $\delta>0$. This is possible by averaging and by bounded multiplicity among the maps supporting that many disjoint cells. Discarding all other cells preserves the rectangle condition. We can also apply common projective changes separately on the two sides.

Suppose a positive fraction lies in a coset of a conjugate of $\operatorname{PGL}_2(E)$ for a proper subfield $E$ of $F$. Move that fraction to the subgroup. Its order $s^3-s$ leaves only the cases $q=s^3$ and $q=s^2$ on subsequences.

For $q=s^3$, the projective group over $E$ acts regularly on the $s^3-s$ points outside its own line. No nonidentity projective map fixes a point of degree three by the quadratic fixed point equation. Dropping the $s+1$ points of the small line on either side keeps positive density. In group coordinates each cell has its symbol specified by $yx^{-1}$. Invert the row coordinate and interchange the two sides to obtain a dense part of a group table, contrary to [Solymosi, Theorem 5](https://arxiv.org/abs/1309.0133).

For $q=s^2$, discard the small line to work on the $s^2-s$ points of degree two. Here $S$ acts transitively. The full projective group already contains a regular action by the maps $x\mapsto ax+b$ with $a,b\in E$, $a\ne0$, as is seen by fixing any basis $1,\theta$ of $F$ over $E$. Each point stabilizer in the full group has representatives with every determinant in $E^\times$. Indeed for $\xi\in F\setminus E$, the matrices fixing the line of $(\xi,1)$ can be taken with eigenvalues $u,u^s$ on $(\xi,1),(\xi^s,1)$, respectively, for any $u\in F^\times$. They have entries in $E$ by Frobenius invariance, and their determinants are the norms of $u$. This proves transitivity also in odd characteristic.

If a positive fraction of maps sends one given point of the small line to another, change coordinates to send those points to infinity and apply the [affine theorem](affine-extensions.md) on $F$, restoring unused rows and columns as empty if necessary. Otherwise all proper coset masses for $S$ tend uniformly to zero. The other possibilities on Dickson's list have size $O(s^{3/2})$, whereas our list has size comparable to $s^2$. Apply the two alternatives. Independent mixing was ruled out above. In (1), fix a point $a$ of the small line. For all but $o(r)$ indices the value $b=h_z(a)$ is different from $w(a)$, by the point-image hypothesis. One such $b$ occurs at least $c s$ times for some fixed $c>0$. Each of these maps satisfies
$$
                       h_z(a)=b,\qquad h_z(w b)=w a.
$$
This follows by applying $h_z^{-1}=w h_z w$ to $b$. The two arguments are distinct, as are the two values. Use separate projective changes over $E$ sending the arguments and the values in order to $0,\infty$. These $\gg s$ distinct maps now have the form $x\mapsto t x$, $t\in E^\times$.

Although this last list may be a vanishing fraction of the original one, each of its maps still carries $\gg q$ marks on $F^\times$. Its multipliers form a set $B$ of size $\gg s$ with $|BB|\le s-1$. The [local translation lemma](affine-extensions.md) in the multiplicative group of $F$ contradicts the rainbow property. This is the use of the second prescribed image in (1). We did not have to extend the permutation $w$ to the points of degree two.

## The full field and the diagonal action

We can now suppose $E=F$ and there is no concentration on any subfield coset. A positive fraction of maps sending a point to a point was treated by the affine theorem. Concentration in a coset of a torus reduces to an abelian group table using the regular orbit of the full torus, as in [the prime field proof](projective-swaps.md). The argument there works unchanged, using the quadratic extension for the nonsplit torus. Dihedral normalizers are covered by two such cosets. Bounded order subgroups cannot contain a positive fraction. Thus we again have the hypotheses for the two alternatives.

Independent mixing was ruled out above. In (1) relabel the columns to replace $h_z$ by $p_z=w h_z$. Now all the $p_z$ are involutions with the same field automorphism $\sigma$ in their semilinear expressions. Drop a possible identity. Products of two swaps act through the diagonal copy of $S$, since on both coordinates the product is $p_j p_i=h_j^{-1}h_i$. This law has uniformly vanishing mass on proper cosets and largest atom $O(1/q)$. By mixing in a single group, $T^2$ is within $o(1)$ in operator norm of the diagonal invariant projection $\Pi$.

For each multiplicative character $\chi$ of $F^\times$ define a phase
$$
           \phi_\chi(x,y)=\chi(x-y)
$$
on distinct finite entries, and set it to one elsewhere. Then
$$
       \max_\chi \|B\phi_\chi\|_\square=o(1)
            \quad\Longrightarrow\quad \|\Pi F_B\|_2=o(1).          \tag{2}
$$
This is the [cross ratio calculation](projective-swaps.md) with $p$ replaced by $q$. In odd characteristic the determinant square class of the triple and the cross ratio again determine the orbit, and the same character sums apply. In even characteristic $S$ is the full projective group. Only the cross ratio remains, uniform on $F^\times\setminus\{1\}$ for four distinct points. For clarity, write
$$
    a_\chi=\mathbb E_{x,x'\in F}
       \left|\mathbb E_{y\in F}B(x,y)B(x',y)\chi(x-y)\overline{\chi(x'-y)}\right|^2
$$
with all characters extended by zero at zero in this formula. Then $\sum_\chi a_\chi\le 2$ by orthogonality, since cross ratio one for four nonzero differences forces $x=x'$ or $y=y'$. Also $\max_\chi a_\chi=o(1)$ by fixing one row and column in the expansion. Extend the conditional mean of $F_B$ on the cross ratio to zero at 1. Its Fourier coefficients are bounded in modulus by $a_\chi+O(1/q)$ by expansion and deleting repeated or infinite coordinates. Their squared sum is $o(1)$. This proves (2) also in characteristic two. The two Cauchy inequalities give the detection condition for $\Lambda$ from (2).

## Returning to the characters for semilinear involutions

Write $\bar x=\sigma(x)$, allowing $\sigma=1$. For a single map use the notation
$$
   p_z x=\frac{a\bar x+b}{c\bar x+d},\qquad
   M=\begin{pmatrix}a&b\\ c&d\end{pmatrix},\qquad
   H_z(u,x)=cu\bar x+du-a\bar x-b.
$$
Since $M\overline M$ is scalar, $\overline M$ is a nonzero scalar multiple $\lambda_z$ of the adjugate of $M$. Consequently
$$
                 \overline{H_z(u,x)}=-\lambda_z H_z(x,u).          \tag{3}
$$
Remove marks with an infinite coordinate or a fixed point of the map. This costs $o(q^2)$ since $\sigma$ is trivial or the involution of the quadratic extension of the fixed field. The fixed point equation on finite points is a nonzero polynomial of degree at most $\sqrt q+1$ in the second case, and of degree at most two in the first. Keep $A$ unchanged for testing the two crosses, using only the retained marks for the diagonal.

Take any bounded list of phases and close it under $\chi\mapsto\chi\circ\sigma$, at most doubling its length. Put $g(t)=(\chi(t))_\chi$ on $F^\times$, with the maximum angular metric on this fixed-dimensional torus. Use the cell labels $(\phi_\chi)_\chi$. For retained rows $x,u$ of one map with $H_z(u,x)\ne0$, the distance between the labels at $(u,p_zx)$ and $(x,p_zx)$ is
$$
                       d(g(H_z(u,x)),g(H_z(x,x))),
$$
because the common denominator cancels. In the reverse direction it is
$$
                       d(g(H_z(x,u)),g(H_z(u,u))).
$$
The transformation on the torus from (3) is a coordinate permutation followed by multiplication by the fixed vector $g(-1/\lambda_z)$, hence an isometry. It takes $g(H_z(u,x))$ to $g(H_z(x,u))$ and fixes each $g(H_z(x,x))$. Thus the difference of the distances is at most
$$
                       d(g(H_z(x,x)),g(H_z(u,u))).
$$
The pairs with a zero numerator have proportion $O(1/q)$ since at fixed $x,z$ there is at most one $u=p_zx$.

For any $\epsilon>0$ partition the torus into a bounded number of sets of diameter at most $\epsilon$ and use the part of $g(H_z(x,x))$ as the type of the mark. The mass retained is bounded below independently of the list and of $\epsilon$. In applying [the phase detection corollary of the metric return criterion](../team/810/orquestador/retorno_metrico.md), use as admissible lists the closed lists just described. This suffices since at each failed cut test one can add both the witnessing phase and its companion to the partition, with the same energy gain lower bound and the boundary budget summed over the enlarged list. Repetitions and padding by the trivial character allow a fixed dimension on any such sequence. The metric criterion now gives $\Lambda(A,A;1_D,1_D)\gg1$, contradicting the rainbow property. This completes the proof.

## Finite checks

The [integer calculation](../experiments/projective_extensions.py) enumerates projective involutions over six small fields and their semilinear counterparts for quadratic extensions. Distances are measured in units of $1/(q-1)$ turns using discrete logarithms. It checks that the ratio $H_z(x,u)/\overline{H_z(u,x)}$ in (3) is constant on the retained pairs with nonzero numerator, the comparison of the two distances for all nontrivial characters and the possible failure without the conjugate character. For example, [the output](../outputs/projective-extensions.txt) for $q=9$ with the nontrivial twist records 1,152 failures of the latter shortcut in 4,032 tests. It also checks the actions on degree two and three points, and the second prescribed image for ordinary and field-twisted inversion in the small group. These finite computations do not test the asymptotic mixing or return statements.
