# Iterating the transfer on nested Latin squares

27 December 2026. Working proof for a restricted class in Erdős 810. The principal tools are the [fourth-block transfer](block-transfer.md), the [coupling lemma](block-coupling.md) and compactness of the large singular values. No reduction of arbitrary tables to this class is known.

## Setting and conclusion

Fix an unbounded strictly increasing sequence of orders $n_1,n_2,\ldots$, each dividing the next. Use nested partitions into consecutive blocks of each order. In a Latin square of order $n_j$ require that, for every $k<j$, the $n_k$-blocks have a Latin square of macrocolours of order $m=n_j/n_k$, and each symbol has the form (macrocolour, internal colour in $[n_k]$). We may for example label symbols by digit strings and take common prefixes. Require these conventions to agree on further restriction. Each block thus has its own internal Latin square, and equality of macrocolour and internal colour implies equality in the full square.

Select a set $A$ of cells, coloured by their Latin symbols, such that every fully selected rectangle is rainbow. Let $D$ denote a block with its internal Latin square and selected mask $A_D$. On an order $K$ block use the uniform probability measure on the $K^2$ positions. Put $f_D=1_{A_D}$. For each internal colour $z$, let $M_z$ be the partial permutation matrix of its selected cells. Define the self-adjoint operator
$$
          L_D W=\frac1K\sum_{z=1}^K M_z W^\top M_z .
$$
Each summand before normalization is a coordinate swap on a subrectangle and zero elsewhere. Thus $L_D$ preserves nonnegativity and is a contraction in $L^1,L^2,L^\infty$. Its graph has a loop on each selected position. By the rainbow condition, these loops give the only contributions to
$$
                 \langle f_D,L_D f_D\rangle=|A_D|/K^3.
$$
This inner product uses the probability measure. The trace of an operator below is the ordinary unnormalized trace.

**Proposed theorem.** Consider any sequence of these selected Latin squares of orders $n_j\to\infty$ (a subsequence of the orders is allowed). In each fixed order $n_k$ take a uniformly random aligned block $D$ of the large square. Suppose that for every $\lambda>0$ the number of singular values of $L_D$ above $\lambda$ is bounded in probability, uniformly over the limiting block laws as $k\to\infty$. More precisely, for $r_D(\lambda)$ that number, require
$$
   \lim_{R\to\infty}\limsup_{k\to\infty}
        \limsup_{j\to\infty}\Pr(r_D(\lambda)>R)=0.            \tag{1}
$$
Then the selected density tends to zero. A sufficient condition is a uniform bound on the expected $\operatorname{tr}(L_D^4)$ in these limits, since $r_D(\lambda)\le\lambda^{-4}\operatorname{tr}(L_D^4)$.

## Consistent laws

Suppose along a subsequence the selected density is at least $\delta>0$. Pass to limits of the uniform block laws at each fixed order by diagonal extraction. These finite laws are consistent under uniform further restriction. Let $d_k$ be the selected density in the random block of order $n_k$. For $h\le k$, sample the block at level $k$ first, then its uniform block of order $n_h$. Since the conditional expectation of $d_h$ is $d_k$,
$$
             \mathbb E(d_h-d_k)^2=\mathbb E d_h^2-\mathbb E d_k^2 .
$$
The second moments decrease with $k$, and the means are at least $\delta$. We can arrange consistent laws $\mathcal A_k$ for which, with $p=\delta/4$,
$$
                     \Pr_{\mathcal A_k}(d_k<p)\longrightarrow0.          \tag{2}
$$
Indeed, condition the original limiting law at level $l$ on $d_l\ge\delta/2$, of probability at least $\delta/2$. Take limits of its restrictions to each fixed $k$ as $l\to\infty$ along a subsequence. The displayed second moment identity bounds the new probability of $d_k<\delta/4$ by $32\delta^{-3}$ times the difference between $\mathbb E d_k^2$ and the limiting second moment before conditioning. This tends to zero. The laws still satisfy the spectral hypothesis, since at each fixed $k$ the conditioning multiplies any event probability by at most $2/\delta$. All selected masks remain exactly rainbow.

## The induction statement

Enhance the random block $D$ at level $j$ by a binary mask $H_D\supseteq A_D$. We distinguish exactness of $A_D$ from a small error allowed for $H_D$. Write $g_D=1_{H_D}$ and $d(S;B)=|S\cap B|/|B|$ for a set of positions $S$ and a subblock $B$. For $t\ge0$ ask for enhancements along some unbounded subsequence of levels such that
$$
 \mathbb E\langle g_D,L_D f_D\rangle\longrightarrow0,                    \tag{3}
