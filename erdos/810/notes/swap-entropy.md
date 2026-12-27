# Fixed points and approximate changes of sign

27 December 2026. Working note for problem 810. This extends the [argument for near-perfect colour classes](../team/810/construccion/parciales.md). It applies to any bounded real matrix. No separation of rows or columns and no exact rule for the signs away from the fixed points are assumed.

Let $X,Y$ have size $n$. An index $i$ drawn from a finite law $\nu$ specifies a bijection $p_i:X\to Y$ and a set $D_i\subseteq X$. Define
$$
  R_i(x,y)=(p_i^{-1}y,p_ix),\qquad M_i=\{(x,p_ix):x\in D_i\}.
$$
We assume $\Pr_i(e\in M_i)\le C/n$ at every position $e\in X\times Y$. In particular this holds when there are at least $n/C$ equally likely bijections and the marked sets $M_i$ are disjoint.

Let $f:X\times Y\to[-1,1]$. Use the uniform probability measure for norms on the rectangle and put
$$
 \gamma=\mathbb E_i\frac{1}{n}\sum_{e\in M_i}|f(e)|,\qquad
 \eta=\mathbb E_i\|f+f\circ R_i\|_1 .
$$
For $k\ge1$, even $L\ge2$ and $0<a<1$, we claim
$$
  2\gamma \le
    2C(2a+4n^2 e^{-ka/2}+L\eta)
       +4kL\eta+2\sqrt{k\log n/L}.                       \tag{1}
$$
In particular, at fixed $C,\gamma_0>0$, if $\gamma\ge\gamma_0$ then
$\eta\ge c(C,\gamma_0)/(\log n)^3$ for all sufficiently large $n$. First take $a$ small enough, then $k$ a sufficiently large multiple of $\log n$ and $L$ an even integer just above a sufficiently large multiple of $k\log n$.

### A sample describing rows and columns

Independently draw $k$ columns $y_b$ with replacement, and $k$ independent uniform thresholds $t_b$ on $[-1,1]$. Give row $x$ the signature
$$
         \bigl(1_{\{f(x,y_b)\ge t_b\}}\bigr)_{b=1}^k.
$$
Draw another independent sample of rows $x_b$ and thresholds to give signatures to the columns. Call all the sample data $S$. Conditional on $S$, define $f_S$ by averaging $f$ on each rectangle of the two signature partitions.

Two rows at mean absolute distance $d$ have identical signatures with probability $(1-d/2)^k$. By a union bound, except on an event of probability at most $2n^2 e^{-ka/2}$, every signature class has diameter at most $a$ in mean absolute distance, on both sides. On this event replacing rows by their class means has $L^1$ cost at most $a$, and the analogous replacement for the columns also has cost at most $a$. The averaging maps commute and are contractions. Thus
$$
       \mathbb E_S\|f_S-f\|_1\le 2a+4n^2 e^{-ka/2}.       \tag{2}
$$

### Recording a long product

Draw indices $i_1,\ldots,i_L$ independently from $\nu$. For a product $P$ of $\ell$ consecutive swaps, the triangle inequality and invariance of the uniform law give
$$
       \mathbb E \| f\circ P-(-1)^\ell f\|_1\le \ell\eta.  \tag{3}
$$
Let $U=R_{i_L}\cdots R_{i_1}$, so $U(x,y)=(u(x),v(y))$. Given $S$, record the list $Z$ of the $2k$ values $u^{-1}(x_b),v^{-1}(y_b)$. Its conditional entropy is at most $2k\log n$ in nats.

The list predicts the signature of $u(x)$ by using $f(x,v^{-1}y_b)$ in the threshold tests instead of $f(u x,y_b)$. The expected fraction of rows with any prediction error is at most $kL\eta/2$. Indeed each threshold contributes half the absolute entry difference, and $v^{-1}y_b$ is a uniform column for fixed $U$. Apply (3) and sum over tests. The same bound holds for predicting the signatures of $v(y)$.

The chain rule gives a position $j$ with
$$
 I(i_j;Z\mid S,i_1,\ldots,i_{j-1})\le 2k\log n/L.
