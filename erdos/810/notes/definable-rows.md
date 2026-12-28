# Arbitrary selections in the crossing problem for definable rows

28 December 2026. A restricted result for the [permutation formulation](commutators.md) of Erdős 810. The fields may have any characteristic.

Fix a first-order formula in the language of rings, with a fixed number of parameters. In a finite field $\mathbb F_q$ let it define a graph
$$
             P(i,x,z)\quad\Longleftrightarrow\quad z=P_i(x)
$$
of partial injections, one per row $i\in\mathbb F_q$. For each $i$ let $D_i$ be an arbitrary subset of its domain. The rows used, the sets $D_i$ and the parameters can all depend on the field. Define
$$
  M=\sum_i |D_i|,\qquad
  e=\sum_{i,j} |P_i(D_j)\cap P_j(D_i)|,                          \tag{1}
$$
where a partial image ignores points outside its domain. In particular $e$ includes $M$ diagonal terms.

**Theorem.** Uniformly in the field, parameters and sets, with a constant depending only on the formula,
$$
                     M\ll q^{2-1/16}+\sqrt{q e}.                 \tag{2}
$$
In particular if $P_i(D_j)\cap P_j(D_i)=\varnothing$ for all distinct $i,j$, then $M=O(q^{2-1/16})$. At fixed positive density $M\ge\delta q^2$ the count $e$ is at least $c_\delta q^3$ for all sufficiently large $q$.

For example, the theorem applies to a single polynomial $P(i,x)$ of bounded total degree whenever the rows in use are permutations, even if the subset of such rows used is chosen arbitrarily. One can restrict the graph formula to permutation rows by quantifying over the two arguments in a test of injectivity. Rational functions on pieces defined by field formulas are allowed as well. The exponent in (2) is absolute. The implicit constants need not be effective in this proof.

**Scope.** The formula describes the whole list, including its dependence on the row index. It does not allow an arbitrary coefficient tuple for every row. There is no formula restriction on the sets $D_i$. In the table interpretation, a coincidence in (1) tests the two swapped evaluations in the original domains of $P_i,P_j$. Both of these evaluations might be on cells removed when choosing $D_i,D_j$. Thus just selecting an ordinary rainbow subtable of a larger definable Latin square does not furnish the disjointness hypothesis. The [permutation reduction](commutators.md) does ensure disjointness for the permutations built there, but gives no bound on their descriptive complexity over a field.

## The crossing graph and its curves

Let $S\subseteq\mathbb F_q^2$ be the set of defined positions. Put $D=\{(i,x):x\in D_i\}\subseteq S$. Join $u=(i,x)$ to $v=(j,y)$ by the symmetric relation $E$ when
$$
                          P_i(y)=P_j(x)
$$
with both evaluations defined. Write $N(u)$ for its neighbours, including $u$. Its degree is at most $q$ by row injectivity. We have $e=|D^2\cap E|$ since a common image determines $x,y$ once $i,j$ are specified.

Use the [graph bound](field-arcs.md) to choose $d\ge1$ independent of the field and the parameters such that $N(u)$ lies on some nonzero plane polynomial of total degree at most $d$. For each $u$ consider the set $\mathcal C(u)$ of irreducible plane polynomials $C$ over $\mathbb F_q$ of degrees $1,\ldots,d$ such that
$$
                 C(u)=0,\qquad |N(u)\cap\{C=0\}|>d^2.            \tag{3}
$$
Normalize the first nonzero coefficient in a fixed order to one. We often denote the zero set by the same letter. All these conditions are first-order with bounded complexity, including irreducibility over the base field by quantifying the coefficients of possible factorizations.

By Bézout's theorem each such polynomial divides the polynomial covering $N(u)$, so there are at most $d$ choices. Indeed two polynomials coprime over the base field have no common curve component after extension to an algebraic closure, by taking conjugates of a hypothetical common factor. Thus their common zeros number at most the product of the degrees. A curve of degree at most $d$ has at most $dq$ rational points by the usual polynomial bound on a grid.

Define
$$
                            S_C=\{u\in S:C\in\mathcal C(u)\}.
$$
By the counting theorem recalled in [the partition lemma](field-partitions.md), each $S_C$ has size at most a fixed integer $b$ or at least $q/b$, increasing $b$ if needed. Call the former curves light and the remainder heavy. There are $O(q)$ heavy curves since $\sum_C|S_C|\le d q^2$.

## Two applications of the partition lemma

