# How many permutations are needed for all the marks?

28 December 2026. Working note on a restricted form of Erdős 810.

On a set $X$ of $q$ letters take $r$ permutations $P_i$ with sets of marks $D_i\subseteq X$. Require
$$
                 P_iD_j\cap P_jD_i=\varnothing\qquad (i\ne j).
                 \tag{1}
$$
Write $d_i=|D_i|$, $A=\sum_i d_i$ and $L=q^2-A$. Each pair $(x,z)$ occurs at most once as $(x,P_i x)$ for $x\in D_i$, so $L\ge0$. This is the [marked permutation graph](marked-theta.md). Equal permutations can be merged by taking the union of their domains, which were disjoint by (1). We call the family saturated if $L=0$ and denote the minimum number of permutations in such a family by $R(q)$. The [tree construction](../team/810/obstruccion/marcadas.md) gives $R(q)\le q^2$ for $q\ge4$.

**Bounds.** As $q$ tends to infinity,
$$
 \left(\frac{191+\sqrt{118401}}{256}-o(1)\right)q
              \le R(q)\le q\exp\big(O(\sqrt{\log q})\big).       \tag{2}
$$
The lower coefficient exceeds $2.09$. In addition, any family with $r\le2q$ has
$$
                       A\le \frac{203}{208}q^2+O(q).            \tag{3}
$$
For comparison, summing $d_i+d_j\le q$ over pairs gives $A\le rq/2$ for $r\ge2$. The proofs of the lower bound in (2) and of (3) work for arbitrary permutations. This includes coordinatewise actions on a set of $q$ words. The upper bound uses unrestricted permutations.

There is an obstacle to making an arbitrary family saturated by preserving its old rows and filling the missing pairs. The last section gives a sparse example requiring a superlinear number of rows for any such completion, even if the alphabet is enlarged and the unmarked images are changed.

## Counting missing pairs

For three distinct indices $i,j,k$, the three sets $P_i(D_j\cap D_k)$ and its two cyclic counterparts are pairwise disjoint by (1). In particular
$$
 |D_i\cap D_j|+|D_i\cap D_k|+|D_j\cap D_k|\le q.
$$
Define $a_{ij}=|D_i\setminus D_j|$ and $\mu_i=(3d_i-q)/4$. The last intersection contains $D_i\cap D_j\cap D_k$, so
$$
                      a_{ij}+a_{ik}\ge2\mu_i.                 \tag{4}
$$
Thus for each $i$ there is at most one $j\ne i$ with $a_{ij}<\mu_i$.

Fix an image $z\in X$ and let $y_i=P_i^{-1}z$. In the [orientation formulation](orientations.md) draw $i\to j$ if $y_i\in D_j$. For $i\ne j$ at most one direction occurs. Call the unordered pair missing if neither direction occurs, and let $M_z$ count these pairs. Over all $z$ each pair $i,j$ is missing exactly $q-d_i-d_j$ times. Hence
$$
                    \sum_z M_z=(r-1)(rq/2-A).                 \tag{5}
$$

Group the indices by $y_i$. A group with common letter $y$ has at most one index $p$ with $y\in D_p$. Call that index the owner of $y$ at $z$ when it exists. Write $h_z$ for the number of letters without an owner, including empty groups. Then $\sum_z h_z=L$. Let $m_i$ count the missing pairs of $i$ with an owner, and set $e_i=m_i+h_z+1$. Put $w_i=1/2$ for owners, $w_i=1$ for all other indices. Each missing pair contributes at most one to $\sum_i w_i m_i$, whence
$$
                    \sum_i w_i e_i\le M_z+r(h_z+1).           \tag{6}
$$

For distinct $i,j$ in the same group,
$$
                              a_{ij}\le e_j.                  \tag{7}
