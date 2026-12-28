# A gap for the number of labels in a common law of tournaments

28 December 2026. A restricted result on Erdős problem 810.

## 1. Statement

Let $H$ be an $r$ by $N$ matrix of signs. In a random round $t$ let $Y_1^t,\dots,Y_r^t$ each be uniform on $[N]$, with arbitrary dependence within the round. Suppose that almost surely

$$
                 H_{i,Y_j^t}=-H_{j,Y_i^t}\qquad(i\ne j).            \tag{1}
$$

The map $i\mapsto Y_i^t$ need not be injective. Even identical columns can have different labels.

**Theorem.** There is an absolute constant $c>0$ such that for all sufficiently large $N$,

$$
                        r\le N-cN/\log N.                          \tag{2}
$$

In the [formulation by orientations](orientations.md) this treats the case of tournaments with a marginal law uniform on a list. A tournament has exactly one of the opposite arcs on each distinct pair. This condition is stronger than the prohibition of mutual arcs in the general problem. Also (2) leaves open the case of $N=2r$ even for tournaments.

We use three earlier estimates. The [spectral bound](tournament-spectrum.md) gives $r\le(1+o(1))N$. From [the two-round argument](tournament-cycles.md) we use the elementary facts on repeated choices, the exclusion of isolated repetitions in Section 5, and the graph triangle removal method of Section 2. Finally the [swap list estimate](swap-lists.md) supplies the gap when the probability of injectivity is bounded below.

Our main claim is that whenever $r/N\to1$ the mean number of repeated labels is $o(N)$. Here is an outline. We separate singular values that stay bounded from those that grow. At least half the directions must be in the second part. On this part a rank comparison gives a lower bound for the contribution from cycles of two independent rounds. We estimate the same contribution from above by studying which signs change along the cycle. The two bounds are incompatible if a positive fraction of the labels are repeated.

## 2. An approximate intertwining

Throughout the proof of the main claim take $r/N\to1$. We can pass to subsequences freely, starting with a subsequence on which the fraction of repeated labels in expectation has a limit. Use counting norms and put $n=\max(r,N)$. Pad all the matrices below with zeros to order $n$ whenever necessary. Write $W_t$ for the matrix whose $i$th column is the coordinate vector of $Y_i^t$ for $i\le r$. Let $D_t$ be diagonal with entries $H_{i,Y_i^t}$ for $i\le r$. Suppress $t$ in single-round identities. We have

$$
 HW+W^\top H^\top=2D,\qquad
 \|W\|_{\rm op}\le\sqrt2,\qquad
 \|\mathbb E WW^\top-I\|_F+\|\mathbb E W^\top W-I\|_F=o(\sqrt n).       \tag{3}
$$

Indeed each label is chosen at most twice. The first expectation on the real coordinates is $(r/N)I$. For the second, the off-diagonal entries $p_{ij}=\Pr(Y_i=Y_j)$ satisfy $\sum_{i\ne j}p_{ij}^2=o(n)$ by the parallel edge argument in [Section 1 of the two-round note](tournament-cycles.md). Padding adds $o(n)$ to the squared errors.

Take $H=U\Sigma V^\top$, with $\Sigma$ diagonal of entries $\sigma_i\ge0$. Put $B=V^\top W U$ and $J=U^\top D U$. Thus

$$
 \sigma_i B_{ij}+\sigma_j B_{ji}=2J_{ij},\qquad
 \sum_i\left|\mathbb E\sum_j(B_{ij}^2-B_{ji}^2)\right|=o(n).          \tag{4}
$$

The last estimate follows from (3) and Cauchy–Schwarz. For each integer $m\ge1$ put $I_m=\{i:\sigma_i\le m\}$. Pass to a subsequence with $|I_m|/n\to\beta_m$ simultaneously for all $m$, and put $\beta=\lim_{m\to\infty}\beta_m$. Then

$$
 \lim_{m\to\infty}\limsup_{n\to\infty}\frac1n
 \mathbb E\sum_{i\in I_m,j\notin I_m}(B_{ij}^2+B_{ji}^2)=0.          \tag{5}
$$

