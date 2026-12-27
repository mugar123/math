# Ordered words and a missing fourth corner

27 December 2026. Working note for 810. The three-word result below is a proposed proof. A separate four-word question is stated at the end.

Let words of length $n$ have alphabet $0,C,D$. All probabilities refer to **one** random subset $E$ of the words, allowing arbitrary dependence. Suppose that every word is in $E$ with probability at least a fixed $\delta>0$.

**Three-word claim.** For $n$ sufficiently large there are three nonempty sets $L<S<R$ of positions, ordered with every member of an earlier set below every member of a later one, such that with positive probability the three words
$$
          (L,R),\qquad (L\cup S,R),\qquad (L,S\cup R)
$$
all belong to $E$. The notation $(A,B)$ means $C$ on $A$, $D$ on $B$ and $0$ elsewhere. In particular there are no fixed $C,D$ between the variable positions. The conclusion uses only the ordered words indicated in the display.

## Reduction to a law on cuts

Suppose no such triple is possible at unbounded lengths. By using zero outside smaller index sets and taking a diagonal limit we get a random family on finite nonempty $A<B$ of positive integer positions. The marginal lower bounds and the prohibition persist. We may assume that replacing each position in a finite list by an arbitrary nonempty finite block in order preserves joint laws, taking unions to interpret words.

For clarity, use the Milliken–Taylor finite-unions theorem in its infinite form. For any finite colouring of the increasing $k$-tuples of nonempty finite subsets of the positive integers, there is an infinite block sequence for which all increasing $k$-tuples of nonempty finite unions from it have the same colour. Here increasing means strictly separated as above. Colour such tuples by the joint probabilities of all membership patterns of words on the $k$ blocks, rounded to precision $1/m$. Apply the theorem successively for $k=1,\ldots,m$ by passing to block subsequences, and use the law on the resulting sequence. Take a further diagonal limit as $m$ tends to infinity. Any fixed tuple of blocks then gives the same law as singleton blocks. Equivalently one may use the finite versions before the first compactness argument.

Make an ordered array of cuts. On a finite list with $s$ cuts take $s+1$ nonempty successive blocks, and set
$$
 X_i=1_E(\{1,\ldots,i\},\{i+1,\ldots,s+1\}),\qquad
 H_{ij}=1_E(\{1,\ldots,i\},\{j+1,\ldots,s+1\})\quad(i<j).
$$
Numbers in these sets stand for the corresponding blocks. Coalescing adjacent blocks gives consistency under passing to any ordered sublist. Thus we may index the array by any countable ordered set. We have
$$
         \mathbb E X_i\ge\delta,\qquad X_iX_j H_{ij}=0\quad(i<j).
$$
There is an extra identity. For any finite lists of cuts $L<i<j<R$, the following vectors have the same law:
$$
 \left(H_{ij},H_{i,R},H_{L,j},H_{L,R}\right),\qquad
 \left(X_i,H_{i,R},H_{L,i},H_{L,R}\right).                       \tag{1}
$$
In the first vector all words are zero in the gap between cuts $i$ and $j$. Delete the gap, merge the cuts and use block invariance. The pairs of profiles in (1) need not be independent.

## Estimating an edge from anchors

Use infinitely many left anchors before the middle cuts, and infinitely many right anchors after them. Use the first $k$ on each side in fixed enumerations. Denote their rectangular array of edges by $G_k$, and the row to the right anchors and column from the left anchors at cut $i$ by $U_i^k,V_i^k$. For distinct middle cuts $i<j$ set
$$
 W_k(i,j)=w_k(G_k,U_i^k,V_j^k)
     =\mathbb E[H_{ij}\mid G_k,U_i^k,V_j^k].
$$
Use a fixed version of $w_k$ taking values in $[0,1]$, setting it to zero on impossible inputs. Also evaluate it on a diagonal by the same formula, without the conditional expectation. Equation (1) gives
$$
                 \Pr(X_i=1,\ W_k(i,i)\le\tau)\le\tau .          \tag{2}
$$
For distinct cuts these estimates form a bounded martingale as $k$ increases, so
$$
 b_k=\sup_{\ell\ge k}\mathbb E |W_\ell(i,j)-W_k(i,j)|
       \longrightarrow0.
$$

We use standard spreadability of sequences in the following elementary way. An infinite sequence with all ordered subsequences equal in law is exchangeable (Ryll-Nardzewski). This works jointly with any fixed additional random data whose joint law with the sequence has the same invariance. Consequently the edges from a list of rows to a later list of columns are separately exchangeable on the two sides. Embed any finite such rectangle into one with infinitely many earlier rows and later columns and apply the sequence statement twice. Likewise, the sequence $(X_i,U_i^k,V_i^k)$ on middle cuts is exchangeable given the anchors. This does not assert exchangeability of all the oriented edges of the original array.

