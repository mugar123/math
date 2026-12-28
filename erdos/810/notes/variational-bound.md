# A variational bound for the excess in rainbow tables

28 December 2026. Working note on Erdős problem 810.

The [clipping argument](clipped-frequencies.md) spends one factor of $\log K$ on choosing the scale of the excess and another on progress at that scale. Here a single maximization pays for both. The resulting tower height is logarithmic in the palette factor and the reciprocal excess taken together.

## Result

Write $T_0(v)=v$, $T_{j+1}(v)=2^{T_j(v)}$ and $L=\log^* n=\min\{j:T_j(1)\ge n\}$. In an $n$ by $n$ table some positions are occupied and have colours. Whenever the four cells on two distinct rows and two distinct columns are all occupied, they have four distinct colours. Let $e(S,U)$ be the number of occupied cells in the indicated subrectangle.

**Proposition.** There are absolute constants $c>0$ and $n_0$ such that if $n\ge n_0$ and the table uses at most $n\exp(cL)$ colours, then for any row set $S$ and column set $U$,
$$
 e(S,U)\le |S||U|/2 + \exp(-c L)n\sqrt{|S||U|}.                \tag{1}
$$
This includes tables with repetitions within rows or columns. Applying the estimate to a simple graph's adjacency table gives at most $(1/4+\exp(-cL)/2)n^2$ unordered edges. A full nondegenerate rectangle in that table uses four distinct vertices since the diagonal is empty. The estimate leaves the existence question at positive density at most $1/4$ open.

We first work with proper tables, where a colour never occurs twice in the same row or twice in the same column. Let $C,K\ge 1$ be integers and let the number of colours be at most $Cn$. Use natural logarithms and set
$$
 b=\frac1{32 C K^5}, \qquad \eta=\frac b{64C},\qquad
 H=2^{17} C^2 b^{-2}\eta^{-4},\qquad
 J=\left\lceil 2^{43}\log(2/b)\right\rceil.                     \tag{2}
$$
We will prove that for $n\ge T_J(4H)$ one has
$$
                       e(S,U)< |S||U|/2+n^2/K.                 \tag{3}
$$

## Optimizing the column weights

Write $A$ for the occupancy matrix, with values zero and one. For a partition $P$ of the rows take a part $I$, and write $\mathbb E_I$ for uniform averaging over its rows. Let
$$
 X_{zy}=\mathbb E_{x\in I}1_{\{T(x,y)=z\}},\qquad
 p_y=\sum_z X_{zy},\qquad s_y=p_y-1/2.
$$
Here $T$ without a subscript is the table, and the indicator is zero on an empty cell. Thus $p_y$ is the value of the row average $A_P$ throughout $I\times\{y\}$. For a scale $a>0$, set $t_y=(s_y-a)_+$. For a vector $q_y\ge0$ define
$$
 B_z=\sum_y X_{zy}q_y^4,\qquad
 F_a(I)=\max_{q\ge0}\left(2\sum_y q_y t_y^2-\sum_z \sqrt{B_z}\right).
                                                                    \tag{4}
$$
The maximum permits every nonnegative trial vector. We may choose a maximizer with $q_y=0$ when $t_y=0$, since setting such a coordinate to zero leaves the reward unchanged and can only reduce the cost. On the remaining coordinates the maximum exists since the cost grows quadratically with the largest coordinate. In fact $\sum_z\sqrt{B_z}\ge q_y^2\sqrt{p_y}$ for every $y$. At a maximum each coordinate with $t_y>0$ is positive, as increasing it from zero by $h$ raises the cost by only $O(h^2)$ at fixed table size. Differentiating gives
$$
          m_y:=q_y t_y^2=q_y^4\sum_{z:B_z>0}\frac{X_{zy}}{\sqrt{B_z}}.
                                                                    \tag{5}
$$
This holds also when $q_y=0$. Summing shows that $F_a(I)=\sum_y m_y=\sum_z\sqrt{B_z}$. For $q_y$ maximal and positive we have $B_z\le q_y^4$ because $\sum_{y'}X_{zy'}\le1$ by properness. Thus $q_y t_y^2\ge q_y^2 p_y$, and all the $q_y$ are bounded by one.

