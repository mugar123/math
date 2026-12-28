# Locating the exceptional pairs in a sequence of swaps

28 December 2026. A partial result on Erdős problem 810.

## The palette close to half the order

Let $A$ be a set of positions in an $n$ by $n$ table. Give the positions in $A$ a proper colouring with $m$ colours, requiring four distinct colours on every full rectangle with distinct rows and columns. In particular each colour is a matching. All logarithms below are natural.

**Theorem 1.** There is an absolute $c>0$ such that, for all sufficiently large $n$,
$$
 |A|\ge n^2/2 \quad\Longrightarrow\quad
 m\ \ge\ n/2+c n\frac{\log\log n}{(\log n)^2}.
 \tag{1}
$$
In the other direction, if $m\le n/2$, then
$$
             |A|\le n^2/2-c n^2/(\log n)^2.                  \tag{2}
$$

The main point of the argument is to distinguish two ways for a swap to fail to reverse a sign. An incomplete matching loses whole rows and columns. Errors on the remaining rectangle may be scattered. A few rows and columns meet any other matching in just a few positions. As a result, when the scattered errors are much rarer, the final product of swaps can identify each hidden step up to a list of small probability.

Estimate (2) also follows from [the earlier entropy argument](../team/810/construccion/parciales.md). The cost of losing rows and columns in that proof would only give the term $c n/(\log n)^2$ in (1). We will use the additional information in the list. We also obtain a bound of order $1/\log n$ for the fraction of missed rows in a model of exact sign changes on partial matchings. None of these bounds decides the existence of positive density with a linear palette.

## A sign estimate

Let $X,Y$ each have size $n$, let $H:X\times Y\to\{-1,1\}$, and draw a random partial bijection $p$ from $X$ to $Y$ with graph $M_p$. All probabilities refer to a fixed finite law $\nu$. For a fixed $C\ge1$ assume that
$$
             \Pr(e\in M_p)\le C/n\qquad (e\in X\times Y).      \tag{3}
$$
For each $p$ in the support and any **ordered** pair $x\ne u$ in its domain, assume
$$
    \big(H(x,p u), H(u,p x)\big)
                   \ne \big(H(x,p x), H(x,p x)\big).           \tag{4}
$$
Thus the two crossed signs cannot both equal the sign of either matched entry. Both conditions hold for a uniform choice among at least $n/C$ nonempty colours in the setting of Theorem 1, with $H=2\,1_A-1$. Condition (4) also holds when the crossed signs are always opposite, allowing arbitrary matched signs.

Write $a_p=1-|M_p|/n$ and let $b_p n^2$ count ordered pairs $x,u$ in the domain with $H(x,p u)=H(u,p x)$, **including** $x=u$. Put
$$
          a=\mathbb E a_p,\qquad b=\mathbb E b_p,\qquad d=a+b .
$$
In particular $b\ge(1-a)/n$.

**Theorem 2.** For all sufficiently large $n$ depending only on $C$, if $0<d\le 1/2$ then
$$
            d(\log n)^2\ \ge\ c_C\left(1+\log(d/b)\right)     \tag{5}
$$
for a constant $c_C>0$.

For example, if the crossed signs are opposite on every distinct pair, then $b=(1-a)/n$. Thus $a\ge c'_C/\log n$. Indeed when $d\le1/2$, (5) gives $d\ge c_C/(\log n)^2$ first, hence $\log(d/b)\ge(\log n)/2$ for large $n$. The case $d>1/2$ here is immediate.

### Separation of most rows and columns

It suffices to prove (5) along sequences with $n\to\infty$ and $d\to0$. In fact $b\ge1/(2n)$, so any sequence along which the ratio of the two sides without the constant tends to zero must have $d\to0$.

Distances between rows, or between columns, are Hamming distances divided by $n$. We show that for some constant $\kappa>0$ depending only on $C$, at least $0.99 n$ rows have pairwise distance greater than $\kappa$, and the analogous assertion holds for columns. We need some care when the signs on the matched positions vary.

