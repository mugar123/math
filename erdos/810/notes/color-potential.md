# A second potential for the general density bound

28 December 2026. A quantitative improvement for arbitrary tables and graphs in Erdős problem 810. The argument uses the [row averages proof](../paper/rainbow.tex) up to the construction of the weights. Here $n$ denotes the side length of the table or the number of vertices of a simple graph. All logarithms are natural except those defining $\log^* n$, which uses base two.

## Statement

Let $C,K\ge1$ and $J\ge1$ be integers and put $T_0(t)=t$, $T_{i+1}(t)=2^{T_i(t)}$. Suppose
$$
          J^2>2048 CK(2+\log(1+8K)),\qquad n\ge T_J(512C^2K^3).       \tag{1}
$$
In a partially filled $n$ by $n$ table with at most $Cn$ colours suppose that every full rectangle with distinct rows and distinct columns has all four colours different. No properness is required. Then for all sets $S,U$ of rows and columns the number of filled cells in $S\times U$ satisfies
$$
                 e(S,U)< |S||U|/2+2n^2/K.                          \tag{2}
$$
In particular every simple graph on $n$ vertices with at most $Cn$ colours and all four-cycles rainbow has fewer than $(1/4+1/K)n^2$ edges. In the previous bound the required tower height was $17CK$. The improvement in the required height is asymptotic as $CK\to\infty$. For small parameters the previous threshold can be smaller.

Write $L=\log^* n$ for $n\ge2$. Upon choosing $K$ as a function of $C,n$, the error in (2) is
$$
                     O\left(\frac{C\log(2L)}{L^2} n^2\right).      \tag{3}
$$
At any fixed edge density above $1/4$ this gives a lower bound $\Omega_\epsilon(nL^2)$ for the number of colours. The result leaves the existence question at densities up to $1/4$ open.

## Notation and the old estimates

Let $A$ be the indicator of the filled cells and $d$ its mean. Write $A_P$ for the matrix of means in a partition $P$ of the rows, separately in each column. Write $k$ for the number of parts of $P$. Use counting inner products and squared Frobenius norms, and put
$$
                       h_P=\|A_P\|^2/n^2-d/2 .
$$
For a refinement $Q$ of $P$ we have $\Delta h=h_Q-h_P=\|A_Q-A_P\|^2/n^2$.

Keep those cells whose colour occurs once in their row and at most $4K$ times in their column, using the original table throughout. With $K$ fixed, this choice is independent of every partition. Let $B(x,z)$ be the indicator that row $x$ has a kept cell of colour $z$. For a part $I$ and a colour $z$, let $m=\sum_{x\in I} B(x,z)$ and let $b(y)$ count the kept cells of this colour in $I$ and column $y$. Set
$$
                W_z(x,y)=B(x,z)b(y)/m\quad(x\in I),\qquad
                W=\sum_z W_z,
$$
using zero at $m=0$. The weights are fixed throughout a round starting at $P$.

We recall the estimates of the first proof. If $16CkK^2\le n$ and $h=h_P\ge1/K$, then
$$
     \langle A_P-A,W\rangle\ge h n^2/2,\qquad
                       \|W_z\|^2\le4kK .                          \tag{4}
$$
In fact, $\sum_{A(x,y)=1}(A_P(x,y)-1/2)=h n^2$. Groups of $a\ge2$ equal colours in one row contribute at most $a/|I|$ per group because every other row can meet at most one of their columns. Their total contribution is at most $kn$. The sum of squares of all column-colour multiplicities is at most $2n^2$ since two rows agree in colour in at most one column. The discarded cells of column multiplicity above $4K$, apart from the first groups, cost at most $n^2/(4K)$ in the excess. Within a kept block the weighted count of occupied crosses is at most $m/2+\sum_y b(y)^2/(2m)\le m/2+2K$, since the two opposite cells cannot both be occupied for a pair of kept cells in different columns. The norm squared on this block is $\sum b(y)^2/m\le4K$. The total error in the first estimate is at most $kn+n^2/(4K)+2KCnk\le h n^2/2$. This proves (4).

## Paying for the change in colour frequencies

Write $B_P$ for the row averages of $B$, and take
$$
             \tau=(8CK)^{-1},\qquad
             \Psi_P=\frac1{n^2}\sum_{x,z}\log(1+B_P(x,z)/\tau).
$$
This potential is nonnegative, nonincreasing under refinement and at most $C(1+\log(1+8K))$. For the upper bound use $1+b/\tau\le(1+8K)(1+Cb)$, $\log(1+Cb)\le Cb$ and $\sum B_P\le n^2$.

For a refinement $Q$ put $\Delta\Psi=\Psi_P-\Psi_Q$. At each $(x,z)$ write $p=B_P(x,z)$ and $q=B_Q(x,z)$. Then
$$
                  \sum_{x,z}\frac{(q-p)^2}{p+\tau}
                                \le8n^2\Delta\Psi .                \tag{5}
