# Fourier decay for paired ternary actions

28 December 2026. A spectral estimate for [ternary words](ternary-words.md). All vector spaces in this note are over $\mathbb F_3$, with $e(t)=\exp(2\pi i t/3)$. We allow arbitrary correlations between letters. In particular signs can be identical in many pairs of positions.

Take the board on two copies of $V=\mathbb F_3^k$ and put $n=3^k$. Each of $r\ge\delta n$ symbols has at least $\delta n$ marks on the graph of
$$
             p_z x=a_z x+b_z,\qquad a_z\in\{1,-1\}^k,\quad b_z\in V ,
$$
using coordinatewise multiplication. The marks are distinct across the list, and every full rectangle of marks is rainbow. Let $z$ be uniform on this list. The [translation bound](rich-translations.md) gives
$$
          \Pr(a_z|_I=d)\le C\exp(-\eta |I|)                        \tag{1}
$$
for every set of positions $I$ and sign word $d$, with $C,\eta>0$ depending only on $\delta$.

## The estimate

For functions of $(x,x',y,y')$ let $T$ average the substitutions
$$
            (p_z^{-1}y,p_z^{-1}y',p_z x,p_z x') .
$$
For a Fourier character with frequencies $(l,l',m,m')$ call a position active if the pair of total frequencies $(l+l',m+m')$ there is nonzero. The spaces with the same active set are invariant under $T$. On a space with $s$ active positions we claim
$$
                              \|T\|\le C_1\exp(-c_1s)               \tag{2}
$$
in normalized $L^2$, with constants depending only on $\delta$.

First undo the interchange of the two pairs of arguments in the output variables. The frequencies of a character change only by simultaneous sign flips in each position. On its orbit let $i\in\{1,-1\}$ index the two choices at an active position, multiplying all four reference frequencies by $i$. The action there is
$$
         \mathbf e_i\longmapsto e(i t_z)\mathbf e_{a_z i},
         \qquad t_z=(v-a_z u)b_z,\quad (u,v)=(l+l',m+m')\ne(0,0),    \tag{3}
$$
with local letters in the formula. This follows by using $p_z^{-1}x=a_z x-a_z b_z$. Take the group of all six matrices of this form with $a\in\{1,-1\}$ and $t\in\mathbb F_3$ free and independent. For fixed $u,v$ the actual law in (3) may be supported on a proper subset. The representation of the whole group is two-dimensional, irreducible and unitary. Indeed the diagonal subgroup has two distinct eigencharacters interchanged by a flip. In the usual affine coordinates $(a,h)$ with product $(a,h)(a',h')=(aa',h+ah')$, the matrix (3) corresponds to $(a,at)$. Inactive positions only have the sign action, which can be diagonalized independently. Therefore (2) follows if for every choice of active total frequencies the average of the tensor product of (3) has exponentially small norm even with arbitrary complex weights of modulus at most one.

Write $g_z=(a_z,h_z)$ for the resulting element of $G=V_s\rtimes\{\pm1\}^s$, $V_s=\mathbb F_3^s$, using only these $s$ active letters. In particular
$$
                             h_{z,i}=(a_{z,i}v_i-u_i)b_{z,i}.       \tag{4}
$$
Below, $a_z,b_z$ refer to the selected positions when working in $G$.

## Tests on sets of letters

Consider any $m$ disjoint nonempty sets $I$ of active positions. On each, specify signs $c_i$, a nonzero vector $(\lambda_i)_{i\in I}$ and two values $t_{I,+},t_{I,-}$. The test on $I$ requires, for some $\alpha\in\{\pm1\}$,
$$
        a_{z,i}=c_i\alpha\quad(i\in I),\qquad
                   \sum_{i\in I}\lambda_i h_{z,i}=t_{I,\alpha}.      \tag{5}
$$
There is an exponential upper bound $C_2 e^{-c_2 m}$ on the probability of passing all these tests, uniform even in the sizes of the sets. Both this assertion and (1) hold for the law of $g_z$ translated on either side by fixed elements of $G$. Indeed an affine group translation changes the signs by fixed factors, multiplies $h_{z,i}$ by a fixed sign and adds a quantity depending only on $a_{z,i}$ and the position. Thus the translated tests pull back to tests of the same kind.

To prove the assertion for the original law, choose in each test one branch $\alpha_I$ where
$$
                   w_i=\lambda_i(c_i\alpha_I v_i-u_i)\quad(i\in I)
$$
is a nonzero vector. Such a choice exists by the nonzero total frequencies. For a uniform board cell $(x,y)$ count the number $N$ of sets on which
$$
                   \sum_{i\in I} w_i(y_i-c_i\alpha_I x_i)=t_{I,\alpha_I}.
$$
These are independent events with probability $1/3$. For a fixed passing $z$ and uniform $x$ on its full graph, the events are again independent. On sets using the chosen branch the equality is certain by (4), and on the rest it has probability $1/3$ since the coefficient of $x$ is nonzero.