To see this, the two sums differ by $o(n)$ in expectation. For $l>m$ the sum of $B_{ji}^2$ over $j\in I_l\setminus I_m$ and $i\in I_m$ is at most $2|I_l\setminus I_m|$. For $j\notin I_l$, (4) bounds it by $(8+2m^2)n/l^2$, using $\|B\|_F^2,\|J\|_F^2\le n$. First take $n\to\infty$, then $l\to\infty$, and finally $m\to\infty$.

## 3. At most half the singular values stay bounded

For $s\ge0$ put $f(s)=1/(1+s)$ and $g(s)=s^2 f(s)/2$. Fix $m$. In this section abbreviate $I_m$ to $I$, and set $f_i=f(\sigma_i)1_{i\in I}$. The cutoff here matters. For $a=\sigma_iB_{ij}$ and $b=\sigma_j B_{ji}$ define
$$
             T_{ij}=(a+b)(f_i a+f_j b).
$$
A diagonal sampling identity gives
$$
 \mathbb E\sum_{i,j}T_{ij}
 =4\mathbb E\langle D,U\operatorname{diag}(f_i\sigma_i)V^\top W\rangle_F
 =\frac4N\sum_{i\in I}\frac{\sigma_i^2}{1+\sigma_i}=o_m(n).           \tag{6}
$$
In the second equality each $Y_i$ is uniform. Both indices outside $I$ give zero, and the sum of absolute values over the cross terms, in expectation divided by $n$, tends to zero in the double limit of (5). This follows by Cauchy–Schwarz from $a+b=2J_{ij}$ and $\sigma_i f_i\le1$.

For $i,j\in I$ write $g_i=g(\sigma_i)$ and use
$$
             L_{ij}=T_{ij}-(g_i-g_j)(B_{ij}^2-B_{ji}^2).
$$
This is a nonnegative quadratic form in $B_{ij},B_{ji}$. Its eigenvalues on the sum and difference directions are
$$
      \frac12(\sigma_i\pm\sigma_j)
             \big(\sigma_i f(\sigma_i)\pm\sigma_j f(\sigma_j)\big).
$$
For $i,j\in I_k$ with $k\le m$ we even have
$$
              L_{ij}\ge \frac{(a+b)^2}{2(1+k)^2}.                  \tag{7}
$$
Indeed $s/(1+s)$ has derivative at least $(1+k)^{-2}$ on $[0,k]$ and vanishes at zero. Compare with the quadratic form for constant $f=1$, which equals
$$
 \tfrac14(\sigma_i+\sigma_j)^2(B_{ij}+B_{ji})^2+
 \tfrac14(\sigma_i-\sigma_j)^2(B_{ij}-B_{ji})^2
 =\tfrac12\big[(\sigma_i B_{ij}+\sigma_j B_{ji})^2+
                (\sigma_j B_{ij}+\sigma_i B_{ji})^2\big].
$$

We bound the cost of the subtraction by using $g_i-g(m)$ in the row sums in (4). In expectation,
$$
\begin{aligned}
 \sum_{i,j\in I}\mathbb E(T_{ij}-L_{ij})
  &=2\sum_{i\in I,j\notin I}(g(m)-g_i)\mathbb E(B_{ij}^2-B_{ji}^2)
      +o_m(n)\\
  &\ge -4n/m+o_m(n).                                             \tag{8}
\end{aligned}
$$
For the inequality use
$$
 B_{ji}^2-B_{ij}^2\le\frac{4J_{ij}^2}{\sigma_j^2-\sigma_i^2}
       \qquad(\sigma_j>m\ge\sigma_i),
$$
which follows by completing a square in (4), and $0\le g(m)-g_i\le (m-\sigma_i)/2$. Equations (5)–(8) give, for each fixed $k$,
$$
                \mathbb E\sum_{i,j\in I_k}J_{ij}^2=o_k(n).
$$

The symmetric matrix $J$ is orthogonal on a subspace of codimension $n-r=o(n)$, with the remaining singular values zero. Its compression to $I_k$ has squared Frobenius norm at least $r-2(n-|I_k|)$, since deleting each row or column costs at most one. Hence $\beta\le1/2$. Write $h=1-\beta\ge1/2$.

## 4. The growing singular spaces

