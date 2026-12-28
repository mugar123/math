# Repeated choices and small singular values in a law of tournaments

28 December 2026. A restricted result on Erdős problem 810.

## The statement

Let $H$ be an $r$ by $N$ matrix of signs. In a random round $t$ each vertex $i\in[r]$ chooses a label $Y_i^t\in[N]$. Suppose each choice individually is uniform on the labels, and suppose

$$
             H_{i,Y_j^t}=-H_{j,Y_i^t}\qquad(i\ne j).            \tag{1}
$$

There is no independence assumption within the round. Different labels may have the same column of $H$. This is the [common law of out-neighbour sets](orientations.md) when the sets are sampled from a uniform list and exactly one of the two arcs is present on every distinct pair. Write $q_t$ for the number of labels chosen twice and $\rho=\mathbb E q_t/N$. Let $d_M(H)$ count the eigenvalues of $H H^\top$ at most $M^2$, with multiplicity. In particular we use the singular values of the **unnormalised** matrix and include left null directions.

**Theorem.** For $N\to\infty$ and $r/N\to1$, for every fixed positive integer $L$,

$$
        \frac{d_{4L}(H)}{N}\ \ge\ \frac{\rho^2}{2}-\frac{2}{L}-o(1).
                                                                  \tag{2}
$$

**Corollary.** There are absolute constants $c,\eta,M>0$ such that, for all sufficiently large $N$, at least one of the following holds.

* $r\le N-cN/\log N$.
* $d_M(H)\ge\eta N$.

In the second alternative the matrix is within $M\sqrt r$ in Frobenius norm of one of rank at most $r-\eta N$. Neither alternative rules out the common law at a fixed ratio such as $N=2r$. In problem 810 there can also be pairs with neither arc present. All the arguments below use (1).

We first prove (2). The key point is that two rounds with many missing labels in common could keep high rank by pairing the vertices into many alternating cycles. We show that, on average, there are at most about half as many cycles as common omissions.

## 1. Two matchings

At most two vertices choose any one label, since their signs at it must be pairwise opposite. Let $V_t$ be the set of used labels, $B_t$ the set of missing labels, and $R_t$ the set of labels chosen twice. Thus

$$
           |V_t|=r-q_t,\qquad |B_t|=N-r+q_t .
$$

Make a matching $M_t$ on the vertices by joining the two vertices choosing each $y\in R_t$ and marking their edge with $y$. For such an edge $ij$,

$$
    \{z:H_{i,z}\ne H_{j,z}\}\cap V_t=\{y\}.                     \tag{3}
$$

Indeed $H_{i,y}$ and $H_{j,y}$ are opposite. For any other chosen $z=Y_k^t$, both signs at $z$ equal $-H_{k,y}$.

Take two independent rounds $t,s$. Retain parallel edges in $M_t\cup M_s$. Write $C_{ts}$ for the number of cycle components, including those of length two. Our cycle estimate is

$$
              2\mathbb E C_{ts}\ \le\ \mathbb E |R_t\cap B_s|+o(N).
                                                                    \tag{4}
$$

### Parallel edges

We include the induced matching argument from [the earlier spectral note](tournament-spectrum.md). Put $p_{ij}=\Pr(ij\in M_t)$ for unordered pairs. Then $\sum p_{ij}\le r/2$. For any fixed $\epsilon>0$ there are $O_\epsilon(N)$ pairs with $p_{ij}\ge\epsilon$. Sample $N$ independent rounds. Join a sample index to a label if a pair from this list chose that label in the sample. Give the edge the name of the pair and keep only the first edge at each label of each name.

Each name now gives an induced matching. By (3) the labels of its edges all distinguish the same two rows, and a sample with this name can use just one such label. The Ruzsa–Szemerédi theorem gives $o_\epsilon(N^2)$ edges. Equivalently, add the names as a third class of vertices and join each edge's endpoints to its name. The only triangles are the listed ones, they are edge-disjoint, and the graph triangle removal lemma applies. For an individual pair and label the probability $u$ of that event is at most $1/N$, so it is kept with probability $1-(1-u)^N\ge(1-e^{-1})Nu$. Consequently the heavy pairs have total probability $o_\epsilon(N)$. The expected number of parallel pairs is $\sum p_{ij}^2\le o_\epsilon(N)+\epsilon r/2=o(N)$ by sending $\epsilon$ to zero.

### Chords in a cycle

In a cycle of length at least four, call a mark shared if it lies in $V_t\cap V_s$. If a mark $y$ on the cycle is shared, it occurs once on each side of the cycle's alternating edge list. Indeed the sign in column $y$ changes along an edge precisely at its mark by (3), and there must be an even number of changes on the cycle. Draw a chord between the two occurrences in cyclic order. Each chord joins a $t$-edge to an $s$-edge. The other marks on the $t$-edges belong to $R_t\cap B_s$.