Call a row or column good if its probability of being missed by $p$ is at most $1/20$. There are at most $20an$ other indices on either side. Fix $\kappa=10^{-5}/C$. Three good rows cannot have all three distances at most $8\kappa$. Indeed, with positive probability $p$ covers all three and the rows agree at all three image columns. The probability of failure is at most $3/20+9\cdot 8C\kappa$, by (3). On agreement, two of the three matched signs coincide and violate (4). The same proof applies to columns by taking inverses. Thus on each side the pairs of good indices at distance at most $4\kappa$ form a matching, by the triangle inequality.

Now consider the smaller matching of good row pairs at distance at most $\kappa$. Let $B$ be the set of its endpoints, and write $u$ for the partner of $x\in B$. For a given $p$, apart from an expected $o(n)$ endpoints, all of the following hold.

* Both $x,u$ are covered and $p x,p u$ are good columns.
* The matching misses at most $\kappa n$ rows.
* At most $\kappa n$ pairs counted by $b_p n^2$ have first row $x$, and the same bound holds for $u$.

Indeed the numbers of missed rows, bad columns and rows failing the last test have expectations at most $an,20an,bn/\kappa$, respectively. Passing to partners costs at most a factor two. The middle test fails with probability at most $a/\kappa$.

For such an endpoint the columns $p x,p u$ have distance at most $4\kappa$. For a covered row $v$ outside the two lists of exceptions in the last test we can compare $H(v,p x)$ and $H(v,p u)$ by comparing $-H(x,p v)$ and $-H(u,p v)$. The row distance costs $\kappa n$ positions, and the two lists and uncovered rows cost at most $3\kappa n$ more. Thus the two columns are partners in the fixed matching of close good columns.

By (4), at $(x,p x)$ either passing to the partner row or passing to the partner column changes the sign. The number of positions with the first property is at most $\kappa n^2$, and the second accounts for at most $4\kappa n^2$. Both sets are fixed independently of $p$. By (3) we get
$$
                    |B|\le 5C\kappa n+o(n).
$$
Discarding $B$ and all rows that are not good leaves the required set of separated rows. Interchanging the two sides proves the claim for columns.

### Missed coordinates and exceptional entries

Extend every partial map $p$ arbitrarily to a bijection $\bar p:X\to Y$, and use the swap
$$
               R_p(x,y)=(\bar p^{-1}y,\bar p x).
$$
On the product of the original domain and image, the sign reverses except at $b_p n^2$ positions. Outside this rectangle we count all $a_p n$ missed rows and all $a_p n$ missed columns as lost.

Take $\tau=10^{-8}\kappa/C$ and let $L$ be the greatest even integer at most $\tau/d$. For sufficiently large $n$ on our sequence we have $L\ge\tau/(2d)$. Draw $p_1,\ldots,p_L$ independently from $\nu$. Denote
$$
 U=R_{p_L}\cdots R_{p_1},\qquad A_*=\sum_{\ell=1}^L a_{p_\ell},
             \qquad B_*=\sum_{\ell=1}^L b_{p_\ell}.
$$
Every consecutive subword $V$ of length $s$ has a set of at most $2n A_*$ lost coordinates, counting both sides together. Outside their rows and columns the disagreement
$$
                 H(V e)\ne (-1)^s H(e)
$$
occurs at most $n^2 B_*$ times. Indeed, pull back the lost coordinates and exceptional positions at each step by the preceding part of the subword. Every step interchanges the two sides by bijections. Thus for $U$ the expected fraction of entries where $H(Ue)\ne H(e)$ is at most $L(2a+b)\le2\tau$.

### A short description of the final product

Write $U(x,y)=(u(x),v(y))$. Independently of the word sample $k=\lceil 64\kappa^{-1}\log n\rceil$ uniform rows and $k$ uniform columns with replacement. Let $S$ record both lists. Let $Z$ record the images of their members under $u$ and $v$, respectively. Its conditional entropy in nats is at most $2k\log n$.

From $S,Z$ estimate $u(x)$ by the separated row whose signs on the list of image columns best match the signs of $x$ on the original list of columns. Break ties in a fixed order. Use the other list to estimate $v(y)$ in the same manner. The estimates need not be bijective. Write $\widehat U$ for their product and let $E$ be the total number of incorrectly estimated rows and columns divided by $n$.