By (5) and a diagonal choice of integers $m=m(n)\to\infty$ sufficiently slowly we have
$$
 |I_m|/n,\ |I_{m^2}|/n\to\beta,\qquad
 \mathbb E\sum_{i\in I_m,j\notin I_m}(B_{ij}^2+B_{ji}^2)=o(n).
$$
For the first two limits use convergence at each fixed $m$ and $m^2$ before increasing $m$. Let $P$ and $Q$ be the orthogonal projections onto the left and right singular vectors with indices outside $I_m$. In particular both have rank $hn+o(n)$. We have
$$
             \mathbb E\|W P-QW\|_F^2=o(n).                         \tag{9}
$$
This is (5) in the two original bases. We use two consequences.

**Diagonal entries.** In the original coordinates,
$$
      \sum_{i\le r}|P_{ii}-h|+\sum_{y\le N}|Q_{yy}-h|=o(n).          \tag{10}
$$
Indeed, premultiplying the error in (9) by $W^\top$ costs a bounded factor. The expected sum of the absolute diagonal errors is $o(n)$. In $W^\top WP$ the additional term beyond $P_{ii}$ on each real diagonal position is $P_{ji}$ if $j$ is the partner of $i$. In total these cost at most $\sum_{i\ne j}p_{ij}|P_{ji}|=o(n)$ in expectation, by Cauchy–Schwarz. In $W^\top QW$ the corresponding entry is $Q_{Y_i,Y_i}$. It follows that
$$
       \frac1N\sum_{i\le r,y\le N}|P_{ii}-Q_{yy}|=o(n).
$$
Both diagonal means tend to $h$, proving (10).

**Commutation.** Let $A_t$ be the symmetric adjacency matrix of the matching of equal choices $M_t$ and let $E_t$ be the orthogonal projection onto the span of $e_i-e_j$ over its edges. On real coordinates $A_t=W_t^\top W_t-I$ and $E_t=(A_t^2-A_t)/2$. Thus
$$
     \mathbb E\big(\|[P,A_t]\|_F^2+\|[P,E_t]\|_F^2\big)=o(n),         \tag{11}
$$
where $[P,A]=PA-AP$. To see this compare $W^\top W P$ and its transpose with $W^\top QW$ by (9). All the matrices in (11) vanish on padded coordinates.

## 5. Counting the dimensions on two rounds

As in [the two-round note](tournament-cycles.md), take independent rounds $t,s$. Use $B_t$ for the set of missing labels, $V_t$ for the labels used and $R_t$ for the labels used twice. These are sets, distinct from the matrix $B$ of Section 2. Let $T$ project onto the sum of the two edge-difference spaces of $E_t,E_s$, and $C$ onto their intersection. On a path component of $M_t\cup M_s$ the intersection is zero. On each cycle it is the line spanned by the unit vector with alternating signs of equal magnitude, also for parallel edges.

We first check
$$
        \mathbb E\operatorname{tr}(PT)
        =h\mathbb E(q_t+q_s)-\mathbb E\operatorname{tr}(PC)+o(n),
        \qquad q_t=|R_t|.                                         \tag{12}
$$
The individual edge spaces have $\mathbb E\operatorname{tr}(PE_t)=h\mathbb E q_t+o(n)$ by (10) and the off-diagonal partner estimate used there. We justify replacing $E_t+E_s$ by $T+C$ inside this expected trace.

On any component of at most $K$ vertices, compress $P$ to the component. If its compression commutes with the two edge projections, the trace identity is exact. Diagonalise the compression and on each eigenspace apply the usual dimension formula for the sum and intersection of the two invariant subspaces there. In the actual calculation the total error is $o_K(n)$ in expectation for fixed $K$. In fact both commutators after compression are the corresponding compressions of the commutators in (11). The sum of their squared norms is bounded by the global sum. For each of the finitely many component types, on the compact set of positive contractions the trace error tends uniformly to zero as the two commutators tend to zero. Equivalently, discard components with either norm above a fixed threshold and then decrease that threshold.

On components larger than $K$ we can use just their number, at most $r/K$. On a component with $v$ vertices, $T$ has codimension one and $C$ has dimension at most one. The diagonal of $E_t+E_s$ equals one except possibly at the ends of a path. Thus each component costs at most four plus the sum of the absolute off-diagonal entries of $P$ at its matched pairs, counted with their multiplicities. The latter terms total $o(n)$ in expectation. Taking $K$ large proves (12).