$$
and, for a uniformly random aligned $n_h$-block $B$ of the level $j$ board,
$$
 \lim_{h\to\infty}\limsup_{j\to\infty}
       \mathbb E\,(t-d(H_D;B))_+=0 .                                    \tag{4}
$$
In (3) and (4) the underlying unenhanced board has law $\mathcal A_j$. The enhancements need not be consistent. This holds for $t=0$ by taking $H_D=A_D$. We will increase $t$ by the fixed amount $q=p^2/2$. The assertion is impossible for $t>1$.

### Couplings at a fixed level

For each fixed $k$, let $\mathcal P_k$ be a subsequential limit of the law of a uniformly chosen enhanced $n_k$-block of the level $j$ boards in (3) and (4), with $j\to\infty$. The underlying marginal is $\mathcal A_k$. If $B$ is a uniform level $h$ block in a draw $V$ from $\mathcal P_k$, then for $h\le k$
$$
                \mathbb E(t-d(H_V;B))_+\le \epsilon_h,\qquad
                \epsilon_h\longrightarrow 0,                           \tag{5}
$$
where $\epsilon_h$ is the limsup in (4) before taking the outer limit. This holds because uniform restrictions compose.

By the [coupling lemma](block-coupling.md), $\mathcal P_k$ is a mixture of laws $\mu$ with the following property. For every $D$ in their support there is a coupling $\pi_D$ of $U,V$, each with law $\mu$, for which
$$
              g_V(e)(L_D f_U)(e)=0\quad\text{for every }e,               \tag{6}
$$
and the same holds with $U,V$ interchanged. In particular $A_D\cap A_U\cap H_V=\varnothing$ by the loops. To apply the lemma take the entire enhanced block as its type. For two copies of $D$ sharing a macrocolour, a violation of the allowed pair condition on the crosses gives at least one pair of selected cells counted in (3), with the crosses in $A$ and $H$. Distinct macro pairs can be charged to distinct pairs of fine cells, up to a factor of two for order. Thus for $K=n_k$ fixed the expected number of exceptions is $o((n_j/K)^3)$ as required. Exact validity of the enhancements *inside* the blocks is unnecessary.

## The new enhancement

Use $D\sim\mathcal P_k$ and a uniform position $e$. Along a subsequence $k\to\infty$ the distribution of
$$
                         Z_k=(L_D f_D)(e)\in[0,1]
$$
converges weakly. Choose numbers $\eta_k\downarrow0$ sufficiently slowly that
$$
            \lim_{\tau\downarrow0}\limsup_k
                   \Pr(\eta_k<Z_k\le\tau)=0 .                           \tag{7}
$$
For example take continuity points decreasing to zero and keep each threshold until the probability below the next one is within a vanishing error of its limit. This includes in the threshold the entire limiting mass at zero.

Replace the old enhancement by
$$
            H'_D=A_D\cup\{e:(L_D f_D)(e)\le\eta_k\}.
$$
By the exact rule for $A_D$, (3) for $H'_D$ follows from the bound $1/n_k+\eta_k$. We next show (4) with $t+q$. The order of the limits in (7) lets us make a fixed-precision comparison before sending the smaller level $h$ to infinity.

## The comparison estimate

