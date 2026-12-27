# Random triangular Latin squares

27 December 2026. A test of the spectral hypothesis in [block-iteration.md](block-iteration.md). This is a consequence of that proposed argument.

Use binary strings of length $k$, ordered from the first digit to the last. For each pair of prefixes of length $j-1$ choose an independent uniform bit $\ell_j$ and write
$$
          L(x,y)_j=x_j+y_j+\ell_j(x_{<j},y_{<j})
                        \pmod 2\qquad(1\le j\le k).
$$
Every resulting table is Latin, since digits can be solved from left to right. For fixed prefixes of the two arguments, the induced lower-digit table has the same distribution as a fresh table of the shorter length. Distinct blocks of that fixed size have independent internal tables.

**Corollary.** For every fixed $\delta>0$ the probability tends to zero that a subset of at least $\delta\,4^k$ cells, with these colours, has every complete rectangle rainbow.

### The spectral estimate

Let $T_m$ denote the crossing operator of the entire table of order $m=2^k$, normalized by $m$. We show
$$
                  \sup_{k\ge0} \mathbb E\operatorname{tr}(T_{2^k}^6)<\infty .
$$
Start with a fixed table of order $m$. For a symbol $z$ let $p_z$ take a row $x$ to the column $p_z x$ containing $z$. In the extension the permutation for $(z,d)$ is
$$
          (x,t)\mapsto(p_z x,t+d+\ell_{k+1}(x,p_z x)).
$$
The two last bits of a position have four Fourier characters $(-1)^{a t+b s}$. The normalized operator for the larger table kills the two mixed characters $a\ne b$ upon averaging in $d$. It acts by $T_m$ on the constant character. On the character $a=b=1$ it acts by the matrix
$$
         B=m^{-1}\sum_z S_z,\qquad
 (S_z W)(x,y)=\varepsilon_{z,x}\varepsilon_{z,p_z^{-1}y}
                       W(p_z^{-1} y,p_z x),
$$
where $\varepsilon_{z,x}=(-1)^{\ell_{k+1}(x,p_z x)}$. The signs are independent over all $(z,x)$. Each $S_z$ is a self-adjoint signed permutation, with expectation the diagonal projection $F_z$ onto the fixed cells $y=p_z x$. We have $\sum_z F_z=I$. The matrices $C_z=S_z-F_z$ are independent centred contractions, since $S_z$ is the identity on those fixed cells.

Expand the sixth trace moment of $B-I/m$. A word containing a symbol just once has expectation zero by conditioning on the other symbols. The number of surviving words is $O(m^3)$ as there are at most three distinct indices, and each trace has absolute value at most $m^2$. Therefore, conditional on any starting table,
$$
      \mathbb E\,\operatorname{tr}\big((B-I/m)^6\big)=O(1/m).
$$
The scalar inequality $(s+t)^6\le 32(s^6+t^6)$ gives the same order of bound for $\mathbb E\operatorname{tr}(B^6)$. As $\operatorname{tr}(T_{2m}^6)=\operatorname{tr}(T_m^6)+\operatorname{tr}(B^6)$, the sum of the increments over powers of two is bounded.

For any selected cells in an internal table, the operator $L_D$ is nonnegative entrywise and at most the full operator entrywise. Expanding the traces as sums of products of entries gives
$$
                      \operatorname{tr}(L_D^6)\le\operatorname{tr}(T_m^6).
$$
In particular $r_D(\lambda)\le\lambda^{-6}\operatorname{tr}(T_m^6)$.

### Applying the block argument

If the conclusion failed, the event of a selection of density at least $\delta$ would have probability bounded away from zero along a subsequence. For each fixed internal order $m$, the average of the full sixth traces over all aligned $m$-blocks converges in probability to its expectation as the large order tends to infinity, by independence and boundedness at fixed $m$. Intersect the event of a dense selection with the events that these averages are within one of their means at each of the first $j$ internal orders. For every $j$ this intersection is nonempty for arbitrarily large orders in the subsequence. Selecting one such table and one such mask at successively increasing orders gives a deterministic sequence satisfying (1) of [block-iteration.md](block-iteration.md) by Markov's inequality. That theorem would force density tending to zero, a contradiction.

The random choice of a bit on every pair of prefixes is essential to this moment estimate. Setting every bit to zero keeps the Latin structure but gives a growing family of invariant directions. In that case the full operator averages $W(x+h,y+h)$ over all binary strings $h$, so it fixes every function of $x+y$.