We next prove
$$
                \mathbb E\operatorname{tr}(PT)
                 \ \le\ h\mathbb E|B_t\cup B_s|+o(n).              \tag{13}
$$
Fix an integer $L\ge1$. Break each path or cycle into pieces of at most $L$ consecutive vertices. Let $T_L$ project onto the span of the internal consecutive differences of the pieces. Its range lies in that of $T$, with codimension there at most $r/L$. For $Z=V_t\cap V_s$ and $u$ in the range of $T_L$,
$$
                \|(H^\top u)|_Z\|\le 2\sqrt2 L\|u\|.              \tag{14}
$$
Indeed the rows of $H$ on $Z$ differ along a matched edge only at its mark, where the difference has magnitude two, if the mark belongs to $Z$. Each mark occurs at most twice. Subtract the first row of each piece from all its rows and sum the edge differences consecutively, exactly as in [Section 4 of the two-round note](tournament-cycles.md). This operation has no effect against $u$, which sums to zero on every piece.

Fix $0<\delta<1$. On the range of $T_L$ retain the eigenspaces of $T_L P T_L$ of eigenvalue at least $\delta^2$. They have total dimension at least $\operatorname{tr}(P T_L)-\delta^2 n$. Intersect with the orthogonal complement of the left singular vectors in $I_{m^2}\setminus I_m$, losing $o(n)$ dimensions. For each retained vector $u$,
$$
         \|H^\top u\|\ge m^2\delta\|u\|,\qquad
         \|(I-Q)H^\top u\|\le m\|u\|.
$$
The map is injective there. By (14), every unit vector in the image is within $2\sqrt2 L/(m^2\delta)$ of the coordinate space on $B_t\cup B_s$, and within $1/(m\delta)$ of the range of $Q$. Padded columns of the image are zero. With $F$ denoting the coordinate projection on $B_t\cup B_s$, each such unit vector $v$ has $\|FQv\|\ge1-o(1)$ uniformly at fixed $L,\delta$. Summing squares over an orthonormal basis of the image bounds its dimension by
$$
          \|FQ\|_F^2+o(n)=\operatorname{tr}(FQ)+o(n)
                         =h|B_t\cup B_s|+o(n),
$$
using (10). This proves (13) after sending $\delta$ to zero and $L$ to infinity.

Since $|B_t|=N-r+q_t$, (12) and (13) give the lower bound
$$
              \mathbb E\operatorname{tr}(PC)
                 \ \ge\ h\mathbb E |B_t\cap B_s|-o(n).            \tag{15}
$$

## 6. Which pairs of vertices can have a large projection entry?

Fix $K$ and consider cycles of length at most $K$. Two parallel edges account for $o(n)$ cycles in expectation by (3). Ignore these. As before, (1) gives
$$
      \{z:H_{i,z}\ne H_{j,z}\}\cap V_t=\{y\}
$$
for the edge $ij$ with mark $y$ in $M_t$. A mark on the cycle that is used in both rounds occurs once on a $t$-edge and once on an $s$-edge of the same cycle. This follows by the parity of sign changes in its column. Call these two occurrences the ends of a chord, drawing the diagram in the cyclic list of **edges**. Chords cross if the ends alternate. Except for $o_K(n)$ cycles in expectation, there are no adjacent ends of the same chord and no adjacent ends of crossing chords, by [Section 2 and the preceding adjacency estimate](tournament-cycles.md).

Here is a further restriction. For fixed $\epsilon>0$, except for $o_{K,\epsilon}(n)$ cycles in expectation, we have
$$
                          |P_{ij}|<\epsilon                        \tag{16}
$$
whenever $i$ is a vertex of a $t$-edge and $j$ is a vertex of an $s$-edge whose marks are either equal or belong to crossing chords. In fact each row and column of $P$ has at most $\epsilon^{-2}$ entries of absolute value at least $\epsilon$. For equal marks the expected number of exceptions is at most $r\epsilon^{-2}/N$ by independence and uniform marginals.