For each $\xi>0$, and for all sufficiently large $k$ along this subsequence, partition each of the laws $\mu$ into finitely many classes. Call $C(D)$ the class of $D$. Except for a set of draws of total probability at most $\xi$, the classes have conditional mass $\mu(C(D))\ge c_\xi>0$, where $c_\xi$ does not depend on $k$ or $h$. For each draw $D$ use the coupling $\pi_D$ conditioned on $U\in C(D)$. We claim that the partitions can be chosen so that
$$
             \mathbb E\, d(H_V\setminus H'_D;[n_k]^2)\le\xi .            \tag{8}
$$
Here and below the sampling order is to draw the mixture component $\mu$, then $D\sim\mu$, then the conditioned coupling. In particular, conditional on the component and the class, the marginal of $U$ is the conditional law in the class, independently of $D$.

**Partition fact.** For any law of vectors of norm at most one in a finite dimensional real Hilbert space, and any $\kappa,\beta>0$, a partition into a bounded number of classes depending only on $\kappa,\beta$ has conditional covariance of operator norm at most $\kappa$ outside classes of total probability at most $\beta$. To prove it, split each class of excessive covariance along the sign of a centred projection with variance above $\kappa$. The projection has absolute value at most two, so its mean absolute value is at least $\kappa/2$. By Cauchy–Schwarz the conditional mean vectors on the two subclasses have squared displacement from the parent mean at least $\kappa^2/4$ on average. If the total mass of excessive classes exceeds $\beta$, this increases the average squared norm of class means by at least $\beta\kappa^2/4$. That average is bounded by one. Splitting all excessive classes at each step proves the fact.

Apply this to $f_U$ in the probability $L^2$ space on positions. Write $m_C$ for its conditional mean in a class. We may ignore classes of very small probability, since their number is bounded. For a fixed $D$ in a good class with $r_D(\lambda)\le R$, the conditional law in (8) satisfies
$$
        \mathbb E \|L_D(f_U-m_C)\|_2^2\le R\kappa+\lambda^2.              \tag{9}
$$
Project onto the right singular vectors with singular values above $\lambda$. Each has conditional variance at most $\kappa$. The complementary mean square is at most $\lambda^2$ by the norm bound on the input vectors.

Fix $\tau>0$ and $s>0$. Set $w_D=f_D\,1_{\{m_C<s\}}$. Its expected mean over positions is at most $s$, by conditioning on each class and then on a position. The $L^1$ contraction gives $\mathbb E\|L_D w_D\|_1\le s$. Except on positions of average mass at most $2s/\tau$, if $Z_k>\tau$ then
$$
                    L_D m_C\ \ge\ s L_D(f_D-w_D)>s\tau/2 .
$$
At a position in $H_V$ the left side in (6) requires $L_D f_U=0$. Hence by (9) the probability that a position in $H_V$ with $Z_k>\tau$ remains, after these exceptions, is at most $4(R\kappa+\lambda^2)/(s\tau)^2$, plus the probability of bad classes and excessive ranks.

For (8), first choose $\tau$ by (7), then $s$ small, then $\lambda$ small. Choose $R$ by (1), and finally $\kappa$ and $\beta$ small. All these choices depend on $\xi$ and the limiting laws but are independent of $h$ and sufficiently large $k$. The probability of classes with mass below $c_\xi$ can be made at most $\xi$ by the bound on their number. This proves the claim.

## A gain in a random smaller block

For a fixed $h\le k$ draw a uniform level $h$ block $B$ independently of the boards and couplings. Let $v>0$. Except for probability at most
$$
       \Pr_{\mathcal A_h}(d_h<p)+v/q ,
$$
the conditional chance given $D,B,\mu$ that $d(A_D\cap A_U;B)\ge q$ is at least $v$. Indeed, fix the class and $B$. Suppose a subset of class probability $b$ consists of draws $D$ with density at least $p$ on $B$ whose conditional chance of this overlap is less than $v$. The expected overlap of two independent class draws, counted only when both belong to that subset, is at least $b^2p^2$ by Cauchy–Schwarz on the positions of $B$. It is at most $b^2q+bv$ by the definition of the subset. Thus $b\le v/q$. Now use consistency for the unenhanced $D$.

By (6) and $A_D\subset H'_D$,
$$
     d(H'_D;B)\ge
       d(H_V;B)+d(A_D\cap A_U;B)-d(H_V\setminus H'_D;B).
$$
For a draw with conditional overlap probability at least $v$, multiply the positive part of $t+q-d(H'_D;B)$ by $v$ and bound it by the conditional expectation of
$$
             (t-d(H_V;B))_+ +d(H_V\setminus H'_D;B).
$$
Indeed this bounds the positive part on the overlap event. On classes of mass at least $c_\xi$, the marginal of $V$ in the conditioned coupling is dominated by $\mu/c_\xi$. For $0\le t\le 1$, averaging and using (5) and (8) gives
$$
 \mathbb E (t+q-d(H'_D;B))_+
 \ \le\ 2\bigl(\Pr_{\mathcal A_h}(d_h<p)+v/q+\xi\bigr)
             +\frac{\epsilon_h/c_\xi+\xi}{v}.
$$
Take the limsup over $k$, then over $h$. For fixed $v,\xi$ the term with $c_\xi$ disappears. Send $\xi$ to zero and then $v$ to zero. This proves (4) at $t+q$ and completes the induction.

## What remains

Condition (1) is a uniform compactness assumption on the individual crossing operators. It does not specify common singular vectors. The elementary estimate $\operatorname{tr}(L_D^2)\le n_k$ allows a growing number of large modes. Nor is the nested Latin structure part of the original question. Both issues remain if this strategy is to answer 810 in full.