An adjacent pair of occurrences of the same mark would give $Y_i^t=Y_i^s$ at their common vertex. The expected number of such vertices is $r/N$. We will also exclude short cycles where **two adjacent edges have marks whose chords cross**, in the sense that their four ends alternate.

## 2. A triangle removal argument for adjacent edges

Fix a length bound $K$. For every $y$ we bound the probability that a cycle of length between $4$ and $K$ has a chord of mark $y$ and that its $t$-end is next to the $s$-end of a crossing chord. We claim this is $o_K(1)$ uniformly in $y$. This time the removal lemma will be applied to two classes of sample indices and a class of labels.

When $y\in R_t$ let $i_t$ be the smaller endpoint of its edge, and use $i_s$ on the other side. Link $t,s$ if $y$ forms a chord on a cycle of the specified lengths. For a linked pair, among the labels $z\in V_t\cap V_s$ we have

$$
                 H_{i_t,z}\ne H_{i_s,z}                         \tag{5}
$$

for at most $K$ labels. A change requires a mark $z$ on that cycle by (3). Moreover every chord crossing the $y$-chord gives (5). In walking from a vertex of the $t$-edge of $y$ to a vertex of the $s$-edge of $y$, we pass just one of the two changes at the crossing mark. The choice of endpoint on each $y$-edge is immaterial for $z\ne y$.

Sample two independent lists of $N$ rounds, independently within each list as well. Use the links between their sample indices. For one of the two possible signs $a$, join the left sample index to $z$ when $y\in R_t$, $z\in V_t$ and $H_{i_t,z}=a$. Join the right sample index to $z$ with the corresponding tests for $s$ and sign $-a$. There are at most $KN^2$ triangles. For each sign they can all be hit by $o_K(N^2)$ graph edges, uniformly over the samples.

For every pair of sample indices exhibiting the claimed bad event, select one witnessing adjacent mark $z$ deterministically from the two rounds. This gives one of these triangles. The edge between the sample indices is used just once. We verify that a small cover cannot hit many selected triangles by either of the other edge types.

* For a given left round $t$ and a fixed $z$, the right round has to choose $z$ at one of the two endpoints of the $t$-edge marked $y$. This has probability at most $2/N$.
* For a given right round $s$ and fixed $z$, the left round has to choose $y$ at one of the at most two vertices choosing $z$ in $s$. Again the probability is at most $2/N$.

Thus on each sample-index to label edge the selected multiplicity has bounded second moment. For example, conditionally on the left sample it is bounded by the count of successes in $N$ independent trials of probability at most $2/N$. The expected sum of squares over all three edge types is $O(N^2)$. Cauchy–Schwarz against the size of the cover, followed by expectation, gives $o_K(N^2)$ selected triangles. This proves the claimed probability bound. Interchanging the rounds gives the other direction of adjacency. Summing over $y$ costs $o_K(N)$ exceptional cycles in expectation.

## 3. Paying for the cycles

Consider one remaining cycle of length between $4$ and $K$. If there are no chords, at least two of its $t$-edges have marks missing in $s$. Otherwise choose a chord. On each of the two sides of this chord find a subarc with chord endpoints as its boundary and no chord wholly in the interior. This can be done by starting with the closed arc on that side and shrinking to a chord strictly inside while one exists. Endpoints of different chords are disjoint.

The boundary of each resulting arc consists of a $t$-end and an $s$-end. They are nonadjacent, so there are at least two internal positions, one of each kind. The internal position next to the $s$-end is a $t$-edge. It cannot be paired to another internal position by minimality, and a chord going outside would cross the boundary chord with adjacent ends. Thus its mark is missing in $s$. We obtain two distinct $t$-edges, one from each side. All the marks charged in this way are different, even across components.

There are at most $r/K$ cycles longer than $K$. Together with the estimates for exceptional and parallel cycles, this gives
$$
          2\mathbb E C_{ts}\le \mathbb E |R_t\cap B_s|+2r/K+o_K(N).
$$
Taking the limit at fixed $K$ and then letting $K$ grow proves (4).

## 4. The singular values

Set $Z=V_t\cap V_s$. On the columns $Z$, row differences on the edges of the two matchings form a matrix of operator norm at most $2\sqrt2$. By (3) each edge gives at most one nonzero entry, of absolute value two, and each label occurs at most twice.

The multigraph has $r-q_t-q_s+C_{ts}$ components including isolated vertices, all paths or cycles. Partition each into successive pieces of at most $L$ vertices, breaking cycles open. There are at most
$$
                   r-q_t-q_s+C_{ts}+r/L
$$
pieces. On $Z$ replace each row by the first row in its piece. This has operator error at most $2\sqrt2 L$, since within each piece one takes successive partial sums of the edge differences. The partial sum matrix has both maximum absolute row sum and maximum absolute column sum at most $L$. Keep the $N-|Z|$ other columns unchanged. The resulting rank is at most the number of pieces plus $N-|Z|$. By the singular value minimax principle,