$$
Write $Q=R_{i_{j-1}}\cdots R_{i_1}$ and $V=U Q^{-1}=R_{i_L}\cdots R_{i_j}$. The predictions just made give approximate signatures for the two coordinates of $V e$ by evaluating them at $Q^{-1}e$. The prefix is known. Every marked set is a matching, and $Q^{-1}$ carries matchings to matchings, including when it exchanges the two parts. Thus for **any** marked set, even one selected after seeing the entire word, the number of its positions with an incorrect predicted signature is at most the number of bad rows plus the number of bad columns for $U$.

### Testing a hidden index

For any $i$, use the statistic
$$
       F(i,V,S)=\frac{1}{n}\sum_{e\in M_i}\operatorname{sgn}(f(e)) f_S(Ve).
$$
It belongs to $[-1,1]$. Replace the signatures in $f_S(Ve)$ by the predictions, using zero if a predicted class is empty. The resulting statistic depends only on $i,S,Z$ and the prefix. Its expected absolute error is at most $2kL\eta$ for either $i=i_j$ or an independent fresh $i=i'$. By Pinsker's inequality applied to the conditional mutual information and the independence of $i_j$ from $S$ and the prefix,
$$
 |\mathbb E F(i_j,V,S)-\mathbb E F(i',V,S)|
      \le 4kL\eta+2\sqrt{k\log n/L}.                       \tag{4}
$$
Equivalently one can use the relative entropy of the joint law of $(i_j,S,Z,\text{prefix})$ from the product of $\nu$ and the law of $(S,Z,\text{prefix})$.

For $i=i_j$, $V$ acts on $M_i$ exactly as $W=R_{i_L}\cdots R_{i_{j+1}}$, since $R_{i_j}$ fixes every position in that matching. The pair $(S,W)$ is independent of $i_j$. For $i=i'$ it is $(S,V)$ that is independent of $i'$. For any $g$ on the rectangle independent of an index $i$,
$$
 \mathbb E \frac1n\sum_{e\in M_i}|g(e)|\le C\,\mathbb E\|g\|_1 .
$$
Consequently (2) and (3) show that the expectations in (4) differ from $(-1)^{L-j}\gamma$ and $(-1)^{L-j+1}\gamma$, respectively, by at most $C(2a+4n^2 e^{-ka/2}+L\eta)$ each. This proves (1).

### Mean square variant

Put $s^2=\mathbb E_i\|f+f\circ R_i\|_2^2$. Both appearances of $L\eta$ in (1), including the one multiplied by $4k$, can be replaced by $\sqrt L\,s$. Indeed $T:f\mapsto\mathbb E_i f\circ R_i$ is a self-adjoint contraction. For a product of $\ell$ independent swaps,
$$
 \mathbb E\| f\circ P-(-1)^\ell f\|_2^2
 =2\langle f,(I-(-T)^\ell)f\rangle
 \le 2\ell\langle f,(I+T)f\rangle=\ell s^2,
$$
since $1-t^\ell\le\ell(1-t)$ on $[-1,1]$. Cauchy–Schwarz gives the required substitute for (3). This yields $s\ge c(C,\gamma_0)/(\log n)^2$.

If the group generated by the swaps has order $H$, one may instead record $U$ itself at entropy cost at most $\log H$ and use $f$ directly in the test. The two prediction errors and the two errors from (2) vanish. This gives
$$
   2\gamma\le 2C \sqrt L\,s+\sqrt{2\log H/L}.
$$
In this case $s\ge c(C,\gamma_0)/\sqrt{1+\log H}$.

### Scope

For the completed permutations in [the fixed-point formulation](reflections.md), take $f=2\,1_A-1$. Then $\gamma$ is the mean marked size divided by $n$, while
$$
 \eta=2(1-2|A|/n^2)+4\mathbb E_i|M_i|/n^2 .
$$
The contribution from two empty positions is too large at a fixed density below $1/2$. Nor can one suppress that contribution by adjoining independent repetitions and taking a balanced sign if the pairs of bits have a fixed maximal correlation below one. What is missing is a construction of a different real score with small error from disjointness alone, or a method that tolerates a constant error.
