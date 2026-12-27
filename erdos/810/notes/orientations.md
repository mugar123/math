# Random orientations with a common distribution of out-neighbours

27 December 2026. Working reduction of problem 810.

Fix $r$ vertices. Consider a random digraph with loops allowed, subject to two requirements.

1. For distinct $i,j$ we never have both $i\to j$ and $j\to i$.
2. The random sets $U_i=\{j:i\to j\}$ have exactly the same probability law $\mu$ on subsets of $[r]$ for all $i$. No independence between them is assumed.

In particular a loop at $i$ has probability $\mu\{S:i\in S\}$. For a nonempty $S$, the events $U_i=S$ for $i\in S$ are disjoint, so $|S|\mu(S)\le1$. More generally, $|S|\Pr(S\subseteq U_i)\le1$. The sum of the probabilities of the two opposite arcs gives $p_i+p_j\le1$ for $i\ne j$, where $p_i=\Pr(i\in U_i)$.

**Equivalent question.** Do there exist constants $\delta>0$ and $C>0$ such that, for every sufficiently large $r$, such a law exists with
$$
     \Pr(|U_1|\ge\delta r)\ge\delta,\qquad
     |\operatorname{supp}\mu|\le Cr?
$$
One can replace the two inequalities by the single requirement
$$
   \Pr\bigl(|U_1|\ge\delta r,\ \mu(U_1)\ge\delta/r\bigr)\ge\delta
   \tag{1}
$$
for some possibly smaller $\delta$. Indeed atoms below $\eta/r$ have total mass at most $C\eta$ under the support bound. In the reverse direction, replace each set failing the size or mass tests in (1) by the empty set, preserving both requirements on the random digraph. The remaining support has at most $1+r/\delta$ atoms.

## From a properly coloured table to a common marginal

Start with $r$ rows, $s$ columns and $m$ colours and write $S_y$ for the rows incident with column $y$. Use $m+s$ equally likely times. In row $i$, assign column $y$ to time $t$ equal to its colour when the position is filled, and to time $m+y$ otherwise. This assignment of columns to times is injective by properness. At time $t$, put $U_i(t)=S_y$ for the assigned column, or $\varnothing$ for an unused time.

The law in every row is the multiset of the $S_y$ augmented with $m$ empty sets, with equal weights. Opposite arcs cannot occur at a dummy time, since each sender at that time lies outside $S_y$. At an actual colour, mutual arcs between two rows would give both crosses between two edges of the same colour. The converse holds for a proper table as well. In particular
$$
      \mathbb E |U_i|=\frac{|E|}{m+s}.
$$
With $s=r$, $m\le C_0r$ and $|E|\ge d r^2$ this gives mean at least $d r/(1+C_0)$ and the required constants. To start from an arbitrary coloured graph, a random cut, padding by isolated vertices and splitting the colours of bounded multiplicity suffice, as in [the review of the column construction](../review/columns.md).

## From common marginals to colours

Assume (1). Use as columns only the atoms $S$ satisfying both tests. Sample $r$ independent copies of the whole digraph, one per colour. At trial $t$ put an edge of colour $t$ in position $(i,S)$ whenever $U_i(t)=S$ and $i\in S$. Each trial gives a matching since two such rows cannot occupy the same $S$. Use the first trial that places an edge in a position. Every occupied position $(j,S)$ has $j\in S$. If both crosses between edges of trial $t$ were present, their two rows would have had opposite arcs in that trial.

The expected number of occupied positions is
$$
 \sum_{S\ \mathrm{passing}} |S| \bigl(1-(1-\mu(S))^r\bigr)
 \ \ge\ (1-e^{-\delta}) \sum_{S\ \mathrm{passing}} |S|
 \ \ge\ (1-e^{-\delta})\delta^3 r^2.
$$
In the last inequality, $|S|\mu(S)\le 1$ and $|S|\ge\delta r$ give $\mu(S)\le1/(\delta r)$, and the total passing mass is at least $\delta$. Thus at least $\delta^2r$ columns pass. Each contains at least $\delta r$ rows.

There are at most $r/\delta$ columns. Given $n$, take $r=\lfloor n/(1+1/\delta)\rfloor$ and add isolated vertices. The number of colours is at most $r$ and the expected lower bound is a positive constant times $n^2$. A realisation attains at least that many edges. This gives exactly the quantifiers in the original existence question.

## What remains

A probability law on orientations has no prescribed support size in this formulation. Only the single-vertex marginal is restricted. Dyadic or rational probabilities and an integral decomposition are unnecessary for a construction. For a negative answer it would suffice to prove that for every fixed $\delta>0$ the probability in (1) tends uniformly to zero as $r$ tends to infinity. The elementary inequalities at the beginning allow probability bounded below and do not give that conclusion.