$$
Indeed, take $x\in D_i\setminus D_j$ other than the common letter $y$. If $x$ has an owner $k$, then $k\to i$ and $k\not\to j$. Therefore $i\not\to k$ and $j\not\to k$, since $y_j=y_i$. The pair $j,k$ is missing. Different $x$ give different $k$. The letter $y$ and letters without an owner cost at most $1+h_z$.

### Cost of the extra indices in each group

Put $b_i=(q/2-d_i)_+$ and $H=\sum_i b_i$, using $v_+=\max(v,0)$. We have $\mu_i\ge q/8-3b_i/4$. For each nonempty group $G$ of size $t$ we charge $q/8$ for each of the $t-1$ indices beyond the first. The available amount is
$$
                         \sum_{i\in G}(w_i e_i+3b_i/4).
$$
The following cases give the charge and the possible shortfalls.

* If $t=1$ there is no charge. If $t=2$ without an owner, discard the charge. At most $h_z$ such charges are discarded.
* If $t=2$ with owner $p$ and other index $j$, the shortfall is at most $(\mu_p-a_{pj})_+$ by (7).
* Suppose $t=3$ with owner $p$ and two other indices $i,j$. By (4) and (7), $e_i+e_j\ge2\mu_p$ and the two cyclic inequalities hold as well. Multiply these three inequalities respectively by $1/2,1/4,1/4$ and add. This gives
  $$
   e_i+e_j+e_p/2\ \ge\ 3(e_i+e_j)/4+e_p/2
        \ \ge\ \mu_p+(\mu_i+\mu_j)/2 .
  $$
  The available amount therefore covers $2q/8$.
* Otherwise at least three indices are not owners. Take all these indices, forming a set $B$ of size $s\ge t-1$. For each $i\in B$, average $e_j+e_k\ge2\mu_i$ over distinct $j,k\in B\setminus\{i\}$. Summing gives $\sum_{j\in B}e_j\ge\sum_{i\in B}\mu_i$, enough for $sq/8$.

The number of extra indices at each $z$ is at least $r-q$. For a fixed $p$, by (4) a positive shortfall in a group of two with owner $p$ can occur with only one other index $j$ across **all** images $z$. Their common letter lies in $D_p\setminus D_j$, with distinct letters for distinct $z$. Thus the total shortfall for this owner is at most
$$
                  a_{pj}(\mu_p-a_{pj})_+\le (\mu_p)_+^2/4.
$$
At most one $d_i$ exceeds $q/2$ by (1). Hence $H\le rq/2-A+q/2$ and $\sum_i(\mu_i)_+^2/4\le(r+15)q^2/256$, using $\mu_i\le q/8$ except possibly once, when $\mu_i\le q/2$.

Summing the charges with (5) and (6) proves the finite estimate
$$
 \frac q8\big(q(r-q)-L\big)
  \le (r-1)(rq/2-A)+r(L+q)
       +\frac{3q}4(rq/2-A+q/2)+\frac{(r+15)q^2}{256}.          \tag{8}
$$
For bounded $c=r/q$, put $\lambda=L/q^2$. Dividing by $q^3$ and rearranging gives
$$
               (512c+224)\lambda\ge 160+191c-128c^2-O(1/q).
$$
At saturation the positive root of $128c^2-191c-160$ gives the lower bound in (2). It suffices to consider $c\le3$. For (3), pad with empty domains until $c=2$. This gives $\lambda\ge30/1248-O(1/q)=5/208-O(1/q)$.

## A construction for every large order

The idea is to partition all pairs of lattice points by their difference $v$ and a level of the linear function $x\mapsto v\cdot x$. The level makes two crossed equalities force a zero squared distance. We use nine types of points so that each partial map extends to a permutation satisfying (1) on the full sets $D_i,D_j$.

### Types and extension

Let $n=\lfloor q/9\rfloor\ge17$. Partition the letters into types $a\in\mathbb Z/9\mathbb Z$ of sizes $n_a\in\{n-1,n,n+1\}$ with at least two types of maximal size. For remainder zero use equal sizes. For remainder one use two of size $n+1$ and one of size $n-1$. For any other remainder increase that many sizes by one. For each type $c$, choose a type $d(c)\ne c$ of maximal size.

