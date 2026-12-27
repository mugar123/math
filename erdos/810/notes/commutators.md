# Swapping the order of two permutations

27 December 2026. Working reduction of Erdős 810. Permutations act on the left. Products act from right to left.

For a finite set $\Omega$ of size $N$, take a subset $S$ and $r$ permutations $g_1,\ldots,g_r$. Ask that
$$
     g_i g_j S\cap g_j g_i S=\varnothing\quad(i\ne j). \tag{1}
$$
In terms of the commutator $[g_i,g_j]=g_i^{-1}g_j^{-1}g_i g_j$, this says $[g_i,g_j]S\cap S=\varnothing$.

**Equivalence.** The answer to 810 is yes if and only if there exists $d>0$ such that for every sufficiently large $N$ there are data satisfying (1) with
$$
                        r\ge dN,\qquad |S|\ge dN.
$$

**From permutations to graphs.** We may assume $0<d\le1$ and retain at most $N$ permutations. Use row $i$ and columns $y\in\Omega$. Fill precisely the columns $g_i S$ in this row, using colour $g_i y$ in column $y$. Colours within a row are distinct. If a colour is repeated in rows $i,j$, say $z=g_i y=g_j y'$, and both $y,y'$ belong to both rows, then $z$ belongs to both sets in (1). This rules out repetitions in a column and repeated diagonals of full rectangles. The graph has at least $d^2N^2$ edges. For any large $n$ take $N=\lfloor n/2\rfloor$ and add isolated vertices.

**From graphs to permutations.** The [initial reduction](../review/columns.md) gives, for every sufficiently large $n$, a properly coloured $n$ by $n$ table with at least $\eta n^2$ entries, at most $Cn$ colours (take $C$ integral) and all full rectangles rainbow. Here $C\ge1$ and $0<\eta\le1$ are fixed. At least $\eta n/2$ rows have at least $\eta n/2$ entries, by summing degrees. Keep these rows and trim each to exactly $s=\lfloor\eta n/2\rfloor$ entries. Removal cannot create a new full rectangle.

Take two disjoint sets $Y,T$ of size $(C+1)n$. Use the first $n$ positions of $Y$ for the columns and the first $Cn$ positions of $T$ for the colours. Write $D_i\subseteq Y$ for the occupied columns of row $i$. Make a bijection $P_i:Y\to T$ by using the table entries on $D_i$, sending every unoccupied real column $y$ to the extra time $Cn+y$, and completing arbitrarily on the other elements. Then
$$
                        P_i D_j\cap P_j D_i=\varnothing
                        \quad(i\ne j). \tag{2}
$$
Indeed, a common extra time would come from the same real column, which would have to be both occupied and empty in row $i$. A common real time would give a repeated colour in a common column or a repeated diagonal in a full rectangle.

Choose any $S\subseteq T$ of size $s$. Define $g_i$ on $Y\sqcup T$ by using $P_i$ on $Y$ and any bijection from $T$ onto $Y$ sending $S$ onto $D_i$. Now $g_i g_j S=P_i D_j$, so (2) gives (1). For any large requested $N$, use $n=\lfloor N/(2(C+1))\rfloor$ and fix spare points. For example $d=\eta/(16(C+1))$ works once $N$ is large. This proves the equivalence.

The auxiliary bijections from $T$ onto $Y$ need not be inverses of $P_i$. Requiring $g_i^2=1$ would make a different assertion.

## A benchmark with a small family

Set $\Omega=\mathbb F_2^k\times\mathbb F_2$ and $S=\mathbb F_2^k\times\{0\}$. For $1\le i\le k$ put
$$
   g_i(x,b)=(x+e_i,\ b+\textstyle\sum_{j<i} x_j).
$$
All these permutations are involutions. The two orders at distinct indices differ by a flip of the last bit, with identical first $k$ bits. Both images of $S$ are graphs over the first $k$ bits, so they are disjoint. Thus (1) allows $|S|=N/2$ and $r=\log_2N-1$. Any argument requiring $r$ only to tend to infinity would fail. In the other direction, the large examples inherited from progression-free sets allow many permutations with a shrinking $|S|/N$.

## Restrictions on block actions