Choose $\gamma>0$ small. The passing symbols using the chosen branch fewer than $\gamma m$ times satisfy fixed signs on one representative of all but $\gamma m$ sets. Summing (1) over at most $\sum_{j\le\gamma m}\binom mj$ possibilities gives exponential decay for sufficiently small $\gamma$. For every other passing symbol, the chance on its graph that $N<m/3+\gamma m/3$ is exponentially small in $m$ by Hoeffding's inequality. For large $m$ at least $\delta n/2$ marks of that symbol therefore have $N\ge m/3+\gamma m/3$. The fraction of the board with this property is exponentially small, again by Hoeffding. Count the distinct marks there and use $r\ge\delta n$. This proves the test bound.

## Consequences of slow decay

Suppose along a sequence $s\to\infty$ the weighted norm in question is $\exp(-o(s))$. Apply the argument through (4) of [the estimate for simple factors](simple-powers.md). This part uses only Schur orthogonality for a tensor product irreducible of dimension $2^s$, the size $6^s$ of $G$, and [Tao's approximate group theorem](https://arxiv.org/abs/math/0601431v3) on two sets, as in [the mixed estimate](mixed-powers.md). For clarity, if the weights are specified on labels, first average them on each fibre of $g_z$. The argument gives a symmetric set $H$ containing the identity with $H^2$ covered by $\exp(o(s))$ left translates of $H$, such that
$$
                    |H|\le 3^s\exp(o(s)),\qquad A=H^2 .
$$
On $A$ there is a law $\xi$ satisfying (1) and the bound for (5), both with an additional factor $\exp(o(s))$. Indeed the law of the difference of two independent samples retains the tests by conditioning on the first sample, and the argument restricts that law to a right translate of $H^2$ of probability $\exp(-o(s))$ and translates back.

Write $\Sigma$ for the signs attained in $A$, $B=A^4\cap V_s$ and $P_a$ for diagonal multiplication by $a$. By (1), $|\Sigma|\ge\exp(\eta s-o(s))$. Each fibre of $A$ over these signs has size at most $|B|$ by taking differences. Conversely multiplying $A^j\cap V_s$ by a representative for every sign gives disjoint sets in $A^{j+1}$. Thus for every fixed $j$
$$
                |\Sigma|\,|A^j\cap V_s|
                   \le \exp(o(s))|H|\le\exp(o(s))|\Sigma|\,|B|.
$$
It follows that $|B+B|\le\exp(o(s))|B|$ and $|B+P_aB|\le\exp(o(s))|B|$ for each $a\in\Sigma$, the latter by conjugation. By [Gowers, Green, Manners and Tao, Theorem 1.1](https://arxiv.org/abs/2404.02244v2) there is a subspace $W\le V_s$ with $|W|\le |B|$ such that $B$ is covered by $\exp(o(s))$ cosets of $W$. Therefore
$$
      \operatorname{codim} W\ge c s,\qquad
             \dim(W+P_a W)-\dim W=o(s)\quad(a\in\Sigma)             \tag{6}
$$
for some $c>0$. The first inequality uses $|\Sigma||B|\le \exp(o(s))3^s$. For the second, a translate of $W$ contains a subset of $B$ of size at least $|W|\exp(-o(s))$. The sum map on two copies of this translate with the second multiplied by $P_a$ has constant fibre size $|W|^2/|W+P_a W|$. Compare the lower bound on its image on the two subsets with the upper bound on $|B+P_aB|$. All errors here and below are uniform for the indicated choices.


## Relations on disjoint sets

We explain how to exploit (6) in the presence of linked signs. Work in $W^\perp$. Its dimension increase upon adding its image under $P_a$ is the same as for $W$, by orthogonal complementation. Put a basis of $W^\perp$ in row form $(1,M)$ with an identity matrix in the pivot positions $R$. Write $D$ for the remaining positions. Then
$$
                    \operatorname{rank}(P_{a_R}M-MP_{a_D})=o(s).   \tag{7}
$$
This follows by applying $(x,y)\mapsto y-xM$ to the transformed rows. By (1), which applies to $\xi$, the projection of $\Sigma$ to $R$ has exponentially many words. On a subset $I$ of $m=\Omega(s)$ of these positions this projection contains every sign pattern, by the Sauer–Shelah bound (see also the proof in [the mixed estimate](mixed-powers.md)). Put $N=M_{I,D}$.

Fix an arbitrarily small constant $\epsilon>0$. We claim that $N$ differs by rank at most $\epsilon s+o(s)$ from a matrix $N_0$ with at most one nonzero entry per column. For each nonzero entry in row $i$ and column $j$ of $N_0$ we associate the condition $a_i=a_j$. Every $a\in\Sigma$ satisfies all but $o(s)$ of these conditions.

We need the following elementary completion observation. If a square matrix $L$ has rank at most $b$ on every submatrix with disjoint row and column index sets, it differs from a diagonal matrix by rank at most $3b$. Indeed take a largest invertible minor with disjoint index sets $U,V$, of size $d\le b$. On rows and columns outside $U\cup V$ its off-diagonal entries agree with those of
$L_{*,V} (L_{U,V})^{-1} L_{U,*}$ by the bordered determinant formula. For the other rows outside $U$ and columns outside $V$ the same conclusion holds when their indices do not occur in $U\cup V$. More directly, the displayed product already agrees on every row in $U$ and every column in $V$. After subtracting it and a diagonal matrix, only the rows in $V$ and columns in $U$ can remain nonzero. This gives the bound including the case $d=0$.

Whenever the rank of the columns still under consideration in $N$ exceeds $\epsilon s$, take an invertible submatrix $T=N_{I',J}$ of size $l$ equal to this rank. For each sign word $x$ on $I'$ take a realizing $a\in\Sigma$ and let $F(x)=a_J$. Equation (7) gives
$$
                     \operatorname{rank}(T^{-1}P_x T-P_{F(x)})=o(l).
$$
Hence $F$ preserves coordinatewise multiplication and the weight (number of negative signs) up to uniform Hamming error $o(l)$ for the product rule and absolute error $o(l)$ for the weight. For multiplication use subadditivity of rank on telescoping the products. For weights compare ranks after subtracting the identity. By the binary stability step following (7) of [the mixed estimate](mixed-powers.md), one permutation $\pi:I'\to J$ has $F(x)=\pi x$ except on $o(l)$ positions uniformly in $x$. To recall that step, the three-term Fourier test gives a binary linear map at mean distance $o(l)$, and comparison at $x,y,xy$ makes the distance uniform. Weight preservation on uniform and then biased random inputs forces all but $o(l)$ outputs to copy a single bit. Testing the unused inputs gives the permutation.

Comparing with (7) on this same minor, for **every** $a\in\Sigma$ the words $a_J$ and $\pi a_{I'}$ differ in $o(l)$ places. After permuting the columns by this matching, $T$ commutes up to rank $o(l)$ with every sign matrix. On any disjoint row and column sets choose opposite signs there. Consequently every such submatrix has rank $o(l)$, and the completion observation replaces $T$ by a diagonal matrix up to rank $o(l)$. Finally the rows of $N_{I,J}$ outside $I'$ have rank $o(s)$ altogether. Indeed choose a word negative on $I\setminus I'$ and positive on $I'$. Its signs on $J$ are positive with $o(s)$ exceptions. Use (7) on these rows and columns. This proves the claimed approximation on the chosen columns $J$.

Remove $J$ and repeat, keeping the full row set $I$. There are at most $1/\epsilon$ steps, a fixed number. Set the residual columns to zero at rank cost at most $\epsilon s$. This proves the claim. In particular with one set per $i\in I$, consisting of the pivot $i$ and all columns having a nonzero entry in its row of $N_0$, the sets are disjoint. In each set take the coefficient vector given by the corresponding row of $(1,N_0)$ on that set. Denote the resulting $m$ linear forms by $L_i$. The vector $(L_i(b))_{i\in I}$ as $b$ ranges over $B$ has at most
$$
                               3^{\epsilon s+o(s)}                  \tag{8}
$$
possible values. This uses the coset cover of $B$ and the vanishing of the original row forms on $W$.

## Testing commutators

There is a fixed element $g=(a,h)\in A$ with $a_i=-1$ on at least $\gamma m$ pivots $i\in I$ for a fixed $\gamma>0$ depending only on the exponent in (1). Otherwise sum (1) for $\xi$ over the Hamming ball around the positive word. Remove from these pivots any whose set has inconsistent signs for $a$, at cost $o(s)$. Take $g'=(a',h')\in A$. Apart from another $o(s)$ sets, depending on $g'$, the signs $a'$ are constant on every remaining set, say of value $\alpha$. The element
$$
                 gg'(g'g)^{-1}=(1,(1-a')h+(a-1)h')
$$
belongs to $B$. Fix one of the vectors in (8) for this commutator. On each consistent remaining set we have now prescribed
$$
                        (1-\alpha)L_i(h)-2 L_i(h')
$$
and hence $L_i(h')$ as a function of $\alpha$. These are tests of the form (5) with $c_j=1$. For the law $\xi$ the probability of passing them is at most $\exp(-c_2\gamma m+o(s))$. There are $\exp(o(s))$ choices for the exceptional sets and at most $3^{\epsilon s+o(s)}$ vectors to consider. Since the lower bound for $m/s$ and the choice of $\gamma$ are independent of $\epsilon$, choose $\epsilon$ sufficiently small to make the union bound tend to zero. This contradicts the support of $\xi$ on $A$, proving (2).