For crossing marks use the same triangle argument, with the following details to account for the change. Fix the $t$-mark $y$. Link two rounds when the chord of $y$ is on a cycle of length at most $K$. Write $i_t,i_s$ for the smaller vertex at the two respective ends of the chord. A linked pair has at most $K$ common labels $z$ with $H_{i_t,z}\ne H_{i_s,z}$, all on the cycle, and these include every crossing mark. In two independent lists of $N$ independent samples use the link graph and the labels as the third vertex class. For either sign, connect left samples having $y$ repeated to their used labels with that sign at $i_t$, and right samples having $y$ repeated to their used labels with the opposite sign at $i_s$. The two graphs have at most $KN^2$ triangles each.

If (16) fails on a crossing with $t$-mark $y$, select one witnessing $s$-mark $z$ per bad sample pair. The resulting triangles have multiplicity at most one on links. Given $t$ and $z$, the label $z$ must be chosen by $s$ at one of at most $2\epsilon^{-2}$ vertices, found by looking up the large entries of $P$ from the two endpoints of the $y$-edge in $t$. Given $s$ and $z$, the same argument bounds by $2\epsilon^{-2}$ the possible vertices where $t$ must choose $y$. Thus the conditional probabilities are at most $2\epsilon^{-2}/N$. The expected sum of squared edge multiplicities is $O_\epsilon(N^2)$. The triangle removal lemma and Cauchy–Schwarz give $o_{K,\epsilon}(N^2)$ selected triangles in expectation, uniformly in $y$. Dividing by $N^2$ and summing over $y$ proves (16).

We will also use (16) for any two vertices at distance one or two on the cycle. Put $p_{ii}=0$ in the matrix $p=(p_{ij})$. For distance one use the partner estimate from Section 4. For distance two, the expected sum of the absolute entries along all paths of the form $t$ then $s$ is at most
$$
               \sum_{i,j}|P_{ij}|(p^2)_{ij}\le \|P\|_F\|p^2\|_F=o(n),
$$
by independence and $\|p\|_{\rm op}\le1$, $\|p\|_F=o(\sqrt n)$. The order $s,t$ gives the same estimate. We may therefore discard $o_\epsilon(n)$ cycles in expectation. We can make the following additional requirements on each remaining component of length at most $K$ at the same cost.

* Every diagonal entry of its compression of $P$ differs from $h$ by at most $\epsilon$.
* This compression commutes with the two matching adjacency matrices to Frobenius error at most $\epsilon$.

These statements follow directly from (10) and (11).

## 7. The cycles with the fewest unshared marks

Consider one remaining cycle of length $2k\le K$. Write $f$ for the number of $t$-edges with mark missing from $s$. There are also $f$ positions with no chord on the $s$ side, since each chord uses one position of each type. By [the two-arc argument](tournament-cycles.md), $f\ge2$.

**Claim.** When $f=2$, the compression of $P$ to the cycle equals $hI$ up to an entrywise error $O_K(\epsilon)$.

Number the vertices modulo $2k$ and let edge position $i$ stand for $\{i,i+1\}$. The two types of edges have opposite parities. The permutations that swap endpoints within each of the two matchings generate a transitive group on the cycle. Their product translates the even vertices by two and the odd vertices by minus two, in one order of multiplication.

For every odd $d$ between $3$ and $k$, we will find positions $i,i+d$ whose marks are the same or belong to crossing chords. If there are no chords then $k=2$ and there is nothing to show.

There are exactly four positions without chords, which we call holes. On each side of **every** chord, the open arc between its ends contains a hole of each type. Indeed, shrink to an innermost chord on that side, allowing the initial boundary itself, and take the two internal neighbours of its ends. There are at least two internal positions, since the ends are nonadjacent and of opposite parity. Neither neighbour can have a partner in the open interval by minimality or outside by the exclusion of adjacent crossing ends. The two neighbours have opposite types. Thus there are exactly two holes on each side.

The four holes separate four runs of paired positions. Every chord joins opposite runs. Write their lengths in order as $a,b,a,b$, with $a\ge1$ after a cyclic change. Hence $k=a+b+2$. Between two opposite runs the matching is in reverse order. For two successive positions in one run, the other order would give crossing chords with adjacent ends. This forces reversal throughout. The forward distances from the first run to its opposite are
$$
                 b+3,\ b+5,\ldots,\ 2a+b+1