$$
       d_{4L}(H)\ \ge\ |B_t\cap B_s|-C_{ts}-2(N-r)-r/L.
$$

Put $b_y=\Pr(y\in B_t)$. The mean number of choices of $y$ is $r/N$, so $\Pr(y\in R_t)=b_y+r/N-1$. Independence of rounds gives
$$
   \mathbb E |B_t\cap B_s|=\sum_y b_y^2,\qquad
   \mathbb E |R_t\cap B_s|=\sum_y b_y^2+(r/N-1)\sum_y b_y .
$$
Now (4) and $\sum b_y=N-r+\mathbb E q_t$ yield (2) by Cauchy–Schwarz.

## 5. Isolated repetitions are impossible near equal sizes

Suppose along a sequence $r/N\to1$ there is a round $t_0$ in the support with $0<q_{t_0}=o(N)$. Two rows choosing the same label in that round differ on at most $N-r+q_{t_0}+1=o(N)$ labels by (3). Denote these rows by $i,j$ and their number of differences by $d$.

In every round the two chosen columns $Y_i,Y_j$ differ in at most $2d+2$ entries. Indeed in row $k\ne i,j$ their disagreement requires the rows $i,j$ to differ on $Y_k$, and any label is chosen at most twice. Also $\Pr(Y_i=Y_j)\le d/N$. By uniformity, all but $o(N)$ columns therefore have another column within distance $2d+2$.

For any threshold $h=o(N)$ the pairs of different labels at Hamming distance at most $h$ form a matching for all large orders. If two such pairs shared a label, the three columns would agree on at least $r-2h$ rows. At most two of these rows can choose any of the three labels in a round, since their common signs must be pairwise opposite. The expected number is at least $3(r-2h)/N>2$.

In $t_0$ all but $o(N)$ columns are chosen exactly once. Thus a fixed matching of close columns gives a matching $F$ of $r-o(N)$ **endpoints** among the rows choosing these columns singly in $t_0$. Each of its row pairs differs on at most
$$
               d'=2d+2+2+N-r+q_{t_0}=o(N)
$$
columns. On $V_{t_0}$ this follows by (1), charging at most two extra disagreements to the pair itself and the rest to differing entries in the close columns.

Use a new random round. For every endpoint $x$ of $F$, write $u$ for its partner and $a=Y_x$, $b=Y_u$. Either $H_{x,a}\ne H_{u,a}$ or $H_{x,a}\ne H_{x,b}$ by (1). In the second case $a,b$ are distinct and are partners in the fixed column matching of threshold $2d'+2$, by the same comparison of rows and columns as above. The first possibility has expected count at most $rd'/N$ over the endpoints. The second has expected count at most $2d'+2$, by summing the column differences over the at most $N$ ordered partners and using uniformity of $Y_x$. Both counts are $o(N)$, a contradiction.

## 6. Proof of the corollary

The [earlier spectral estimate](tournament-spectrum.md) gives $r\le(1+o(1))N$ for arbitrary such laws. To see the asserted existence of absolute constants, suppose it fails. For each positive integer $j$ choose a counterexample of increasing order with $c=\eta=1/j$ and $M=4j$. Then $r/N\to1$ and for every fixed $L$ we have $d_{4L}(H)/N\to0$. By (2), first fixing $L$ and then increasing it, $\rho\to0$.

The preceding section implies that $\Pr(q_t>0)\to0$. Otherwise, on a subsequence of positive repetition probability bounded away from zero, at least one repeating round would have $q_t=o(N)$. Condition on the rounds with no repetitions. Each vertex-label pair now has probability at most $2/N$ for large orders. In particular $r\le N$.

Add $N-r$ unused rows of arbitrary signs. Each round is now a partial matching in an $N$ by $N$ sign matrix. On distinct matched positions the two crossed signs are always opposite by (1). [Theorem 2 of the swap list estimate](swap-lists.md) applies with $C=2$, $a=1-r/N$ and $b=r/N^2$. Its exact-sign consequence gives $1-r/N\ge c_2/\log N$ with $c_2>0$ fixed. This contradicts the counterexamples for large $j$.

## Finite checks

Run `python3 -B experiments/tournament_cycles.py` (NumPy). The [program](../experiments/tournament_cycles.py) tests the two-arc count by enumerating the partial pairings of even to odd positions without adjacent ends on cycles up to length 16. It checks every ordered pair of rounds from the [six-vertex witness](../outputs/tournament6.json), restrictions of that witness, and a law on three vertices. In the unrestricted witness, 12 ordered pairs have a six-cycle requiring a crossing with adjacent ends. The estimate for exceptional cycles is asymptotic. The counts and changes of sign are exact. The singular value and rank checks have numerical tolerance $10^{-8}$. See the [archived output](../outputs/tournament-cycles.txt).
