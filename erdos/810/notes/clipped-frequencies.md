# Clipping row-colour frequencies in the density argument

28 December 2026. Working proof for Erdős problem 810. The argument below concerns **all** partially filled tables satisfying the rectangle condition. It builds on the [two-potential argument](color-potential.md) but uses a different rule for retaining marks during a round. This note does not change the paper.

## Statement

Let $T_0(t)=t$ and $T_{j+1}(t)=2^{T_j(t)}$. Suppose $C,K\ge1$ are integers and put
$$
 J=\left\lceil 2^{18}\log(2CK)\log_2(2K)\right\rceil,\qquad
 N(C,K)=T_J(1024 C^2 K^6).
$$
Unsubscripted logarithms are natural. Suppose $n\ge N(C,K)$ and an $n$ by $n$ table uses at most $Cn$ colours. Some cells may be empty. Every full rectangle in distinct rows and columns must have four distinct colours. We allow repeated colours within a row or column.

**Claim.** For any nonempty row set $S$ and column set $U\ne\varnothing$,
$$
 e(S,U)<\frac{|S||U|}{2}+\frac{n\sqrt{|S||U|}}{K}.                   \tag{1}
$$
In a simple graph on $n$ vertices with this palette and all four-cycles rainbow the adjacency table satisfies the hypothesis, since its diagonal is empty. Hence the number of edges is less than $(1/4+1/(2K))n^2$.

Write $L=\log^* n=\min\{j:n\le T_j(1)\}$. With a fixed linear palette, the positive part of the excess, $(|E(G)|/n^2-1/4)_+$, is $O(\exp(-c\sqrt L))$ for some absolute $c>0$ and all sufficiently large $n$ depending on the palette constant. With a fixed excess $\epsilon>0$ above $1/4$ the number of colours is at least $n\exp(c_\epsilon L)$ for all sufficiently large $n$. The question of whether any fixed positive density is attainable with $n$ colours is open.

## A test set kept for several rounds

Write $A$ for the occupancy matrix, $\mu$ for probability measure on the square, and $A_P$ for row averaging within each part of a partition $P$ of the rows, separately in each column. A union of cells of the form $I\times\{y\}$ for parts $I$ of $P$ is called measurable at $P$. Set
$$
 R(P)=\max\left(0,\ \max_{F\ne\varnothing}
 \frac{\int_F(A_P-1/2)\,d\mu}{\sqrt{\mu(F)}}\right)
$$
where $F$ ranges over sets measurable at $P$. In fact the bound
$$
              \int_F (A_P-1/2)\,d\mu\le R(P)\sqrt{\mu(F)}            \tag{2}
$$
holds for **arbitrary** subsets. One can choose each cell $I\times\{y\}$ independently with probability its proportion in $F$. Apply the definition on this random union, then Jensen's inequality for the square root. Also $R(P)\le1/2$, and $R$ cannot decrease on refinement.

Suppose $R(P_0)=r\ge1/K$. Choose a maximizing set $E$ at $P_0$, and put
$$
              a=\mu(E),\qquad u=r\sqrt a,\qquad t=u/a.
$$
Since $u\le a/2$, we have $a\ge4r^2$, $u\ge 2r^2\ge 2/K^2$ and $t\ge1/K$. Keep this $E$ until $R$ reaches $2r$. For each refinement $P$ of $P_0$ with $R(P)<2r$, write $s_P=A_P-1/2$. We have
$$
       \int_E s_P\,d\mu=u,\qquad
       \int_E |s_P|\,d\mu\le 4u,\qquad
       \int_E A s_P\,d\mu =u/2+\int_E s_P^2\,d\mu.                  \tag{3}
$$
The second bound follows by applying (2) to the positive portion and using the first identity. The last identity follows by replacing $A$ by $A_P$ inside the integral.

To define the marks for this stage, **erase the cells outside $E$** before testing any multiplicities. Only this selection uses the restricted table. Throughout the argument, including at the start of each new stage, $A$ is the original table of indicators and $R$ is evaluated on that same table. This is possible because $E$ is measurable at every partition used during the stage. Its indicators commute with all the row averages in (3). Retain as marks those occupied cells in the restricted table whose colour occurs once in their row and at most $D=8K^2$ times in their column. Write $B(x,z)$ for the indicator that row $x$ has a mark of colour $z$. This matrix is fixed for the stage.

## One round

Let $P$ now be the starting partition of a round, with $k$ parts and $R(P)<2r$. Assume
$$
                      n\ge 256 C k K^4 .                            \tag{4}