Take $N$ middle row cuts $I$ followed by $N$ middle column cuts $J$. On $I\times J$ write $Z_{ij}=H_{ij}-W_k(i,j)$. For any two different rows $i,i'$ and different columns $j,j'$ we have
$$
   \left|\mathbb E Z_{ij} Z_{ij'} Z_{i'j} Z_{i'j'}\right|\le b_k.
$$
Indeed, the extra row and column can serve as anchor number $k+1$ by separate exchangeability. All factors except $Z_{ij}$ are measurable from the enlarged data for $(i,j)$. Replace that factor by $W_{k+1}(i,j)-W_k(i,j)$ in expectation. Two applications of Cauchy–Schwarz and then Jensen give
$$
  \mathbb E\max_{S\subset I,T\subset J}
       \left|N^{-2}\sum_{i\in S,j\in T}Z_{ij}\right|
                \le (b_k+2/N)^{1/4}.                           \tag{3}
$$
The last term accounts for equal row or column samples.

## A contradiction on paired profiles

Fix $k$, and let $\ell\ge k$. For any $k$-bit words $a,b$ let $I_a=\{i\in I: U_i^k=a\}$ and $J_b=\{j\in J:V_j^k=b\}$. Define $D_{ab}$ to be the empirical mean of $|W_\ell-W_k|$ on $I_a\times J_b$, zero for an empty class. Take an extra middle cut $s$ strictly between $I$ and $J$. Then
$$
                 \mathbb E D_{U_s^k,V_s^k} \le b_k+2^{k+1}/(N+1).      \tag{4}
$$
To see this apply (1) with all $\ell$ anchors and with $I,J$ added as extra left and right anchors. This replaces the tested pair of profiles by those of two extra cuts $s_1<s_2$ between $I,J$, the first supplying a row and the second a column. All the data for $D_{ab}$ remain unchanged. On the enlarged rectangle with those extra endpoints the $U$ profiles are exchangeable across rows, and the $V$ profiles across columns, jointly with the full bipartite data. Given a cell sampled uniformly from the enlarged rectangle, the mean of a bounded quantity on its profile class with the sampled row and column left out differs from the full class mean by at most the reciprocals of the two class sizes, added together. The average of each reciprocal is at most $2^k/(N+1)$. The expected full class mean is the expected entry, at most $b_k$. This proves (4).

Take $\tau,\eta>0$. Except with probability at most $2\eta+o_{N\to\infty}(1)$, if $X_s=1$, the marked proportion in $I_{U_s^k}$ and that in $J_{V_s^k}$ are each at least $\eta$. This uses the exchangeability of the middle sequence, without conditioning on its internal edges. In detail the expected fraction of marked entries in classes whose marked proportion is below $\eta$ is at most $\eta$ in the list with the extra cut included. Leaving that cut out changes the bound by at most $2^k/(N+1)$. Also for any fixed $\beta>0$ the two class sizes are at least $\beta N$, except with probability at most $2^{k+1}(\beta+1/N)$.

On $X_s=1$ write $a=U_s^k,b=V_s^k$. Suppose both size and marked proportion tests hold and $W_k(s,s)>\tau$. All edges from the marked rows of $I_a$ to the marked columns of $J_b$ vanish. Therefore
$$
 \tau\eta^2\le D_{ab}+
   \beta^{-2}\max_{S\subset I,T\subset J}
            \left|N^{-2}\sum_{i\in S,j\in T}(H_{ij}-W_\ell(i,j))\right|.
$$
Here $W_k$ is constant on the class pair. Combining (2)–(4) and Markov's inequality, first let $N$ tend to infinity and then $\ell$ tend to infinity for fixed $k,\beta$. This gives
$$
  \delta\le\tau+2\eta+2^{k+1}\beta+\frac{b_k}{\tau\eta^2}.
$$
Send $\beta$ to zero, then $k$ to infinity, then $\tau,\eta$ to zero. This proves the three-word claim.

## The missing fourth event

In the version needed for the square, a letter records two bits. There are four letters $0=00$, $1=11$, $C=01$, $D=10$. We need the following implication, or a suitable substitute. If every word has probability at least $\delta$ of belonging to a random subset, then at large enough length some realisation contains a line obtained by varying a nonempty collection of positions inside a single interval, with all fixed letters inside the interval either $0$ or $1$. Simultaneously swapping $C,D$ and $0,1$ at any subset of variable positions is also permitted. This just reverses the order of the two bit values there. A bounded absolute number of intervals in place of one could suffice.

The argument above forces the variants $0,C,D$. It does not force the variant $1$. Replacing $H_{ij}$ by the product of the two neutral variants breaks (1). They use different bits in the gap, and the earlier deletion is no longer justified. An ordinary density Hales–Jewett line may have arbitrarily many fixed $C,D$ between its variable positions.