For a quantity given as a sum over a part, use the following normalization:
$$
 [G]=\frac1{n^2}\sum_{I\in P}|I|G(I).
$$
Set $F_a(P)=[F_a(I)]$ and
$$
       \Phi(P)=\max_{a\in\mathcal A} aF_a(P),\qquad
       \mathcal A=\{2^j/(2K): j\ge0,\ 2^j\le K\}.
$$
By (5), $\Phi(P)\le1$. For fixed $q$ the objective in (4) is convex in $X$, so refinement never decreases $F_a$ or $\Phi$.

Suppose (3) fails. Partition the rows by membership in $S$, ignoring empty parts, to obtain $P_0$. With $a=1/(2K)$ we have $[\sum_y t_y]\ge1/(2K)$ by testing $S\times U$. Thus $[\sum_y t_y^2]\ge1/(4K^2)$. At the trial vector with every coordinate equal to $v$ the normalized cost is at most $v^2\sqrt C$, by Cauchy and $[\sum_y p_y]\le1$. Taking $v=1/(4K^2\sqrt C)$ gives $F_a(P_0)\ge1/(16K^4\sqrt C)$ and $\Phi(P_0)\ge b$.

## Choosing the scale

At a partition $P$ refining $P_0$ choose a maximizing $a$, and in each part choose maximizing weights in (4). Put $F=F_a(P)$. Thus $aF\ge b$. Call a column of $I$ eligible if
$$
                           a<s_y<16a.
$$
The eligible mass $[\sum_{y\ {\rm eligible}}m_y]$ is at least $F/8$. Indeed at scale $2a$ the same trial weights incur the same cost $F$. When $s_y\ge16a$, $(s_y-2a)/(s_y-a)\ge14/15$. Consequently
$$
 2(14/15)^2\left[\sum_{s_y\ge16a}m_y\right]-F\le F_{2a}(P)\le F/2.
$$
The last inequality follows by maximality or, if $2a>1/2$, by vanishing. Since $(3/4)(15/14)^2<7/8$, the claim follows.

## What a small increase controls

