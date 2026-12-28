# Lifting a generic crossing along a formal curve

28 December 2026. A lemma for [definable rows](definable-rows.md). No assumption is made on the characteristic.

## Facts about fields

Let $K$ be a nonprincipal ultraproduct of finite fields of orders tending to infinity. We work in the language of rings, with parameters. We use the following standard results.

* By Ax's theorem $K$ is a perfect pseudo-algebraically closed field with a unique extension of each finite degree in an algebraic closure, cyclic over $K$. See [Ludwig, Definition 2.6 and Fact 2.7](https://arxiv.org/abs/2511.20243v1). In particular $K$ is existentially closed in each regular extension. Indeed a finite tuple over $K$ in such an extension has a geometrically irreducible Zariski locus over $K$, and every nonempty open subset of that locus defined over $K$ has a $K$-point. This proves transfer back to $K$ of a finite system of polynomial equations and inequations.
* By the quantifier reduction of Kiefe, every formula in pseudofinite fields is equivalent to a Boolean combination of assertions that a univariate polynomial in one extra variable has a root, its coefficients depending polynomially on the other variables. See [Ludwig, Fact 2.8](https://arxiv.org/abs/2511.20243v1) and C. Kiefe, *Sets definable over finite fields. Their zeta-functions*, Trans. Amer. Math. Soc. 223 (1976), 45–59, Theorem 2.

Fix a countable subfield $k_0\subseteq K$ containing coefficients of a monic irreducible polynomial over $K$ of each positive degree. Every formula on $K$ can be expressed by an existential formula using the original parameters and constants in $k_0$. To see this, one only has to treat a **negated** root assertion. After splitting by actual degree, a nonzero polynomial of degree $d\ge1$ splits over the extension of degree $d!$. Indeed all irreducible factor degrees divide $d!$. Use a power basis from the chosen polynomial of degree $d!$ to express that extension in field coordinates. Ask for the full factorization, with multiplicities, and that each root have a nonzero coordinate outside the base field. This is existential, including the case $d=1$ when the condition is impossible. Constant and zero polynomials are immediate. For another account of model completeness by constants for perfect bounded PAC fields see the discussion in [Walsberg and Ye, *Éz fields*](https://arxiv.org/abs/2103.06919).

## A specialization argument

Put $L=K((t))$ in characteristic zero and take its perfect closure in characteristic $p>0$, thus in the latter case
$$
                       L=\bigcup_{h\ge0} K((t^{1/p^h})).
$$
Use the valuation at zero, with residue in $K$. The extension $L/K$ is regular. An element algebraic over $K$ has nonnegative valuation by its monic equation, and its residue solves its minimal polynomial over $K$, forcing that polynomial to be linear. Now use perfection of $K$.

Let $k_0\subseteq k\subseteq K$. Suppose $a$ is a finite tuple from $K$ and $a'$ a tuple integral at zero in $L$, with residue $a$. Suppose every polynomial over $k$ vanishing at $a$ also vanishes at $a'$. Then the map $a\mapsto a'$ defines an embedding $k(a)\to L$ with residue the identity. Nonvanishing of every nonzero denominator follows by taking residues.

For any finite additional tuple $b$ in $K$ this embedding extends to $k(a,b)$ with the same residue property. First leave a transcendence basis over $k(a)$ constant. Polynomial independence after mapping follows by reduction at zero. Then extend through a finite tower of simple algebraic adjunctions. A separable root lifts with the prescribed residue by Hensel's lemma, in one complete Laurent series field containing the finitely many coefficients. For an inseparable irreducible polynomial, first lift the separable equation for a power of the root and then take the unique required $p$-power root in $L$. At every step all nonzero elements have nonzero residue.

Consequently any existential system over $k$ witnessed at $a$ in $K$ has witnesses at $a'$ in $L$ lifting the original witnesses. We can do this for several systems with common specified inputs by choosing each extension separately. Throughout the argument we carry the **existential presentations** into $L$. Their equivalence with the original formulas is used only back in $K$. Joint solvability of these systems, with any further finitely many polynomial equations and inequations over $K$, transfers from $L$ to $K$ by regularity and the PAC property.

## Graphs of partial functions

A uniformly definable graph of a partial function $\mathbb F_q\to\mathbb F_q$ lies on the zero set of a nonzero polynomial of bounded total degree, uniformly over all parameters and $q$. Suppose otherwise and choose a sequence with the necessary degrees tending to infinity. In the ultraproduct take a countable field $k$ containing $k_0$ and the parameters. There is a point $(i,x)$ of this graph algebraically independent over $k$. Indeed finitely many nonzero polynomial conditions to be avoided can be combined into one by taking their product. Its degree is fixed and its reductions are nonzero on an ultrafilter-large set of indices, so some point of the graph avoids it. Realize all countably many avoidances by diagonal selection, imposing at index $n$ the longest possible initial segment of the first $n$ tests. This length tends to infinity along the ultrafilter.

At $(i,x+t)$ we can lift the existential presentation of graph membership by the specialization argument. Include the inequation that the second coordinate differs from $x$. Transfer to $K$ with $i,x$ as fixed parameters. This contradicts the partial function property, which survives the ultraproduct by Łoś's theorem. This proves the claimed uniform degree bound.

## A curve through a generic vertex

Let $P(i,x,z)$ be a definable relation in $K^3$. For fixed $i$ suppose it is the graph of a partial injection $P_i:x\mapsto z$. Write $S$ for the set of pairs $(i,x)$ in the domain, and let $k$ contain $k_0$ and all the defining parameters. For $u=(i,x)\in S$ put
$$
      N(u)=\{(j,y)\in S:\ P_i(y),P_j(x)
                               \text{ are defined and equal}\}.
$$
Read $P$ and $S$ as ultraproducts with the same definitions in the factors. By the preceding graph bound $N(u)$ lies on some nonzero polynomial $G_u$ of degree at most a fixed $d$, since $y$ is uniquely determined by $j$ if it exists. Increase $d$ to at least one.

**Lemma.** If the coordinates of $u$ are algebraically independent over $k$, there is an irreducible plane curve $C$ over $K$ of degree at most $d$ with the following properties.

* It contains $u$ and meets $N(u)$ infinitely often.
* For every set $B$ definable over $k$ containing $u$, the set $B\cap C\cap N(u)$ is infinite.
* Let $k'\subseteq K$ contain $k_0$ and the coefficients of a defining irreducible polynomial of $C$. If $u$ is generic on $C$ over $k'$, then for **every** $B'$ definable over $k'$ containing $u$ the set $B'\cap C\cap N(u)$ is infinite. Here generic means that any polynomial over $k'$ vanishing at $u$ is divisible by the polynomial defining $C$.

**Proof.** Write $z=P_i(x)$. The pair $(i,z)$ is algebraically independent over $k$. Otherwise $z$ is algebraic over $k(i)$ and $x$ is transcendental over $k(i,z)$. Lifting $x$ to $x+t$ with $i,z$ fixed and transferring the graph relation back, as in the graph bound, contradicts injectivity in the row.

In $L$ put $j=i+t$. Lift $(i,x)$ to $(j,x)$ and the graph relation at $(i,x,z)$ to obtain $w\in L$ of residue $z$ and witnesses for $P(j,x,w)$. The pair $(i,w)$ lifts $(i,z)$, so we can next lift the graph relation in its inverse direction, obtaining $y\in L$ of residue $x$ and witnesses for $P(i,y,w)$. Finally $v=(j,y)$ lifts the algebraically independent pair $u$. This gives witnesses for $v\in S$. Together these existential systems express $v\in N(u)$ on transfer to $K$.

We have $G_u(v)=0$. Otherwise transfer with the added inequation would contradict the choice of $G_u$. Take an irreducible factor over $K$ vanishing at $v$ and denote its curve by $C$. Reducing at zero gives $u\in C$. We may impose the equation of $C$ and exclude any finite list of points in $K^2$ before transfer since $j=i+t$ is transcendental over $K$. This proves infinitude of $C\cap N(u)$.

For the second assertion, lift the existential presentation of $B$ at $u$ to the same $v$ by independence over $k$. In the third assertion the equations of $u$ over $k'$ still hold at $v$ since $v$ lies on $C$. We may therefore lift membership in $B'$ as well. In either case transfer with the additional witnesses and arbitrarily many point exclusions proves the assertion. This argument uses a single curve $C$ chosen before any of the extra sets.