$$
in some order. They are odd, so $b$ is even. For $b=0$ this already gives all the desired distances. For $b>0$, the same reasoning gives $a$ even. Every chord from the first run crosses every chord from the second. The forward distances from positions of the first to positions of the second include all integers from $2$ through $a+b=k-2$. In particular the odd ones give ends of opposite types. The remaining odd distance $k-1$ occurs between the first and third runs, by the display. This proves the assertion on odd distances.

We now use the commutation estimates. Conjugating by either matching permutation changes an entry by at most $\epsilon$. Pairs of vertices of opposite parity can be carried to adjacent vertices in at most $2k$ steps. Indeed the product described above preserves their sum modulo $2k$ and cycles the even vertex through all even positions. Each odd sum is realised by a consecutive pair. Thus entries between opposite parities are $O_K(\epsilon)$ by the distance one bound.

For vertices of the same parity the product translates both by the same step. Either single matching permutation changes both parities, preserving their difference. Hence all pairs with a given even offset can be compared at cost $O_K(\epsilon)$. For each of the odd $d$ just found, positions $i,i+d$ belong to opposite types. All four entries between their vertices have absolute value below $\epsilon$ by (16). These include the even offsets $d-1,d+1$. Together with the distance two estimate and symmetry, this covers every nonzero even offset. The diagonal estimate completes the proof of the claim.

## 8. Finishing the count

A cycle contributes to $\operatorname{tr}(PC)$ the quadratic form of $P$ at its unit alternating vector. For $f=2$ this is $h+O_K(\epsilon)$ by the claim. For $f\ge3$ it is at most one. Since the charged $t$-marks on different cycles are distinct, we obtain
$$
 \mathbb E\operatorname{tr}(PC)
 \le \max(h/2,1/3)\,\mathbb E |R_t\cap B_s|
       +O_K(\epsilon)n+o_{K,\epsilon}(n)+r/K .
$$
Here the last term counts longer cycles. Let $n$ tend to infinity, then $\epsilon$ to zero and then $K$ to infinity. By uniformity of each choice, $\Pr(y\in R_t)=\Pr(y\in B_t)+r/N-1$. Consequently
$$
       \mathbb E |R_t\cap B_s|=\mathbb E |B_t\cap B_s|+o(n).
$$
But $h\ge1/2$, so $\max(h/2,1/3)<h$. Comparing with (15) forces
$$
            \mathbb E |B_t\cap B_s|=\sum_y\Pr(y\in B_t)^2=o(n).
$$
It follows by Cauchy–Schwarz that $\mathbb E|B_t|=o(n)$ and $\mathbb E q_t=o(n)$. This proves the main claim along every sequence with $r/N\to1$.

If the probability of a repetition did not tend to zero along such a sequence, there would be a subsequence and supported rounds with $0<q_t=o(n)$. This is impossible by [Section 5 of the two-round argument](tournament-cycles.md). We can therefore condition on injective rounds, preserving $\Pr(Y_i=y)\le 2/N$ for large orders. Necessarily $r\le N$ on this tail. After adding $N-r$ unused rows we have the exact opposite crossed signs required in [Theorem 2 of the swap list estimate](swap-lists.md), with $C=2$. It follows that $r\le N-c_2 N/\log N$ for an absolute $c_2>0$.

Finally if (2) were false there would be a sequence with $r>N-o(N/\log N)$. The [earlier spectral estimate](tournament-spectrum.md) forces $r/N\to1$, so the preceding paragraph contradicts the choice of sequence. This proves (2).

## Finite checks

The [test program](../experiments/tournament_gap.py) checks (7) and the boundary inequality in (8) on rational inputs, with seed 810128043. It enumerates the diagrams with two unshared marks per side for cycle lengths through 16. For each admissible diagram it takes just the entry pairs supplied by Section 6 and closes them under the two matching permutations, obtaining every off-diagonal entry. The final tests on the finite tournament laws are numerical. They check (6), the finite boundary expression including the row imbalance, and the change of basis in (9) with tolerance $10^{-8}$. Run `python3 -B experiments/tournament_gap.py` (NumPy) and compare the [output](../outputs/tournament-gap.txt).