For $a\ne b$, set
$$
 S_{ab}=a+f(b-a)+\{0,1,2\},\qquad
 f(u)=
 \begin{cases}
    -u & u\in\{1,-1,2,-2\},\\
     u & \text{otherwise}.
 \end{cases}
$$
We have $S_{ab}\cap S_{ba}=\varnothing$. The starting points differ by $-3u$ in the first case and by $u$ in the second, for $u=b-a$. Both differences avoid $0,\pm1,\pm2$ modulo nine. For fixed $a$, the starts of the eight intervals are distinct. A set of $s$ starts covers at least $\min(9,s+2)$ types after adding $\{0,1,2\}$, since adding $\{0,1\}$ strictly increases the size of any proper nonempty set on the cycle.

An arbitrary injection on the whole type $a$ into the $q$ letters can be completed to a permutation whose other inputs of type $b$ have images of types in $S_{ab}$. Apply Hall's theorem to unused outputs. For a nonempty set of inputs from $s\le7$ other types at least
$$
                (s+2)(n-1)-(n+1)\ge s(n+1)
$$
outputs are available, by $n\ge17$. For $s=8$ all unused outputs are available. This proves the extension claim.

### The marked domains

Choose integers $k,m\ge1$ with $m^k\ge n+1$. Let $X_a$ consist of the first $n_a$ points of $\{0,\ldots,m-1\}^k$ in a common order. A letter is $(a,x)$ with $x\in X_a$. For each choice of types $a,c$, difference $v\in\mathbb Z^k$ and integer $u$, make one row for the set
$$
        D=\{(a,x): x\in X_a,\ x+v\in X_c,\ v\cdot x=u\}
$$
if it is nonempty. On the whole type $a$ use the map
$$
 P(a,x)=
 \begin{cases}
   (c,x+v) & (a,x)\in D,\\
   (d(c),x) & (a,x)\notin D .
 \end{cases}                                                \tag{9}
$$
This is injective since $X_a\subseteq X_{d(c)}$ and $d(c)\ne c$. Complete it as above. Every pair of letters $(a,x),(c,z)$ is covered exactly once by a mark, with $v=z-x$ and $u=v\cdot x$.

Consider two distinct rows $i,j$. If their marked types differ, (1) holds by disjointness of the two intervals. Otherwise take $(a,x)\in D_i$ and $(a,y)\in D_j$, and suppose $P_i(a,y)=P_j(a,x)$.

* If both evaluations use the first case of (9), then $c_i=c_j$ and $v_i-v_j=x-y$. Since both points lie in both domains, each of $v_i,v_j$ is orthogonal to $x-y$. Thus $\|x-y\|^2=0$. Now $x=y$ and both row parameters agree, a contradiction.
* If both evaluations use the second case, equality forces $x=y$, incompatible with the domain tests.
* In the mixed case we can assume $(a,y)\notin D_i$ and $(a,x)\in D_j$. Equality gives $y=x+v_j$. Both points are in $D_j$, so $v_j\cdot(y-x)=0$ and $v_j=0$. Again $x=y$ is impossible.

This proves (1). The number of rows is at most
$$
            81(2m-1)^k\big(2k(m-1)^2+1\big).
$$
Take $k=\lfloor\sqrt{\log q}\rfloor$ and $m=\lceil(n+1)^{1/k}\rceil$. Then $(2m-1)^k\le4^k(n+1)$ and $\log m=O(\sqrt{\log q})$, proving the upper bound in (2).

### A sufficient coverage condition

The same extension works for any properly coloured table with $n+1$ columns and $n+1$ available colours in which all full rectangles are rainbow and every column sees every colour. Suppose there are $s$ rows. For each pair of types $a,c$, restrict the columns and colours to the first $n_a,n_c$ labels respectively. Write $F$ for the partial injection carried by one row. Split its domain into at most three sets so that $F(x)\ne y$ for distinct $x,y$ in the same set. Indeed the undirected graph of edges $\{x,F(x)\}$ with loops omitted has maximum degree two and can be coloured with three colours.

