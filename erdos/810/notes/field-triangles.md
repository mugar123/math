# Pair tests for a definable function of three variables

28 December 2026. A form of algebraic hypergraph regularity for use with two simultaneous swaps. We spell out the passage to finite covers. The fact that the choices of sheets need only be made on **individual vertices** matters for the application.

The method is closely related to [Chevalier and Levi, *An Algebraic Hypergraph Regularity Lemma*](https://arxiv.org/abs/2204.01158v2), especially their refinement by splitting fields and the sections in Section 5.3. We give an argument for the particular tests needed here using ordinary function fields, Kiefe's theorem and Lang–Weil. We make no claim to the general hypergraph regularity result. In particular we do not assert that all partition classes downstairs can be chosen definably.

## Statement

Let $x,y,z$ run independently and uniformly over $\mathbb F_q^{d_1},\mathbb F_q^{d_2},\mathbb F_q^{d_3}$, respectively, in fixed positive dimensions. Let $F(x,y,z)$ be the indicator of a uniformly definable relation in the language of rings, with parameters allowed. We work along a nonprincipal ultrafilter on a sequence $q\to\infty$. All bounds below are for an ultrafilter-large set of indices, and $o(1)$ denotes convergence along that ultrafilter. Finitely many such statements can be used at once.

For each of the three vertex sets take a uniformly definable finite cover, by which we mean a uniformly definable set of tuples over each vertex with nonzero cardinality bounded by a fixed constant. Include the original vertex in the tuple. Write $a(x),b(y),c(z)$ for choices of one lift per vertex. We do not require these sections to be definable. For a real matrix $B$ put
$$
             \|B\|_{\square}=
              \sup_{|r|,|s|\le1}|\mathbb E_{x,y}B(x,y)r(x)s(y)|.
$$

**Lemma.** One can choose such covers and a bounded list of uniformly definable pair predicates $J_i$ on the first two lifted vertex sets so that for **any** choices of sections, and arbitrary real $B,G,H$ of absolute value at most one,
$$
  \left|\mathbb E_{x,y,z} F(x,y,z)B(x,y)G(x,z)H(y,z)\right|
           \le C\max_i \|B(x,y)J_i(a(x),b(y))\|_{\square}+o(1).         \tag{1}
$$
The error is uniform over these choices. Extra bounded weights depending only on $z$ can be absorbed in $G$. For finitely many $F$ we can use products of their covers over each vertex and a common refinement of the pair predicates. One may use the resulting atoms in (1), at the cost of a bounded factor.

## Counting orderings of roots

Write $K$ for the ultraproduct of the base fields and $k$ for its algebraic closure, realized as the relative algebraic closure of $K$ in the ultraproduct of the algebraic closures. Denote by $\sigma$ the restriction of the coordinatewise $q$-power Frobenius to $k$. It fixes $K$. Every finite list of elements of $k$ lies in a fixed finite extension of $K$ and is represented in the corresponding finite extensions of the $\mathbb F_q$. This follows by factoring their minimal polynomials in a finite extension and applying Łoś's theorem, using the uniqueness of finite extensions of a given degree.

We first record a counting fact. Let $U$ be a list of independent indeterminates. Let $L/k(U)$ be the splitting field of a fixed finite list of separable polynomials over $K(U)$ in one further variable. List the distinct roots of each polynomial in some order, and write $\xi$ for the joint tuple. The geometric locus $V$ of $(U,\xi)$ over $k$ is irreducible. Over an open set of values of $U$, its projection is finite étale of degree
$$
                     |G|,\qquad G=\operatorname{Gal}(L/k(U)).
$$
The points above such a value are called lifts. The group $G$ acts simply transitively on them by reordering the roots. We exclude coincidences among the roots of any one separable polynomial and all poles of coefficients. For the empty list the cover is trivial.

Let $\Gamma$ be the set of automorphisms of $L$ fixing $U$ and inducing $\sigma$ on $k$. This is a coset of $G$. Indeed a lift of $\sigma$ exists by extending it to the algebraic closure with $U$ fixed and using the splitting fields. Each $\gamma\in\Gamma$ acts by a permutation $\pi_\gamma$ of the ordered root coordinates, in the convention $\gamma(\xi)=\pi_\gamma\xi$. Therefore
$$
                           V^\sigma=\pi_\gamma V.                 \tag{2}
$$
This follows by applying $\gamma$ to the equations at the generic point. For a base point $u$ over $\mathbb F_q$ in the open set and a lift $(u,\alpha)$, there is a unique label $\gamma\in\Gamma$ satisfying
$$
                         \alpha^{[q]}=\pi_\gamma\alpha,            \tag{3}
$$
where $[q]$ denotes entrywise $q$-th powers. Indeed the two sides are lifts on $V^\sigma$, and the right sides range over all $|G|$ lifts without repetition.

These assertions specialize along the ultrafilter. Here and below a single nonzero polynomial exclusion on the base suffices after combining a finite list of open conditions. For clarity, one can take a primitive element for the splitting field, write all root coordinates in that element and conversely, and clear the denominators and discriminants. The resulting open cover is isomorphic to an open in a hypersurface defined by an irreducible polynomial over $k$. Irreducibility of a polynomial in bounded degree passes to the algebraic closures of the factors by testing for factorizations. The equations of the maps, the degrees of the fibres, the root permutations and (2) all pass by the same finite description. A nonzero polynomial in the base variables over an extension field excludes only $O(q^{|U|-1})$ base points in $\mathbb F_q^{|U|}$.

For uniform $u$ and a uniform lift, the labels in (3) have distribution uniform up to $o(1)$. Here is a direct count. For a specified $\pi=\pi_\gamma$, choose an invertible matrix $A$ over a bounded extension with $A^{[q]}=\pi A$ on the root coordinates. On a cycle of length $m$ take the consecutive Frobenius images of a row consisting of an $\mathbb F_q$-basis of $\mathbb F_{q^m}$, in the order dictated by the cycle. This matrix is invertible since a nonzero linearized polynomial of degree at most $q^{m-1}$ cannot vanish on the entire span of the basis. In the coordinates $\alpha=A\beta$ the variety is Frobenius-stable by (2), and (3) asks precisely for rational coordinates $\beta$.

A Frobenius-stable variety descends to the base field. For the closure this also follows from taking a reduced row echelon basis of its equations of bounded degree, which is Frobenius-fixed by uniqueness. Exclusions can be made Frobenius-stable by taking all the boundedly many conjugates. The variety is geometrically irreducible of dimension $|U|$ and of bounded complexity. By the Lang–Weil estimate it gives $(1+o(1))q^{|U|}$ lifts of the specified label. See for instance [Tao, Lemma 26](https://arxiv.org/abs/1211.2894v4). This proves the counting fact.

All lifts and all label tests used here can be represented by ring formulas in bounded tuples over $\mathbb F_q$. Choose one common bounded extension containing the coefficients and the roots at the base points. The latter assertion follows from the bounded degrees of the specialized polynomials, whose coefficients at base points are in $\mathbb F_q$. Represent the extension in a field basis, using multiplication constants and the matrix of the $\mathbb F_q$-linear Frobenius as parameters. Thus (3) requires only fixed field operations on these tuples. This use of parameters also handles the coefficients of equations for individual geometric components.

## Splitting fields on faces

Use three vertex variables, meaning the three independent tuples of indeterminates. We will also use two copies of each vertex variable. A face is a nonempty collection of vertices containing at most one copy of each kind. For a face $s$ write $F_s=k(U_s)$ for the rational function field in its variables and $\Omega_s$ for its algebraic closure inside a fixed algebraic closure of the full rational function field. Products of fields below mean composita. For singletons the empty lower compositum is $k$.

We need an elementary intersection property. If a family of other faces $t$ contains no superset of $s$, then
$$
      \Omega_s\cap\prod_t\Omega_t
                   \ \subseteq\ \prod_{a\subsetneq s}\Omega_a .     \tag{4}
$$
In this formula include $\Omega_\varnothing=k$. To prove it, express an element of the intersection using finitely many elements algebraic over the various $F_t$. Specialize all variables outside $s$ to constants in $k$, fixing $\Omega_s$. Choose the constants so that the required coefficients in monic equations for those elements have no poles, and so that the expression being evaluated has no zero denominator. For the latter, include a monic equation over the full rational function field for the inverse of each nonzero denominator. Such choices are possible since only finitely many nonzero polynomials must avoid identically zero specialization and $k$ is infinite. More explicitly one may substitute a chosen constant plus a distinct formal variable for each outside variable and use a successive Laurent series valuation. It has residue field $\Omega_s$ on the rational function field over $\Omega_s$ and extends to its algebraic closure with the same residue field, since $\Omega_s$ is algebraically closed. The monic equations give integrality, also for the specified inverses. Each ingredient from $\Omega_t$ then has residue algebraic over $F_{s\cap t}$. The element on the left is unchanged. This gives (4).

By the quantifier reduction of Kiefe as in [the formal curve note](field-arcs.md), $F$ is, outside a negligible set, a Boolean combination of root tests for a finite list of separable polynomials over $K(x,y,z)$. Indeed the first-order reduction holds in $K$ and transfers. Factor in the rational function field, omitting poles and degree drops. In positive characteristic a possible inseparable factor can be written as $h(T^{p^a})$ with $h$ separable, and its root test agrees with that for $h$ by perfection. Tests involving only the coefficients are constant off a proper closed subset. Use the resulting splitting field for the three-vertex face and denote it by $L_s$ over $F_s$. The original indicator on generic base points is a function $f$ of the label of a lift. A root exists precisely when the label fixes a root of the corresponding polynomial. In particular $f$ is unaffected by changing the lift.

For a face $s$ of size at least two with splitting field $L_s$, put
$$
                  B_s=L_s\cap\prod_{a\subsetneq s}\Omega_a.
$$
This is a finite extension of $F_s$. Choose finite splitting fields $L_a/F_a$ of polynomials over $K(U_a)$ on the immediate lower faces so that
$$
                         B_s\subseteq\prod_{a\subsetneq s}L_a.      \tag{5}
$$
Start with the three-vertex face and next do the same for its pair faces, combining the requests on each singleton. To justify the choice, express generators of $B_s$ using a finite list of elements from the lower algebraic closures. In characteristic $p$, first replace those elements by sufficiently high $p$-power images to make them separable over their respective rational function fields. The original generators then have powers in the resulting compositum, so belong to it by separability over $F_s$, which is contained in the compositum. Take splitting fields and include conjugates of all coefficients over $K$. There are finitely many conjugates since the constants used belong to $k$. Taking the distinct conjugate factors gives separable polynomials over $K(U_a)$. The trivial extension is permitted.

Copy these data to the eight triples on two copies of each vertex. The splitting fields themselves depend only on the chosen variable names, as they are generated by all roots. Use all the lower faces. For a maximal face $s$ of size at least two in any downward closed family, (4) and (5) give
$$
                       L_s\cap\prod_{t\ne s}L_t=B_s.               \tag{6}
$$
In particular $L_s$ and the remaining compositum are linearly disjoint over $B_s$, by the Galois property of $L_s/F_s$. The remaining compositum contains $F_s$ because it includes all its singleton faces. For distinct singleton faces the corresponding fields are independent over $k$, by the geometric integrality of their separate loci and independence of their base variables.

Here are two consequences of (6), stated explicitly for use in averaging. In applying the counting fact to a system of faces we take the joint list of their root coordinates, using the copies of the smaller lists only once. Its field is the compositum of the $L_s$, a splitting field over the full rational function field.

1. Choose any one geometric lift on each singleton. For each pair choose any joint lift of the pair list and its two singleton lists that extends those choices. All such choices can be made simultaneously and completed to a joint lift of the whole system, outside a proper closed subset of the base. Indeed the singleton choices give a lift on the product. When adding a pair, the only compatibility is on its boundary by (6). In field terms, automorphisms of the pair extension over its boundary $B_s$ extend while fixing the preceding compositum. The action is transitive on its possible lifts once the vertex data are prescribed. This can be seen by starting with one joint lift and using simple transitivity on each geometric fibre. In detail the lifts on the pair and its singleton lists over fixed singleton lifts are an orbit of the group fixing the singleton lists, whose restriction to $L_s$ is $\operatorname{Gal}(L_s/B_s)$. By (6) the same group of restrictions is available with **all** earlier pairs fixed. Projections onto any subsystem are surjective on such fibres by restriction of Galois automorphisms. These are statements on finite fibres in fixed covers, so they persist off the same kind of exceptional sets as in the counting fact. Coherent orderings can be used throughout. Fix the orderings in one triple, then transport them to copies, first on singletons and next on pairs using this compatibility, and finally to each triple extending its lower orderings.
2. In the uniform law on the joint semilinear labels, conditional on the labels on every face except one maximal triple $s$, the restriction to $L_s$ is uniform over the possible extensions of the labels on its own lower faces. Indeed take any one extension. All others with the indicated data differ by the Galois group fixing the remaining fields, which restricts onto $\operatorname{Gal}(L_s/B_s)$ by (6). This is the same group of restrictions as when fixing only the lower faces of $s$. This calculation concerns the uniform finite coset. The counting fact gives this law up to $o(1)$ for averages of bounded functions of the labels of uniform joint lifts.

## The projection and the box estimate

On a single triple define $F_0$ to be the conditional mean of $f$ for the uniform semilinear labels, given the labels on the three pairs and three vertices. Evaluate that function on a joint lift at the point in question. This number is independent of the lift. Indeed changing the ordering by a geometric Galois automorphism conjugates the semilinear labels, permutes each conditioning fibre onto the new one and preserves the root tests. The subfields for all faces are preserved because they too are splitting fields. Put $F_0=0$ on exceptional base points.

Choose arbitrary sections of the singleton covers. For each pair and its chosen vertex lifts take the first possible joint label in a fixed ordering, by testing the existence of a compatible lift with that label. These are uniformly definable pair tests in the lifted vertices, by (3). Use a default value on exceptions and give the singleton covers one dummy point where necessary. The first consequence of (6) allows all pair choices on the triple at once. Thus outside an exceptional set of density $o(1)$, $F_0$ is a bounded function of three finite-valued pair tests. Labels on each singleton are already included in the labels of the pairs containing it. We may expand this function as a bounded sum of products of three pair predicates with coefficients in $[0,1]$.

Write $D=F-F_0$. With two independent samples of each vertex variable,
$$
            \mathbb E\prod_{\alpha,\beta,\gamma\in\{0,1\}}
                      D(x_\alpha,y_\beta,z_\gamma)=o(1).          \tag{7}
$$
In fact we can average over uniform joint lifts, since the functions in the product do not depend on lift choices. Exceptional base points in any of the eight triples cost $o(1)$. By the counting fact the average is, up to $o(1)$, the average under uniform joint labels. Condition on all faces except the first triple. The seven other factors are fixed and the second consequence of (6) makes the conditional mean of the first factor zero.

Three Cauchy–Schwarz inequalities, duplicating one vertex variable at a time to discard the factor on the other two, bound the eighth power of the contribution of $D$ in (1) by the left side of (7). In each product term for $F_0$, fix $z$ and use the defining cut norm with the predicate on the first two lifted vertices. The other two predicates can be absorbed into the multipliers. This proves (1).