Conditional on the word, the images in each list are still independent and uniform. By the multiplicative Chernoff bound and a union bound, the lists separate each pair of separated rows, and each pair of separated columns, in at least $\kappa k/2$ places except with probability at most $2n^2 e^{-\kappa k/8}$. On success, any row whose image is separated and has fewer than $\kappa k/4$ discrepancies in the comparison with the true image is decoded correctly. The expected fraction of comparisons in error is at most $2\tau$ by the entry estimate for $U$. The same holds for columns. Thus
$$
                  \mathbb E E\le 0.02+16\tau/\kappa+o(1).
$$
By Markov's inequality, with probability at least $0.7$ for all sufficiently large $n$ we have both
$$
               E+2 A_*\le1/8,\qquad B_*\le 20 L b.           \tag{6}
$$
In fact the sum of the failure probabilities is at most $8(0.02+16\tau/\kappa+2\tau)+1/20+o(1)$.

### Listing the possibilities at a hidden step

Fix $j$ and write $Q=R_{p_{j-1}}\cdots R_{p_1}$, with the empty product interpreted as the identity. Put
$$
 V=U Q^{-1}=R_{p_L}\cdots R_{p_j},\qquad \widehat V=\widehat U Q^{-1},
 \qquad s=L-j+1 .
$$
The estimate is a function of $S,Z$ and the prefix $p_1,\ldots,p_{j-1}$. The errors of $\widehat U$ pull back to at most $nE$ coordinates for $\widehat V$.

List all $p$ for which at least $n/2$ entries $e$ of $M_p$ satisfy
$$
                     H(\widehat V e)\ne (-1)^s H(e).          \tag{7}
$$
On (6), each such matching must meet the exceptional positions of $V$ in at least $3n/8$ places. Indeed all lost or incorrectly estimated rows and columns together account for at most $n/8$ entries of any matching.

By (3), a fresh draw of $p$ has at most $C n B_*$ hits in expectation on that fixed set of exceptions. The list therefore has $\nu$-mass at most
$$
          (8/3)C B_* \le 60 C L b =: q .
$$
If the computed list has mass greater than $q$, replace it by the empty list. This rule uses only the available data. On (6) it changes nothing.

For the actual $p_j$, its swap fixes every entry of $M_{p_j}$. On this matching, $V$ acts as the shorter word $W=R_{p_L}\cdots R_{p_{j+1}}$. The sign predicted by this shorter length is opposite to the one tested in (7). The lost coordinates of $W$ and estimation errors for $V$ together cost at most $n/8$ matching entries on (6). Also $|M_{p_j}|\ge(1-A_*)n$. Choose the exceptional positions of $W$ using only that shorter word. By independence and (3), the expected number of hits on these positions by $M_{p_j}$ is at most $C n L b$. Thus except on an event of probability at most $8C L b$ there are at most $n/8$ such hits. Intersecting with (6) gives
$$
                    \Pr(p_j\text{ is listed})\ge 1/2.
$$
This holds for every $j$.

### Information in the list

If the observed data are independent of $p_j$, the probability of listing it is at most $q$. More precisely, the product of the law of the data and the law $\nu$ gives this bound. Comparing the true joint law with that product, the relative entropy is at least $\frac12\log(1/q)-\log 2$ by passing to the binary event of membership in the list. This follows directly by the log-sum inequality on the event and its complement and the upper bound $\log 2$ on binary entropy.

The relative entropy here is $I(p_j; Z\mid S,p_1,\ldots,p_{j-1})$, since the prefix and $S$ are independent of $p_j$. By $q\le 60 C\tau b/d$, it is at least $\frac12(1+\log(d/b))$.

The chain rule now gives
$$
     \frac L2(1+\log(d/b)) \le I((p_1,\ldots,p_L);Z\mid S)
         \le 2k\log n .
$$
Using $L\ge\tau/(2d)$ proves (5).

## Applying the estimate to a palette

Use $H=2\,1_A-1$. For a colour $p$ with $s$ edges and incident sets $U,V$, let $e(U,V)$ count the occupied positions there. The off-diagonal pairs contributing to $b_p n^2$ have both crossed positions empty. Each off-diagonal pair with different signs has exactly one positive crossing. Including the diagonal gives
$$
                    b_p n^2=s^2-2 e(U,V)+2s .              \tag{8}
