# Finite partitions from counts of walks

28 December 2026. A lemma for [families of rows over finite fields](definable-rows.md). We work with first-order formulas in the language of rings, with parameters in a finite field $\mathbb F_q$. By a uniformly definable family we mean that the formula is fixed and only the field and the tuple of parameters vary. A fixed finite list of formulas gives the same uniform bounds. All constants in this note may depend on the formulas and the fixed size and degree bound $C$ below.

We use the counting theorem of [Chatzidakis, van den Dries and Macintyre](https://doi.org/10.1515/crll.1992.427.107), as stated in [Ludwig, Fact 6.2](https://arxiv.org/abs/2511.20243v1), including the empty fibre. See also page 2 of [Pillay and Starchenko](https://arxiv.org/abs/1310.7538) for the nonempty case. A definable cardinality in a fixed family is either zero or
$$
                          \mu q^d + O(q^{d-1/2})
$$
for a member of a fixed finite list of nonnegative integer dimensions $d$ and positive rational $\mu$, with the cases distinguished by formulas in the parameters. In particular, for a fixed positive integer $k$ a definable cardinality bounded by $Cq^k$ is either $O(q^{k-1})$ or at least $c q^k$ for large $q$. We give the short walk argument below to handle the sparse as well as the dense case. Our use of counts on pairs of neighbourhoods is related to [Tao's algebraic regularity lemma](https://arxiv.org/abs/1211.2894) and its [extension to all characteristics](https://arxiv.org/abs/1310.7538).

## A sparse kernel

Let $r\in\{1,2\}$, let $S$ be a uniformly definable set of at most $Cq^r$ points, and let $E\subseteq S^2$ be a uniformly definable directed relation. Loops are allowed. Every outdegree and indegree is at most $Cq$. Define
$$
                 T f(u)=q^{-1}\sum_{v:E(u,v)} f(v).
$$
Use the Hilbert space with mass $q^{-r}$ at each point. We write $T^*$ for the transpose. Let $c(u,v)$ count common out-neighbours. Suppose that for each $u$ at most $C$ values of $v$ violate
$$
                          c(u,v)\le C q^{2-r}.                    \tag{1}
$$
For $r=1$ the degree bound suffices.

**Lemma.** There is a partition of $S$ into $O(1)$ uniformly definable sets, using additional parameters if necessary, with averaging projection $\Pi$ such that
$$
                        \|(1-\Pi)T\|_{\rm op}=O(q^{-1/16}).         \tag{2}
$$

The result does not assume symmetry. It approximates the operator in its output variable only.

**Proof.** In $TT^*$ set the entries violating (1) to zero. Call the resulting symmetric operator $W$ and let $w$ be its kernel with respect to the given masses. Thus $w(u,v)=q^{r-2}c(u,v)$ at a retained entry and zero elsewhere. The deletion has operator norm $O(1/q)$ by the row and column sums of its ordinary matrix, since each deleted entry of that matrix has size at most $C/q$. The kernel $w$ is bounded independently of $q$. The retaining rule is definable since for $r=1$ no deletion is needed and for $r=2$ the threshold is constant.

Write $w_j$ for the kernel of $W^j$. The row vectors $h_u=w_2(u,\cdot)$ have the following two properties.

1. For each fixed $\eta>0$ these vectors have a covering by $O_\eta(1)$ balls of radius $\eta$ in the given Hilbert norm. Indeed $h_u=Ww(u,\cdot)$ and the input norms and the Hilbert–Schmidt norm of $W$ are $O(1)$. Truncating to singular values above a sufficiently small fixed threshold makes an error at most $\eta/2$ and leaves bounded dimension. A bounded ball in this dimension has the required covering.
2. Every squared distance
   $$
              \|h_u-h_v\|_2^2=w_4(u,u)+w_4(v,v)-2w_4(u,v)
   $$
   is within $O(q^{-1/2})$ of a member of a fixed finite set of reals, and the leading values can be distinguished by formulas. In fact $w_4(u,v)$ is $q^{r-8}$ times the number of choices of three intermediate vertices and four common out-neighbours, one for each pair of successive vertices on the path from $u$ to $v$, with all four pairs retained. The kernel is bounded, so the count is $O(q^{8-r})$. Apply the counting theorem, using leading value zero for lower dimensions.

For large $q$ the pairs with squared distance $O(q^{-1/2})$, meaning leading value zero, form an equivalence relation. All other distances are bounded away from zero, so transitivity follows from the triangle inequality. The covering property gives only a bounded number of classes. Using any one representative in each class gives the asserted uniform definability. Averaging the rows of $w_2$ inside classes now gives
$$
             \|(1-\Pi)W^2\|_{\rm HS}=O(q^{-1/4}).
$$
Since $W$ is self-adjoint,
$$
  \|(1-\Pi)W\|^2=\|(1-\Pi)W^2(1-\Pi)\|=O(q^{-1/4}),
  \qquad
  \|(1-\Pi)T\|^2\le \|(1-\Pi)W\|+O(q^{-1}).
$$
Here unmarked norms are operator norms. This proves (2). Small $q$ can be absorbed in the constants.

## A consequence for arbitrary independent sets

Call a set $D\subseteq S$ independent if no ordered pair of distinct points of $D$ belongs to $E$. There is **no** definability requirement on $D$.

**Corollary.** There is a bounded list of uniformly definable subsets $B_1,\dots,B_l$ of $S$ such that
$$
      \left|D\setminus\bigcup_a B_a\right|=O(q^{r-1/16})
          \quad\text{for every independent } D,
      \qquad
      \max_{a,\ u\in B_a}|\{v\in B_a:E(u,v)\}|=O(1).             \tag{3}
$$
The second bound concerns ordinary outdegree within an individual piece. There is no bound claimed between pieces.

**Proof.** Start with a class $J$ from the lemma and write $D_J=D\cap J$. When $D_J$ is nonempty,
$$
 \frac{|D_J|}{|J|}\,\langle 1_J,T1_{D_J}\rangle
    =\langle 1_{D_J},\Pi T1_{D_J}\rangle
    \le (q^{-1}+O(q^{-1/16}))\,q^{-r}|D_J|.
$$
Only loops can contribute to the pairing for $T$ on $D_J$. It follows that
$$
                    \langle 1_J,T1_{D_J}\rangle
                                \le O(q^{-1/16})\,q^{-r}|J|.         \tag{4}
$$
Retain in $J$ the set $J'$ of vertices whose indegree from $J$ is at most a fixed integer $M$. By the counting theorem $M$ can be chosen uniformly so that every other vertex has indegree from $J$ at least $c q$. Thus (4) loses $O(q^{-1/16}|J|)$ points of $D_J$. Now the total number of edges inside $J'$ is at most $M|J'|$. Again by the counting theorem, the outdegree into $J'$ is at most some fixed $M'$ or is at least $c'q$. Drop all vertices of the latter kind from $J'$. This loses $O(|J|/q)$ vertices and leaves one of the desired pieces. Take the list obtained by treating each $J$ this way.

**Quantitative variant.** Put $e_E(D)=|D^2\cap E|$, including loops. The very same list satisfies, for every $D\subseteq S$,
$$
           \left|D\setminus\bigcup_a B_a\right|
                 \ll q^{r-1/16}+\sqrt{q^{r-1}e_E(D)}.              \tag{5}
$$
In the projection calculation replace $q^{-1}q^{-r}|D_J|$ from the loops by $q^{-r-1}e_E(D_J)$. If $l=|D_J\setminus J'|$ is positive, the resulting version of (4) gives
$$
                c l \le O(q^{-1/16})|J|
                             +\frac{|J| e_E(D_J)}{q |D_J|}.
$$
Since $|D_J|\ge l$, we have $l\ll q^{-1/16}|J|+\sqrt{|J|e_E(D_J)/q}$. The second deletion costs the same as before. Sum over classes and use Cauchy–Schwarz to obtain (5).