$$
We will find a refinement $Q$ with at most $k\,2^{256C^2 k K^6}$ parts for which at least one of the following holds:
$$
 \int_E|A_Q-A_P|\,d\mu\ge u/32,\qquad
 \beta=\frac1{n^2}\sum_{x,z:\,B_Q(x,z)>2B_P(x,z)} B(x,z)\ge a/2048. \tag{5}
$$
Here $B_Q,B_P$ are row averages of $B$. The same two partitions enter both tests.

Begin with $Q=P$. Suppose both tests fail. Discard marks in the sum defining $\beta$. Within a block consisting of one part $I$ of $P$ and one colour $z$, discard the entire block if more than half of its marks were discarded. Altogether at most $2\beta n^2$ marks have been discarded. This decision is made afresh using the current $Q$ at each test. Write $B^g$ for row-colour incidence of the remaining marks. In any nonempty remaining block,
$$
       (B^g)_P\ge B_P/2,\qquad (B^g)_Q\le 2 B_P.                    \tag{6}
$$
For the second inequality a cell of $Q$ either lost all its marks of colour $z$ or already satisfied the bound before discarding them.

Construct a matrix $W_z$ as follows. In part $I$ let $m$ be the number of remaining marks of colour $z$ and $b_z(y)$ their number in column $y$. On $I\times[n]$ put
$$
             W_z(x,y)=B^g(x,z)b_z(y)/m,\qquad W=\sum_z W_z,
$$
using zero when $m=0$. All these matrices vanish outside $E$. Use unnormalised Frobenius inner products and norms. We claim
$$
  \langle A_P-A,W\rangle\ge un^2/4,\qquad
  \|W_z\|_F^2\le D k,\qquad 0\le W_Q\le4.                           \tag{7}
$$

By $W_Q$ we mean the row average of the **sum** $W$ at $Q$. For the last inequality (6) bounds each nonzero summand in this average by $4b_z(y)/|I|$ and $\sum_z b_z(y)\le |I|$. Each nonempty block contributes $\sum_y b_z(y)^2/m\le D$ to the squared norm, giving the second inequality.

To check the first inequality start with the excess from (3).

* A group of $h\ge2$ equal colours in one row of $I$ contributes at most $h/|I|$ to the unnormalised excess. Every other row of $I$ can meet at most one of the group's columns in the restricted table. The sum of the $A_P$ values there is at most $(h+|I|-1)/|I|\le h/2+h/|I|$. The total loss from these groups is at most $kn$.
* Two rows can have equal colours in the same column at most once, even allowing the colour to vary from column to column. The sum of squares of all column-colour multiplicities is at most $2n^2$. The loss from the high column multiplicities among cells that survived the first test is at most $n^2/D$.
* By (2) and $R(P)<2r$, the loss when discarding marks based on $Q$ is at most $2r\sqrt{2\beta}\,n^2\le u n^2/16$. This uses (2) for the actual set of discarded cells, regardless of measurability at $P$.

On each nonempty block, pairing $W_z$ with $A_P$ gives the sum of $A_P$ over the remaining marks. Its pairing with $A$ is at most $m/2+D/2$. Indeed these marks have distinct rows. For two marks in different columns at most one of their two crosses can be occupied. Pairs in the same column contribute the additional term $\sum_y b_z(y)^2/(2m)\le D/2$. Consequently
$$
 \frac{\langle A_P-A,W\rangle}{n^2}
 \ge \frac u2-\frac{k}{n}-\frac1D-\frac u{16}-\frac{D C k}{2n}
 \ge\frac u4,
$$
where the last step uses (4) and $u\ge 2/K^2$.

Since $A_Q-A_P$ is measurable at $Q$, its pairing with $W$ equals its pairing with $W_Q$. By (5) failing and (7), the modulus of this pairing is at most $un^2/8$. Thus some colour $z$ satisfies
$$
                   \langle A_Q-A,W_z\rangle\ge un/(8C).