Use the directed relation $E_0$ retaining from $E$ the steps out of $u$ to points on at least one light curve of $\mathcal C(u)$. It is uniformly definable. For each fixed $u$ at most $db$ other vertices share one of these light curves with $u$. For all remaining vertices the common out-neighbours in $E_0$ number at most $d^4$, by at most $d^2$ applications of Bézout. The [quantitative partition corollary (5)](field-partitions.md) therefore applies with $r=2$. It gives a bounded list of uniformly definable sets $B_a\subseteq S$ with
$$
   \left|D\setminus\bigcup_a B_a\right|
           \ll q^{2-1/16}+\sqrt{q e},\qquad
   |\{v\in B_a:E_0(u,v)\}|\ll1 \quad(u\in B_a).                   \tag{4}
$$
We used $E_0\subseteq E$.

For each heavy $C$ apply the same corollary with $r=1$ on $S_C$, this time to the full relation $E$ on that set. Write the resulting sets as $B_{C,a}\subseteq S_C$. All lists have uniformly bounded length and complexity. We have
$$
    \left|(D\cap S_C)\setminus\bigcup_a B_{C,a}\right|
         \ll q^{1-1/16}+\sqrt{e_C},\qquad
    |N(u)\cap B_{C,a}|\ll 1\quad (u\in B_{C,a}),                 \tag{5}
$$
where $e_C=|E\cap(D\cap S_C)^2|$. Each vertex belongs to at most $d$ sets $S_C$, so $\sum_C e_C\le d e$. Summing the first bounds of (5) over all heavy curves and applying Cauchy–Schwarz costs at most $O(q^{2-1/16}+\sqrt{q e})$.

After these losses every remaining vertex of $D$ lies in some $B_a$, and for **each** heavy curve $C$ with $u\in S_C$ it lies in some $B_{C,a}$. The parameters for these latter lists can be chosen separately on each curve. No uniform definable choice of those parameters is assumed.

## A remaining vertex would have two incompatible properties

In fact only $O(q)$ vertices, even in all of $S$, can have both membership properties in the last paragraph. Suppose to the contrary that the number of such vertices divided by $q$ is unbounded, and take a sequence on which this ratio tends to infinity. Pass to an ultraproduct $K$ along a nonprincipal ultrafilter. List lengths and the particular formulas from the fixed finite lists can be fixed in the ultraproduct. For each curve we allow an arbitrary enumeration of its list, padding with empty pieces. Lists are treated as external choices, not as predicates in the language of rings.

Let $k$ be the countable field generated by the subfield $k_0$ of [the specialization argument](field-arcs.md), the parameters defining the original rows and those defining the bounded list $B_a$. We can choose a sequence of the remaining vertices whose point $u$ in the ultraproduct satisfies the following.

1. Its coordinates are algebraically independent over $k$.
2. Whenever $C$ is a heavy curve of $\mathcal C(u)$, the point $u$ is generic on $C$ over the field $k_C$ generated by $k$, the coefficients of $C$ and the parameters of all its chosen sets $B_{C,a}$.

To check the simultaneous choices, fix representatives for the countably many constants in $k$. Each nonzero polynomial over $k$ removes $O(q)$ points from consideration, with the implied constant allowed to depend on the polynomial. For the second condition use all polynomial expressions in the point, the curve coefficients and the parameters of the chosen list on the curve, with coefficients in $k$. This covers the required tests by clearing denominators. For a fixed expression, on each heavy $C$ exclude its zeros on $C$ only if the resulting polynomial in the point is not divisible by $C$. By Bézout this removes $O(1)$ points per curve and $O(q)$ points in all. Divisibility in bounded degree is first-order. The estimates hold for each fixed finite collection of tests, so choose a sequence meeting an increasing number of them along the ultrafilter, as in the graph bound. This proves both properties even though the lists on different curves can use unrelated parameters.

By the [formal curve lemma](field-arcs.md) applied to $u$ there is an irreducible $C$ of degree at most $d$ through $u$ with infinitely many points of $N(u)$ on it. Normalize it as above. In particular it satisfies (3) and is light or heavy by transfer.

* If it is light, take a piece $B_a$ containing $u$. Its parameters belong to $k$. Infinitely many points of $B_a\cap N(u)$ lie on $C$. These are out-neighbours in $E_0$ inside $B_a$, contradicting the second bound of (4).
* If it is heavy, take a chosen piece $B_{C,a}$ containing $u$. This means the ultraproduct of the corresponding pieces for a representing sequence of heavy curves, with fixed index and formula on an ultrafilter-large set. By property 2 the third assertion of the formal curve lemma gives infinitely many points in $B_{C,a}\cap N(u)$, contradicting (5).

Both contradictions compare infinitude in the ultraproduct with a **uniform constant** bound in the factors. Thus at most $O(q)$ vertices remain. Together with (4) and (5) this proves (2). For pairwise disjointness as in the theorem put $e=M$ and absorb the square-root term for $M$ larger than a sufficiently large multiple of $q$.