The following case is an application of the group case of the rectangle theorem. A table has $M$ columns and $M$ colours identified with the same set. In each row it may use any subset of the graph of a permutation of this set. We always require properness and rainbow full rectangles. The assertion below concerns the permutations, allowing arbitrary row supports.

Call a labelling by a group $B$ of order $b$ regular here if each allowed map on those $b$ labels is left multiplication by an element of $B$. In the one-level case every row is of this kind. If two rows use the same multiplication, their supports are disjoint by properness in columns. If there are $r\le CM$ rows and at least $\epsilon M^2$ entries, at least $\epsilon M/2$ rows have size at least $\epsilon M/(2C)$ (enlarge $C$ to at least one). At most $2C/\epsilon$ such rows have the same multiplication. Keeping one per multiplication gives a dense part of a group table. For $M\to\infty$ this contradicts [Solymosi, Theorem 5](https://arxiv.org/abs/1309.0133).

**Proposition.** The conclusion $o(M^2)$ for $r\le CM$ rows still holds with any fixed number $h$ of nested levels of regular actions. At the top level, label the $k$ blocks by a finite group $K$ and label the points inside each block by the same set of size $b=M/k$. Every row sends block $u$ to $a_i u$ and can use, separately in each $u$, any allowed permutation with $h-1$ levels on the internal labels. The groups, sizes and permutations may vary with the table.

**Proof.** Induct on $h$ from the one-level case. The result is uniform in all choices of groups, since a violating sequence would contradict the asserted sequential bound.

Suppose first $b\to\infty$. Restrict to source block $u$ and target block $v$ and retain all rows with $a_i u=v$. Let $r_{uv}$ be their number. This block of the table has at most $b^2$ entries, by properness in columns. We have $\sum_{u,v}r_{uv}=kr\le Ck^2 b$. Hence blocks with $r_{uv}>Lb$ together contribute at most $CM^2/L$. In every other block apply the induction hypothesis with constant $L$. The contribution from them all is $o_L(M^2)$. Send $L$ to infinity.

On a subsequence with $b$ bounded, $k\to\infty$. Fix an internal column label and an internal colour label. Restrict to those two labels, leaving $k$ columns and $k$ colours. Properness and the rectangle condition are inherited, and the rows are left multiplications in $K$. Since $r\le Cbk$, the one-level bound applies. Sum over the bounded number of choices of internal labels. Every sequence has a subsequence of one of these two types, which proves the result by contradiction.

**Consequence.** Condition (1) with $r,|S|\ge dN$ is impossible on any such bounded-level action as $N\to\infty$. Indeed the first part would give a table contradicting the proposition. This also applies if the permutations preserve a disjoint union of such actions of bounded depth. For the latter claim, restrict to an orbit of size $M$ on which $S$ has density at least $d$. In the resulting table each row has at least $dM$ entries, so $rdM\le M^2$ and $M\ge dr$. Thus $M$ tends to infinity and $r/M\le1/d$, which gives the same contradiction.

In particular this rules out permutation groups of nilpotency class at most two. On a transitive orbit, split into the orbits of the centre. The action on blocks is transitive abelian, hence regular after passing to its faithful image. The centre has the same point stabiliser at every point by transitivity and centrality. Its faithful image acts regularly in each block. Identify each block with this image using one chosen base point. Every group element commutes with the centre, so on internal labels it is a translation, as required.

**Limit.** An arbitrary family on $N$ points need not preserve a nontrivial block system, and even in the iterated setting the proof does not give a uniform estimate for unbounded depth.

## Finite checks and a caution

Run `python3 -B experiments/commutators.py` from the project root. [The output](../outputs/commutators.txt) compares all equal-size-row tables up to order three with the constructed commutators. It also checks all unordered pairs of permutations up to order five with the first half of the ground set as $S$, and five sizes of the binary construction.

For *arbitrary given* $g_i$ the table made from them can be valid even when (1) fails. On two points take $S$ a singleton, one identity and one transposition. The permutations commute, yet the two positions of the table lie in different columns. This refuted a converse assertion in the first version of the finite test. The proof of the existence equivalence above uses new permutations on two enlarged sets to return from a table to (1).