$$
Refine $Q$ by the single bit $B^g(x,z)$ to get $Q'$. The rows of $W_z$ agree within parts of $Q'$, so in this pairing $A$ can be replaced by $A_{Q'}$. Cauchy–Schwarz and orthogonality give
$$
 \int (A_{Q'}^2-A_Q^2)\,d\mu=\int(A_{Q'}-A_Q)^2\,d\mu
        \ge \frac{u^2}{64C^2 D k}\ge\frac{1}{128C^2 k K^6}.
$$
The mean square never exceeds one. Thus $256 C^2 k K^6$ binary splits more than suffice for (5). The $k$ used throughout is the starting number of parts of $P$. It does not change until the round ends.

## Cost within a stage

Consider only rounds for which both $P,Q$ have $R<2r$. If the second test in (5) succeeds, charge the round to a drop in
$$
 H(P)=-\frac1{n^2}\sum_{x,z} B_P(x,z)\log B_P(x,z),
$$
with $0\log 0=0$. Padding to $Cn$ colours, Jensen's inequality gives $0\le H(P)\le a\log(eC/a)$. Indeed the normalised mass $w$ of the marks is at most $a$, and $w\log(C/w)\le a\log(eC/a)$. For $p=B_P(x,z)$ and $q=B_Q(x,z)$,
$$
 H(P)-H(Q)=\frac1{n^2}\sum_{x,z}\big(q\log(q/p)-q+p\big).
$$
The equality holds because $p$ is the old conditional mean of $q$. Terms with $p=0$ are zero. Every term is nonnegative, and if $q>2p$ it is at least $(\log2-1/2)q\ge q/8$. On this event the sum of $q$ is the sum of $B$, as the event is measurable at $Q$ for each colour. Thus these rounds cost at least $a/16384$ each. There are at most $16384\log(eC/a)$ of them.

For the other rounds use
$$
 \phi_t(s)=(t+|s|)\log(1+|s|/t)-|s|,\qquad
 F(P)=\int_E \phi_t(s_P)\,d\mu .
$$
Here $0\le F(P)\le 4u\log(1+K)$ by (3), $t\ge1/K$ and $|s_P|\le1/2$. The second derivative of $\phi_t$ is $1/(t+|s|)$, including at the origin. Taylor's inequality on the segment from $s_P$ to $s_Q$ and cancellation of the linear term on each old cell give
$$
 F(Q)-F(P)\ge \frac12\int_E
              \frac{(s_Q-s_P)^2}{t+|s_P|+|s_Q|}\,d\mu
 \ge \frac{\big(\int_E |A_Q-A_P|\,d\mu\big)^2}{18u}.
$$
The last step uses Cauchy–Schwarz, (3) and $ta=u$. The first test of (5) therefore charges at least $u/18432$ in each remaining round. There are at most $73728\log(1+K)$ such rounds. Both potentials change in the required direction even on rounds charged to the other potential.

## Iteration

Start a new stage when $R$ reaches twice its value at the start of the current stage. Allow one further round in each stage for that crossing. As $R\le1/2$ and $r\ge1/K$, at most $\log_2(2K)$ stages can start. Since $a\ge4/K^2$, every stage contains at most
$$
     1+16384\log(eC/a)+73728\log(1+K)<2^{18}\log(2CK)
$$
rounds, including its possible final crossing. This counts also any unfinished stage.

If the initial partition had at most two parts, the assumed size of $n$ permits $J$ rounds. Indeed take $v=512 C^2 k K^6$ at the start of a round. Then $v'\le v\,2^{v/2}\le 2^v$ since $v$ is even and at least $4$. Initially $v\le1024 C^2K^6$ and at every start $256 CkK^4\le v\le n$, proving (4). The stage count prohibits $J$ rounds. It follows that $R<1/K$ at every initial partition into at most two parts. Take the partition by membership in $S$, omitting empty parts, and test $S\times U$ to obtain (1).

For fixed $C$, take $K=\lceil \exp(c\sqrt L)\rceil$ with $c>0$ sufficiently small. Then $J\le L/2$ for all large $L$, and $\log^*(1024 C^2 K^6)=o(L)$. Thus $\log^* N(C,K)<L$ and the threshold holds. For fixed $\epsilon>0$ choose $K>1/(2\epsilon)$ fixed, then $C=\lceil\exp(c_\epsilon L)\rceil$ with $c_\epsilon$ sufficiently small. The same strict comparison gives the palette assertion.

## Limit of the argument

Neither potential forces a positive initial excess on a table of density below one half. Also the last binary split estimate uses that the number of columns is comparable to the number of rows. With $s$ rows and $M$ columns and $CM$ colours it loses a factor $s/M$ in normalised increment. Controlling this loss is essential for the [amplification by columns](../review/columns.md).

## Small checks

Run `python3 -B experiments/clipped_frequencies.py` in the project directory. The [experiment](../experiments/clipped_frequencies.py) tests the projection cap, the correlation before discarding the explicit costs, two scalar entropy inequalities and both multiplicity filters on random legal tables and targeted boundary cases. It includes a row whose equal colours outside the test set would incorrectly eliminate the sole mark inside the test set if the order of the operations were changed. The [output](../outputs/clipped-frequencies.txt) is a finite check of intermediate estimates.
