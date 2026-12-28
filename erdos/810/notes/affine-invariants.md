# Frequencies fixed by simultaneous translation

28 December 2026. A second estimate for the [affine swaps](affine-spectrum.md). The obstacle here is that the slope law can be very far from uniform even when its largest atom tends to zero.

Throughout $p$ tends to infinity through primes, and $e(t)=\exp(2\pi i t/p)$. All expectations on field variables are uniform. For a complex matrix $H$ write
$$
 \|H\|_{\square}=\sup_{|r|,|s|\le1}
                  |\mathbb E_{x,y}H(x,y)r(x)s(y)|
$$
with complex multipliers. For a real matrix $B$ of absolute value at most one set
$$
 \sigma(B)=\max_{t\in\mathbb F_p}\|B(x,y)e(txy)\|_\square,\qquad
 F_B((x,y),(x',y'))=B(x,y)B(x,y')B(x',y)B(x',y').
$$

**Lemma.** In the setting of [the translation frequency estimate](affine-spectrum.md), assume $\sigma(B)=o(1)$. For any real $C$ of absolute value at most one,
$$
                     \langle F_B,T F_C\rangle=o(1).             \tag{1}
$$

## Fourier coefficients of the autocorrelation

By the estimate for $T(1-\Pi)$ it suffices to replace both functions by their averages under simultaneous translation. Write
$$
    H_B(d,s)=\mathbb E_{x,y}B(x,y)B(x+d,y)B(x,y+s)B(x+d,y+s).
$$
This is $\Pi F_B$ at $(x'-x,y'-y)=(d,s)$. Define
$$
     c_B(d,k)=\mathbb E_x\left|
                 \mathbb E_y B(x,y)B(x+d,y)e(-ky)
                              \right|^2 .
$$
Then $H_B(d,s)=\sum_k c_B(d,k)e(ks)$, with $c_B(d,k)\ge0$ and $\sum_k c_B(d,k)\le1$. The sign of $k$ can be reversed since $B$ is real. In addition $c_B$ is positive definite on $\mathbb F_p^2$, with $c_B(0,0)\le1$. Indeed its expansion averages the autocorrelation in $x$ of $B(x,y)B(x,y')$ multiplied by the character $e(-k(y-y'))$ over $y,y'$. Each such product is positive definite.

For any $t$ we have
$$
              \mathbb E_d c_B(d,td)\le\sigma(B).                 \tag{2}
$$
In fact the left side is the fourth power of the box norm of $B(x,y)e(txy)$, using the usual complex conjugations at opposite parities. Holding one row and one column fixed in the fourfold product gives the cut norm bound.

Let $\nu$ be the law of the slope $a$. The action on differences sends $(d,s)$ to $(s/a,ad)$. Thus the remaining pairing in (1) is
$$
     \mathbb E_{a\sim\nu,d,s} H_B(d,s)H_{C^\top}(ad,s/a)
           =\mathbb E_{a\sim\nu,d}\sum_k c_B(d,k)c_{C^\top}(ad,ak).   \tag{3}
$$
Only $\max_a\nu(a)=o(1)$ is needed from now on.

## Small doubling among the large coefficients

Write $c=c_B$. If (3) is bounded below along a subsequence, for some fixed small $\tau>0$ the sets
$$
      D=\{(d,k):c(d,k)\ge\tau\},\qquad
      E=\{(d,k):c_{C^\top}(d,k)\ge\tau\}
$$
satisfy
$$
                   \mathbb E_{a\sim\nu}|aD\cap E|\gg p.         \tag{4}
$$
Indeed terms with either factor below $\tau$ contribute at most $2\tau$, by the sum bounds. Both sets have size at most $p/\tau$.

For any $X\subset D$, positive definiteness gives
$$
           \sum_{u,v\in X} c(u-v)\ge \tau^2 |X|^2.               \tag{5}
$$
Apply Cauchy–Schwarz in the positive semidefinite matrix on $X\cup\{0\}$, testing the sum of the vectors against the vector at zero, of norm at most one. Since $\sum c^2\le p$, Cauchy–Schwarz over differences gives additive energy at least $\tau^4 |X|^4/p$. Also every affine line meets $D$ in $o(p)$ points, uniformly. For vertical lines this follows from $\sum_k c(d,k)\le1$. For a line of slope $t$ apply (5) to its intersection $X$ with $D$. Each difference has at most $|X|$ representations, giving $\tau^2|X|\le p\sigma(B)$ by (2) when $X$ is nonempty.

Fix $\epsilon>0$ small enough in (4). While at least $\epsilon p$ points of $D$ remain, apply (5) and the Balog–Szemerédi–Gowers theorem to the remainder to remove a subset of size $\gg_{\epsilon,\tau}p$ with bounded doubling. This takes boundedly many steps. One of the removed sets $X$ still satisfies
$$
                       \mathbb E_{a\sim\nu}|aX\cap E|\gg p.
$$
Since $|E|\ll p$, Cauchy–Schwarz gives $\mathbb E_{a,b\sim\nu}|aX\cap bX|\gg p$ with independent slopes. Fixing some $b$ we therefore obtain $|aX\cap bX|\gg p$ for a set of $a$ of positive mass. Its cardinality tends to infinity. By the Ruzsa triangle inequality through the scaled intersection and bounded doubling, $|X+(a/b)X|\ll p$ for every such $a$. This contradicts [Lemma 2 on scalars in the plane](scalar-stabilizers.md), since $X$ has no line with a positive fraction of its points. This proves (1).

## Use for two crossed factors

For $p_z x=a_zx+b_z$ in the list and any real $C,D,E$ of absolute value at most one, the same hypothesis $\sigma(B)=o(1)$ gives
$$
          \mathbb E_{z,x,u} B(x,p_z u)C(u,p_z x)D(x,z)E(u,z)=o(1).
$$
Indeed the fourth power is bounded by the pairing in (1), by the two Cauchy–Schwarz inequalities in [the simultaneous swap argument](two-swap-paths.md). Interchanging $x,u$ gives the same conclusion for small $\sigma(C)$. These statements are uniform over all the other weights.
