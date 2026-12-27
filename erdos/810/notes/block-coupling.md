# Coupling the two crossed block types with a vanishing error

27 December 2026. A finite partition proof of the [local coupling lemma](../team/810/obstruccion/macro.md), in the weaker form needed for [the iteration](block-iteration.md). It allows a vanishing fraction of exceptions.

Let $\mathcal D$ be a fixed finite set of types. For each type $D$ fix a symmetric relation $E_D\subseteq\mathcal D^2$. In an $m$ by $m$ table put one type and one colour in each cell. At most $Cm$ colours are used, each on a matching. Suppose there are $o(m^3)$ ordered pairs of distinct cells of the same colour and type $D$, summed over $D$, for which the two crossed types are not in $E_D$.

Call a probability distribution $\mu$ on the types admissible if for every $D$ with $\mu(D)>0$ there is a coupling of $\mu$ with itself supported on $E_D$. The coupling may depend on $D$. It may always be symmetrized.

**Claim.** Every limit of the empirical type distributions as $m\to\infty$ is a convex combination of admissible distributions. The claim also holds for limits of expected distributions when the tables are random and the expected exceptional count is $o(m^3)$.

### Proof

Write $C_D=\operatorname{conv}\{(e_P+e_Q)/2:(P,Q)\in E_D\}$. An admissible distribution belongs to $C_D$ or has coordinate $D$ zero, for every $D$. These conditions are also sufficient, by sampling an allowed unordered pair and randomly ordering its two members. Thus the admissible set is compact and its convex hull is compact.

Fix $\epsilon>0$. For every probability vector $\mu$ at distance at least $\epsilon$ from the admissible set, separation for some $C_D$ gives a function $a:\mathcal D\to[-1,1]$ with
$$
     a(P)+a(Q)\le0\quad ((P,Q)\in E_D),\qquad
     \mu(D)>0,\qquad \sum_P\mu(P)a(P)>0.
$$
For an empty $C_D$ take $a=1$. Compactness gives a finite list of tests $(D,a)$ and a number $\rho>0$ such that at least one test has both strict inequalities exceeding $\rho$ at every such vector. We may assume the list is nonempty, since otherwise the approximation already holds.

For a partition $\mathcal P$ of the macro rows and each column $y$, let $\mu_{I,y}$ be the type distribution on $I\times\{y\}$ for $I\in\mathcal P$. If the vectors at distance at least $\epsilon$ cover fewer than $\epsilon m^2$ positions we are done, up to $O(\epsilon)$ in distance, by averaging. Otherwise one fixed test succeeds on a union of $I\times\{y\}$ of area at least $\sigma m^2$ for some $\sigma>0$ depending only on the list and $\epsilon$. In these positions the number of entries of type $D$ is at least $\sigma\rho m^2$.

Let $F$ be $a$ applied to the table of types, and $F_{\mathcal P}$ its row-class averages in each column. Denote by $k$ the number of classes. Partition the tested entries of type $D$ by row class and colour. For such a matching of size $s$, with row and column sets $S,T$, retain it if $s\ge b |I|$, where $b=\sigma\rho/(2C)$. The discarded total is at most $Cb m^2$. Define
$$
    W_z=\sum_{I\text{ retained for }z}\frac{1_{S\times T}}s,
    \qquad W=\sum_z W_z.
$$
Use unnormalized matrix inner products and Frobenius norms. We have
$$
 \langle F_{\mathcal P},W\rangle\ge \rho\,(\sigma\rho/2)m^2,\qquad
 \|W_z\|_F^2\le k,\qquad
 \|W\|_F^2\le m^2/b.
$$
Indeed, the rectangles for a fixed colour are disjoint, and at $(x,y)$ with $x\in I$ at most $|I|$ terms of $W$ occur, each at most $1/(b|I|)$. Also the sum of all entries of $W$ is at most $m^2$.

The average of $F$ on each rectangle is nonpositive up to the diagonal terms and the exceptional pairs. In $\langle F,W\rangle$ the diagonal contribution is at most $Ckm$. For matchings of size below $\theta m$, the entire possible contribution is at most $Ck\theta m^2$. The remaining exceptional terms cost at most $o(m^3)/(\theta m)$. Thus for bounded $k$, by choosing $\theta$ small in terms of its bound and then $m$ large,
$$
                   \langle F_{\mathcal P}-F,W\rangle\ge c m^2
$$
for $c=\sigma\rho^2/4$.

For a refinement $\mathcal Q$ with $\|F_{\mathcal Q}-F_{\mathcal P}\|_F^2<bc^2m^2/4$, Cauchy–Schwarz gives $\langle F_{\mathcal Q}-F,W\rangle\ge cm^2/2$. Some colour gives inner product at least $cm/(2C)$ with $W_z$. Split the current classes inside each original $I$ according to membership in its retained row set for that colour. This at most doubles their number, and $W_z$ is constant on the resulting classes in each column. Orthogonal projection and $\|W_z\|_F^2\le k$ give an increase of at least $c^2m^2/(4C^2 k)$ in the squared norm of the averages. Thus a bounded number of splits reaches the target increase $bc^2m^2/4$.

Sum the squared norms of the averages for the fixed finite list of tests, divided by $m^2$. This energy is bounded by the list length and never decreases. Each unsuccessful partition can therefore be refined with a fixed positive increase and an explicit bound on the new number of classes in terms of the old one. Starting from one class, the process terminates in boundedly many stages for all large $m$. The maximum number of classes in this process is fixed before $m$ tends to infinity, as required in the exceptional-pair estimate.

Letting $\epsilon$ tend to zero proves the deterministic claim. For the random version, Markov's inequality gives a uniform vanishing bound on the exceptional fraction outside events of probability tending to zero. The deterministic proof is uniform over these tables. Taking expectations gives the same conclusion by convexity.