Use each nonempty piece as a row with images $(c,F(x))$ on its domain and $(d(c),x)$ elsewhere in type $a$, extending on the other types as before. In the first case of the crossing check for (9), equality would require the same target type, then a repetition in a common column or a repeated diagonal in the original table. Distinct pieces of the same original row have disjoint domains, so both evaluations cannot be marked in that case. In the mixed case equality at distinct points would violate the splitting rule. The other cases are unchanged. This gives
$$
                             R(q)\le243s .
$$
In particular a linear row bound for such tables at every large order is equivalent to a linear bound for $R(q)$, by the immediate converse from (1). The sufficient condition can allow $O(n)$ missing column-colour pairs, since each can first be supplied by a singleton row. Such a row belongs to no full rectangle.

## An obstruction to preserving prescribed rows

We work first with a properly coloured table in which each full rectangle has four distinct colours. The rows from (1) give such a table by writing $P_i x$ at $x\in D_i$. The following example is related to the [obstruction to extending a table to Latin rows](../team/810/orquestador/latinizar.md). Here the missing pairs are pairs of a column and a colour, and a new row has to avoid conflicts with the original rows.

**Claim.** Fix $0<\eta<1/6$. For all sufficiently large $n$ there is a properly coloured $n$ by $n$ table with $n$ available colours, at most $2n^{5/3-\eta}$ filled cells and all full rectangles rainbow. In any extension preserving its entries in their original rows, with every full rectangle still rainbow and with proper colouring, each row can have fewer than
$$
                    t=\left\lceil n^{2/3+2\eta}(\log n)^2\right\rceil
$$
additional entries that use both an original column and an original colour. The extension can add rows, columns and colours. The same holds simultaneously after discarding up to $\lfloor t/12\rfloor$ of the original rows before extending.

**Proof.** Take row and column indices in $\mathbb Z/n\mathbb Z$, giving cell $(i,x)$ colour $i+x$. Select each cell independently with probability $p=n^{-1/3-\eta}$. Call a rectangle bad when it is fully selected and has a repeated diagonal. Delete every cell in any bad rectangle. The remaining table is proper and has the required rectangle property. With probability tending to one the initial selection has at most $2n^2p$ cells by Chernoff.

With probability tending to one, each cell belongs to at most $2K$ bad rectangles for $K=\lceil 1/\eta\rceil$. Indeed, fixing $(i,x)$ and the other row $j\ne i$, the other column must be $x+i-j$ or $x+j-i$. For a fixed sign, as $j$ varies the triples of other cells are disjoint. The probability of at least $K$ selected triples for this sign is at most $\binom{n-1}{K}p^{3K}\le n^{-3\eta K}$. Sum over the two signs and all $n^2$ cells. Write $G$ for this bound on the number of bad rectangles per cell.

Fix a candidate row consisting of an injection $f:D\to\mathbb Z/n\mathbb Z$ where $|D|=t$. For each ordered pair $x\ne y$ of $D$, take the test consisting of two cells
$$
                            (i,x),(i,y),\qquad i=f(x)-y.
$$
If both survive, the candidate and this old row would repeat the colour $f(x)$ on a full rectangle. When adding entries to an old row, the witnessing row could not be that same row because its position at $x$ was already occupied. Thus it suffices to find a surviving test for each candidate.

Each cell is in at most two tests, counting multiplicity. In the first position $x$ is known and $i$ determines $y$. In the second position $y$ is known and $i$ determines $x$ by injectivity. Fix any set of at most $\lfloor t/12\rfloor$ discarded rows. Each costs at most $t$ tests because $i$ and $x$ determine $y$. Among the remaining tests choose greedily a fixed disjoint collection of size $m\ge(t(t-1)-t^2/12)/3\ge t^2/4$ for large $n$. Each step removes at most three tests including the chosen one. The number of these tests initially selected in full is binomial of mean $\nu=mp^2$. The probability of having fewer than $\nu/2$ is at most $\exp(-\nu/8)$.