$$
Indeed the $s$ diagonal pairs contribute $2s$ to the sum of the two occupation bits, which over all ordered pairs is $2e(U,V)$. This leaves $2e(U,V)-2s$ ordered pairs with different signs.

If $m\le n/2$, put $\epsilon=1/2-|A|/n^2\ge0$. We may take the palette to consist of the used colours. Assume $\epsilon<1/10$, so $m\ge 0.4n$. Choose a colour uniformly. Then $a=1-|A|/(mn)\le 2\epsilon$ and (3) holds with $C=3$. The bound $e(U,V)\ge |A|-2 a_p n^2$ gives $b\le 2\epsilon+4a+2/n$. Applying (5) if $d\le1/2$, or just using $d>1/2$ otherwise, proves (2).

Suppose now that $|A|\ge n^2/2$. Write $m=(1/2+\eta)n$, so $\eta\ge0$. The mean missed fraction over all colours is at most $2\eta$. Choose a colour uniformly among those with $a_p\le4\eta$. There are at least $m/2$ of these, so (3) holds with $C=4$. It suffices to treat $\eta\to0$, in which case all chosen colours are nonempty. Every row and column has at most $m$ entries. Hence
$$
     e(U,V)\ge n^2/2-2 a_p n m .
$$
Substituting in (8) cancels the terms linear in $a_p$ and gives
$$
   b_p\le a_p^2+4\eta a_p+2/n\le 32\eta^2+2/n,\qquad
   d\le 4\eta+32\eta^2+2/n.                                 \tag{9}
$$
In particular $d\to0$. Assume $\eta<(\log n)^{-3/2}$ since larger values already imply (1). From (5) we have $d\ge c_4/(\log n)^2$, while (9) gives $b\le34/(\log n)^3$ for large $n$. Therefore $\log(d/b)\ge\log\log n-O(1)$. Applying (5) again and using (9) proves (1).

## Scope

The near-complete sign conclusion needs (3) and (4). It allows arbitrary joint behaviour of different marked signs within a matching. For an application to [random tournaments with common marginals](orientations.md), suppose each realisation uses distinct atoms at distinct vertices, the atoms have mass at most $C/N$ and their number is $N$. With $r$ vertices, pad the vertex side to $N$ and match each vertex to its chosen atom. Put $H(i,y)=2\,1_{i\in y}-1$ on real rows with arbitrary signs on dummy rows. At the tournament endpoint the two crossed signs are opposite, so
$$
                  1-r/N\ge c'_C/\log N .
$$
If two vertices may choose the same atom, the resulting assignment need not be a matching. When $r\le N$, selecting one representative per used atom gives the same lower bound on the **mean missed fraction**, which then includes the loss from repeated choices. This does not yield the displayed bound on $r$ alone in that case.

The proof bounds the palette near half the order in a properly coloured table. The existence question in 810 allows an arbitrary fixed positive density, and the original graph may have colour repetitions at a vertex. The proof does not give a contradiction in that regime.


## Finite checks and related work

[The check](../experiments/swap_lists.py) uses two cyclic examples on seven rows and sign matrices derived from pairs of partial swaps on 31, 37 and 43 rows. The latter are constructed by giving opposite signs at the two ends of each off-diagonal swap. The union of two matchings on the positions, with fixed points omitted, has no odd cycles. The check enumerates short words, measures their exceptional entries directly and tests the list counts after deliberately corrupting two coordinate images on the larger instances. See [the integer counts](../outputs/swap-lists.txt). These tests do not establish the asymptotic estimates.

The [article by Gyárfás, Sárközy and Wagner](https://doi.org/10.1016/j.disc.2026.115005) treats perfect colourings of regular bipartite graphs. See also [the argument of Davis and OpenAI Codex](https://github.com/1337isnot1337/solved-conjectures/blob/dc0fa55e2bf8de81dc1e1f6d6d3986c2d520f91c/research/erdos-burr-graham-sos-rainbow-four-cycle/ALIGNMENTS.md) at the design endpoint. A perfect colouring in their terminology has all matchings complete. Equation (2) also applies to that case. The asymmetric estimate (1) concerns palettes that can contain shorter matchings.