Let $Q$ be any refinement of $P$. On a child part of $I$ put primes on $X,p,B$, computing $B'_z$ with the **old** weights. Inside $I$ let $\mathbb E'$ mean averaging child values with the relative sizes of the children. In particular $\mathbb E' B'_z=B_z$ and $\mathbb E' p'_y=p_y$. Set $\Delta=F_a(Q)-F$. Evaluating (4) with the old weights on every child gives
$$
 \Delta\ge \left[\mathbb E'\left\{2\sum_y q_y D_y+
     \sum_{z:B_z>0}\frac{(\sqrt{B'_z}-\sqrt{B_z})^2}{2\sqrt{B_z}}
                                  \right\}\right],                \tag{6}
$$
where
$$
 D_y=(s_y+p'_y-p_y-a)_+^2-t_y^2-2t_y(p'_y-p_y).
$$
Both terms are nonnegative by convexity. For $t_y>0$, putting $d=|p'_y-p_y|$, we have $D_y=d^2$ for $d\le t_y$, and $D_y\ge t_y d$ otherwise.

On eligible columns $t_y<16a$. By Cauchy on the terms with $d\le t_y$, and the linear lower bound on $D_y$ for the other terms,
$$
 \left[\mathbb E'\sum_{y\ {\rm eligible}}m_y |p'_y-p_y|\right]
       \le 16a\left(\sqrt{F\Delta/2}+\Delta/2\right).             \tag{7}
$$
Indeed $m_y d\le16a\sqrt{m_y q_y D_y}$ in the first case and $m_y d\le16a q_yD_y$ in the second.

We call a refinement small if $\Delta<2^{-42}F$. We next show that such a refinement can still be improved by a single split.


## Retaining marks for this refinement

Fix a small $Q$. For each occupied cell $(x,y)$ of colour $z$, with $x\in I$, initially give it the weight
$$
                  w(x,y)=q_y^4/\sqrt{B_z},
$$
using zero if $B_z=0$. By (5), the mean initial weight in a column of $I$ is $m_y$. The mean over rows of the total weight of colour $z$ in $I$ is $\sqrt{B_z}$. The normalized total weight is $F$.

Discard marks in ineligible columns. Also discard the following.

1. Discard colours within $I$ for which $\sqrt{B_z}<\eta$. The cost in normalized weight is at most $C\eta\le F/64$.
2. On each child part discard colour $z$ if $B'_z>4B_z$. The total cost is at most $8\Delta<F/64$. Indeed the initial weight per child row of this colour is $B'_z/\sqrt{B_z}$, bounded on this event by eight times the corresponding term in (6).
3. Within $I$ discard all remaining marks of each colour whose remaining mean weight per row is less than $\sqrt{B_z}/64$. The cost is at most $F/64$.

There remains normalized mass at least $F/8-3F/64\ge F/16$, and each weight is at most $1/\eta$. Use $w$ henceforth for the remaining weights, setting discarded weights to zero. This selection uses $Q$ and is made afresh whenever $Q$ changes.

## The weighted rectangles

Within $I$ and colour $z$, let $r_z(x)$ be the sum of remaining weights in row $x$, $c_z(y)$ the sum in column $y$, and $M_z$ the total weight. These definitions are local to $I$. If $M_z>0$, then
$$
 M_z/|I|\ge \sqrt{B_z}/64\ge\eta/64,\qquad
 \mathbb E_{x\ {\rm in\ any\ child}} r_z(x)\le 4\sqrt{B_z}.         \tag{8}
$$
Define on $I$ the matrix $W_z(x,y)=r_z(x)c_z(y)/M_z$, interpreted as zero for an empty block. Put $W=\sum_z W_z$. Each row and column has at most one mark of each colour. The row average $W_Q$ on each child therefore satisfies
$$
         0\le W_Q(x,y)\le 256\sum_z c_z(y)/|I|\le256m_y,           \tag{9}
$$
and vanishes outside the eligible columns. This is the point at which the derivative in (5) determines the choice of cell weights.

Use the unnormalized inner product on matrices. On each nonempty block of one colour the contribution to $\langle A_P,W\rangle$ is $\sum_{x,y}p_y w(x,y)$ over the marks in that block. The contribution to $\langle A,W\rangle$ is at most
$$
 \frac{M_z^2+\sum_{x,y}w(x,y)^2}{2 M_z}\le M_z/2+1/(2\eta).
$$
Two distinct marks of this colour have at most one occupied cross, and the sum of squares allows the diagonal terms. If $P$ has $k$ parts and
$$
                         n\ge 32 C k/(\eta b),                      \tag{10}
$$
then the total extra cost, divided by $n^2$, is at most $Ck/(2\eta n)\le aF/64$. Since every retained mark has $p_y>1/2+a$, we have
$$
                \langle A_P-A,W\rangle/n^2\ge aF/16-aF/64.
$$
The cost of replacing $A_P$ by $A_Q$ in this bound is at most $aF/64$. Indeed $A_Q-A_P$ is constant on each child in every column, so we can use $W_Q$ in this difference. Equations (7) and (9) bound the cost by $4096a(\sqrt{F\Delta/2}+\Delta/2)$, which is smaller than $aF/64$ under the smallness assumption. Hence
$$
                  \langle A_Q-A,W\rangle\ge b n^2/32.            \tag{11}
$$

## A binary split and the number of rounds

By (11) some $z$ gives $\langle A_Q-A,W_z\rangle\ge bn/(32C)$. For $h\in[0,1]$ put
$$
      V_h(x,y)=1_{\{h<\eta r_z(x)\}}\frac{c_z(y)}{\eta M_z}
$$
in each nonempty block of this colour, using zero elsewhere. Its mean over $h$ is $W_z$, so the same lower bound holds with $V_h$ at some $h$. Each block contributes at most
$$
   \frac{|I|}{\eta^2}\sum_y\left(\frac{c_z(y)}{M_z}\right)^2
            \le\frac{|I|}{\eta^3 M_z}\le 64/\eta^4
$$
to the squared Frobenius norm. Splitting $Q$ by that one indicator gives $Q'$ at which $V_h$ is constant in each column on each part. In this pairing we can replace $A$ by $A_{Q'}$. Cauchy and orthogonality give
$$
 \frac{\|A_{Q'}\|_F^2-\|A_Q\|_F^2}{n^2}
       =\frac{\|A_{Q'}-A_Q\|_F^2}{n^2}
       \ge\frac{b^2\eta^4}{2^{16}C^2 k}=\frac2{Hk}.             \tag{12}
$$

Begin a round with $Q=P$ and keep the original $P$, scale and optimizer until $Q$ ceases to be small. By (12) we need at most $Hk$ binary splits since the normalized energy is at most one. At the end,
$$
        |Q|\le k2^{Hk},\qquad \Phi(Q)\ge (1+2^{-42})\Phi(P).
$$
Iterate from $P_0$. With $v=2Hk$ at the start of a round, the next value is at most $v2^{v/2}\le2^v$. Initially $v\le4H$ and $v\ge32C k/(\eta b)$ at every start. Thus $n\ge T_J(4H)$ permits $J$ rounds satisfying (10). But
$$
          \Phi(P_J)\ge b(1+2^{-42})^J>1
$$
by $\log(1+2^{-42})>2^{-43}$. This proves (3).

## Removing the properness assumption

Now take an arbitrary table with at most $Cn$ colours. For a fixed pair of distinct rows, there is at most one column where the two entries have equal colours, even allowing that colour to depend on the column. Hence the sum of squares of all column-colour multiplicities is at most $2n^2$, and the same holds for row-colour multiplicities. Delete all cells whose original row or column multiplicity exceeds $D=4K^2$. The loss is at most $4n^2/D=n^2/K^2$. To make the table proper, append to each remaining colour its two occurrence indices among marks of that colour in the row and in the column, using any fixed ordering. This uses at most $C D^2n$ colours. No new full rectangle with a repetition is created.

If $e(S,U)\ge |S||U|/2+n\sqrt{|S||U|}/K$ with both sets nonempty, then $|S||U|\ge4n^2/K^2$. The excess after deletion is at least $n^2/K^2$. This contradicts (3) with parameters $16CK^4,K^2$ once the corresponding threshold is reached.

Finally take $C=K=\lceil \exp(cL)\rceil$ before this substitution, for instance $c=2^{-52}$. After the substitution $1/b=512 C K^{14}$. Thus $J/L\to 15\cdot 2^{43}c<1/2$, and $\log^*(4H)=o(L)$ because $H$ is a fixed polynomial in the substituted parameters. In particular $\log^*T_J(4H)<L$ for large $L$, so $T_J(4H)<n$. This proves (1).

## Scope

All weights optimize quantities on a partition of one side of the table. The other side and the colour set each enter the proof as a list of size $O_C(n)$. In a table with far more columns than rows, the binary split in (12) still loses the ratio of the two dimensions. The gain also depends on averaging at most **one** occupied cross between two distinct marks. A positive fixed density below one half in a table need not supply any initial positive value of this potential.


## Small checks

Run `python3 -B experiments/variational_bound.py` at the project root. The [script](../experiments/variational_bound.py) checks (5)–(9), the weighted count, the retained mass and the decomposition into binary splits on small proper tables. The calculation of $q$ by (5) is numerical. On the active coordinates the update in $\log q$ has Lipschitz constant $2/3$ in the maximum norm, since a change bounded by $h$ changes $\log B_z$ by at most $4h$ and the reciprocal square root enters the cube root in (5). The [output](../outputs/variational-bound.txt) distinguishes these floating-point tests from the rational checks on constants. No computation of an optimizer is needed for the existence proof.