For each of the $m$ tests consider all potential witnesses to its deletion, each consisting of the two test cells together with a rectangle containing at least one of them and having a repeated diagonal in the original cyclic colouring. There are at most two possibilities of size four per test, since its two columns determine at most two other rows. There are at most $4n$ possibilities of size five per test by the two choices of sign and of the cell. The expected number of fully selected witnesses is at most
$$
                  W=m(2p^4+4np^5)=o(\nu).
$$
Suppose $G$ holds, at least $\nu/2$ tests are selected and none survives. Choose one fully selected witness per selected test. Each cell belongs to at most $1+8K$ chosen witnesses. It is in at most one test, and each of at most $2K$ bad rectangles containing it can witness at most four of the disjoint tests. Greedy selection now gives at least $h=\lceil\nu/(10(1+8K))\rceil$ pairwise disjoint fully selected witnesses. The probability that such a collection exists is at most $W^h/h!$ by independence on disjoint sets and the union bound. This is at most $\exp(-h)$ for large $n$ since $W/h\to0$. This estimate is unconditional, so no independence has been assumed after imposing $G$.

There are at most $n^{2t}$ candidates and at most $n^t$ choices of discarded rows for large $n$. Since $\nu\ge t^2p^2/4$ grows faster than $t\log n$, the union bound for all these choices, together with the probability that $G$ or the size bound fails, tends to zero. This proves the claim.

**Consequence.** Convert the table to a family satisfying (1) on $2n$ letters by assigning each unused real column $x$ its own dummy colour in every row, and completing on the dummy columns. This is the intermediate construction in the [permutation reduction](commutators.md). Any saturation preserving the marked entries together in their rows must use at least
$$
                \frac{n^2-2n^{5/3-\eta}}{t}
                   =\Omega_\eta\big(n^{4/3-2\eta}/(\log n)^2\big)
$$
rows, because all original column-colour pairs must be covered. Even a redefinition of all unmarked images and an enlargement of the alphabet cannot evade that count. Splitting the prescribed rows or discarding some of their marks is outside the claim.

This obstruction can be added to any family with at least $n$ rows on $N$ letters. On a disjoint alphabet of $2n$ new letters, attach the $n$ prescribed rows to $n$ distinct existing rows. Use the identity and no marks on the new alphabet in any other row. Each permutation acts separately on the two alphabets, with marked domain the union of the two domains. Condition (1) follows on each alphabet separately.

For example take $\eta=1/24$ and $n=\lfloor N^{9/10}\rfloor$. This adds $o(N)$ letters and no rows, changing $A/N^2$ by $o(1)$ after renormalizing. If every original row had linear size, this remains true. Yet a saturation preserving the enlarged rows requires $\Omega(N^{9/8}/(\log N)^2)$ rows. Thus even if dense families with a linear row bound exist, a universal argument by filling holes while preserving prescribed rows would fail. A transformation allowed to remove the sparse part is a different question.

## Scope and checks

The [permutation reduction](commutators.md) asks for $A=\Omega(q^2)$ with $r=O(q)$ at every sufficiently large order. Estimate (3) allows positive fractions, and the construction has an extra factor in its row bound. Thus neither assertion decides Erdős 810.

The [integer checks](../experiments/marked_defect.py) test the counting inequalities on 944 families. They check Hall's condition for all nine remainders at $n=17$ and complete the lattice construction at orders 153, 154 and 161, testing (1) through all sets of crossed images. At order 154 the programme also tests the three-way splitting rule after a cyclic change of the internal colours. The final checks enumerate the cyclic tests on injections up to order six and all initial selections at order three. Run `python3 -B experiments/marked_defect.py` and compare the [output](../outputs/marked-defect.txt). The proof does not depend on these tests.