$$
Indeed, for $t=(q+\tau)/(p+\tau)$ the inequality $\log\sqrt t\le\sqrt t-1$ gives
$$
 t-1-\log t\ge(\sqrt t-1)^2
    =\frac{(q-p)^2}{(p+\tau)(\sqrt{q+\tau}+\sqrt{p+\tau})^2}
    \ge\frac{(q-p)^2}{8(p+\tau)}.
$$
Summing cancels $t-1$ because $p$ is constant on each old part and the mean of $q$ there is $p$.

The crucial estimate is
$$
      \frac{|\langle A_Q-A_P,W\rangle|}{n^2}
           \le C\tau+4\sqrt{\Delta h\,\Delta\Psi}.                 \tag{6}
$$
Discard from $W$ the blocks with $p=m/|I|<\tau$. The sum of their entries is at most $\sum_{I,z}\tau |I|\le C\tau n^2$, which bounds their contribution in modulus. Call the remaining matrix $W^+$. In the pairing on the left we can replace it by the difference of its two row averages $W^+_Q-W^+_P$. On an old part this is
$$
              \sum_{z:p\ge\tau} b(y)(q-p)/m .
$$
Here $b,m,p,q$ depend on $z$, the old part and in the case of $q$ also on the row. For fixed $x$ the sum over $y$ of its square is bounded by
$$
     |I|\sum_{z:p\ge\tau}\sum_y b(y)(q-p)^2/m^2
       =\sum_{z:p\ge\tau}\frac{(q-p)^2}{p}
       \le 2\sum_z\frac{(q-p)^2}{p+\tau}.
$$
We used Cauchy–Schwarz with $\sum_z b(y)\le |I|$, then $\sum_y b(y)=m$. Summing over $x$ and applying (5) gives $\|W^+_Q-W^+_P\|^2\le16 n^2\Delta\Psi$. A final Cauchy–Schwarz proves (6).


## Cost of a round

Under the hypotheses of (4), namely $16CkK^2\le n$ and $h=h_P\ge1/K$, there is a refinement $Q$ into at most $k\,2^{128C^2 k K^3}$ parts with
$$
                      \Delta h\,\Delta\Psi\ge h^2/1024 .           \tag{7}
$$
Start with $Q=P$. Until (7) holds, (6) is at most $h/4$ since $C\tau=1/(8K)$. By (4) some $z$ has $\langle A_Q-A,W_z\rangle\ge hn/(4C)$. Split each part of $Q$ by the bit $B(x,z)$ to get $Q'$. The rows of $W_z$ are now constant within each part, so the pairing is unchanged if $A$ is replaced by $A_{Q'}$. By Cauchy–Schwarz and (4),
$$
               h_{Q'}-h_Q\ge h^2/(64C^2 k K)\ge 1/(64C^2 k K^3).
$$
Thus the indicated number of splits more than suffices, since $h_Q\le1$. This argument allows more splits per round than the first proof. It does not impose a new lower bound on $n$ at each individual split.

For a completed round write $h'=h+\Delta h$. Then
$$
                  (1/h-1/h')(\Delta h+\Delta\Psi)\ge 1/2048.       \tag{8}
$$
When $\Delta h\le h$, use $h'\le2h$ and (7). Otherwise use $(\Delta h)^2/(hh')\ge1/2$. For any sequence of $J$ completed rounds starting with $h\ge1/K$, Cauchy–Schwarz and telescoping give
$$
 J^2/2048\le
 \left(\sum(1/h-1/h')\right)\left(\sum(\Delta h+\Delta\Psi)\right)
 \le K(1+C(1+\log(1+8K))),
$$
contradicting (1).

If the initial partition has at most two parts then (1) gives enough room for all $J$ rounds. Indeed put $v=256 C^2 k K^3$. After a round $v'\le v\,2^{v/2}\le 2^v$ since $v\ge256$ is even. At every start $16CkK^2\le v\le n$, proving the assertion. Consequently every partition into at most two parts has $h_P<1/K$.

To obtain (2) erase cells outside $S\times U$ before applying this conclusion, and split the rows by membership in $S$. With $\alpha=|S||U|/n^2>0$ the energy is at least $d^2/\alpha$, so $d\ge\alpha/2+2/K$ would give $h_P\ge1/K$. The assertion is immediate for $\alpha=0$. In the adjacency table of a simple graph all four vertex labels of any full rectangle are distinct because the diagonal is empty. Applying (2) to all ordered pairs proves the graph assertion.

## Consequences

For $L$ large, use $J=\lfloor L/2\rfloor$ and $K=\lfloor c L^2/(C\log(2L))\rfloor$ with $c>0$ sufficiently small, rounding $C$ up if necessary. If $K<1$ the desired bound is trivial. Otherwise $C,K\le L^2$, hence $\log^*(512C^2K^3)=o(L)$ uniformly. The two conditions of (1) follow, proving (3). For a fixed edge excess $\epsilon>0$ relative to $n^2$, instead fix an integer $K>1/\epsilon$. The same $J$ allows $C=\lfloor c_\epsilon L^2\rfloor$ for sufficiently small $c_\epsilon>0$. Thus at least a constant times $nL^2$ colours are necessary. Both arguments use strict comparison of the iterated logarithms to ensure the tower threshold is reached.

