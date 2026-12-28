# Arbitrary selections on letterwise permutations of ternary words

28 December 2026. A restricted result for Erdős problem 810.

## Theorem

Let $X=Y=\mathbb F_3^k$, $n=3^k$. For each of at most $Cn$ symbols $z$ choose a permutation $p_z:X\to Y$ by applying a permutation of the three letters in each position separately. The choices in different positions can be dependent. Mark any subset of the graph of $p_z$ with symbol $z$, with at most one mark per cell. If every full rectangle of marks is rainbow, the number of marks is $o(n^2)$ as $k\to\infty$.

The supporting permutations need not be distinct. The disjointness assumption is only on the marked cells. This differs from the [condition on row permutations](five-letters.md) used for alphabets of size at most five. Here a pair of rows of the graph of a symbol is tested only if both cells on that graph are marked.

We use the [spectral bound](ternary-spectrum.md), whose input about the distribution of signs follows from the [bound for rich translations](rich-translations.md). The argument below concerns the choice of a smaller board. A restriction will suppress the nonconstant Fourier terms at bounded levels in a product of four functions. It will also force a dichotomy for the bilinear forms that are visible across a swap.

## Restrictions and the crossing count

Suppose there is a sequence of masks $A$ of density at least $\delta>0$ contradicting the theorem. A restriction to $l$ positions chooses a uniform set of that size, and fixes the other letters independently and uniformly on the two sides. Restriction of a restriction to fewer positions again has this law. Conditional on the fixed letters and positions we use the resulting square as a new board, renaming the positions in increasing order.

On a board of side $N=3^l$, the expected density is at least $\delta$. The expected number of symbols whose full permutations meet the board is at most $CN$, since for each symbol the probability of compatibility of the fixed letters is $N/n$. Consequently with probability at least $\beta>0$ the density is at least $\delta/2$ and at most $L N$ symbols meet the board, for fixed $L$ sufficiently large. On this event take as our list the symbols having at least $\delta N/(4L)$ marks in the restriction. Their number is at least $\delta N/4$. We call the board good. A good board has a list satisfying the hypotheses of the spectral bound with fixed parameters. Keep **all** the marks of $A$ on the board when testing crossed cells.

Write $D_z$ for the rows marked by the listed symbol $z$. With $z$ uniform on the list and $x,u$ independent uniform rows, set
$$
      \Lambda(B,C)=\mathbb E_{z,x,u} 1_{D_z}(x)1_{D_z}(u)
                                  B(x,p_z u)C(u,p_z x).
$$
We have $\Lambda(A,A)\le 1/N$, since $x\ne u$ would give a repeated diagonal. Each crossed cell taken before the two indicators is uniform on the board. In particular switching a factor between functions bounded by one costs at most their $L^1$ distance when the other factor is bounded by one.

For a real matrix $B$ of modulus at most one put
$$
 \begin{split}
    F_B(x,x',y,y')&=B(x,y)B(x',y)B(x,y')B(x',y'),\\
    \sigma(B)&=\sup_{R,f,g}
            |\mathbb E_{x,y} B(x,y) f(x)g(y)e((Rx)\cdot y)|,
 \end{split}
$$
where $R$ runs over all linear maps, $e(t)=\exp(2\pi i t/3)$ and $f,g$ are complex of modulus at most one. For each fixed $z$ two applications of Cauchy–Schwarz in $x,u$ give the box bound, and then Jensen and $y=p_z u$, $y'=p_z u'$ give
$$
                    |\Lambda(B,C)|^4\le\langle F_B,TF_C\rangle
                                           \le\|TF_B\|_2,           \tag{1}
$$
where $T$ is the [self-adjoint swap average](ternary-spectrum.md) and $C$ is also real bounded by one. See the [two-swap calculation](two-swap-paths.md).

Let $\Pi$ project onto invariance under simultaneous translations of the two rows and simultaneous translations of the two columns, with the two translations independent. We shall use
$$
                    \sigma(B)\to0\ \Longrightarrow\
                               \|\Pi F_B\|_2\to0 .                  \tag{2}
$$
This is the detection argument in [conditional affine return](affine-limits.md), section “Detection on the translation invariants”. For clarity, in this part no slope or spectral hypothesis is needed. Identify the additive space with a finite field and use dual coordinates for the pairing, or take the dot product throughout. One has $\|\Pi F_B\|_2^2=\mathbb E_d\sum_h c(d,h)^2$ for the nonnegative positive definite function
$$
       c(d,h)=\mathbb E_x\left|\mathbb E_y B(x,y)B(x+d,y)e(-h\cdot y)\right|^2 .
$$
Here $\sum_h c(d,h)\le1$ and $\mathbb E_d c(d,Rd)\le\sigma(B)$. A failure of (2) gives a positive level set of size comparable to $N$ and additive energy $\gg N^3$. Balog–Szemerédi–Gowers and the fixed-exponent Freiman theorem yield $\gg N$ of its points on a translate of a linear graph. Positive definiteness removes the translation, contradicting the last estimate, as detailed in the cited proof.

## Freezing the approximations

Use a chain of random nested restrictions, indexed by $t=0,1,\ldots$, with $k_0=k$ and
$$
                    k_{t+1}=\lfloor\sqrt{\log k_t}\rfloor .
$$
Stop when necessary for small dimensions. For every fixed $t$ all stages up to $t$ exist for large enough initial $k$ and $k_t\to\infty$. The number of stages eventually used will increase slowly. All assertions about dimensions in a limit with $t$ fixed concern this initial sequence.

For a board at stage $t$ and a positive integer $b$, take the maximum energy $\|\mathbb E[A\mid\mathcal P]\|_2^2$ over partitions given by a row and a column label of at most $b$ values each and at most $b$ phase labels
$$
                   (Rx)\cdot y + f_0(x)+g_0(y)\quad\text{in }\mathbb F_3
$$
with arbitrary ternary functions $f_0,g_0$. These partitions restrict to partitions of the same kind at no increase in $b$. Choose maximizers deterministically on each board. Pass to a subsequence so that the expectations of the maxima have limits $E(t,b)$ for every fixed $t,b$. They are nondecreasing in both parameters. For $t$, freeze the earlier maximizing step function $W$ and restrict it. Its expected squared error on later boards is unchanged, and recomputing conditional means there can only decrease this error. The expected squared norm of $A$ is also unchanged.

Write $E_*=\sup_{t,b} E(t,b)$. Pick increasing finite stages $t_j$ and bounds $b_j$ such that
$$
                         E_*-E(t_j,b_j)\le 2^{-8j}.
$$
At $t_j$ take a maximizing partition with bound $b_j$ and **freeze** its step function $W_j$. We use its restriction to later stages without recomputing its values. Retain the restricted labels for all these stages. For every fixed $t\ge t_j$,
$$
 \limsup_{k\to\infty}\mathbb E\,\sigma(A-W_j)^2\le C_*2^{-8j},
 \qquad
 \limsup_{k\to\infty}\mathbb E\,\|W_i-W_j\|_2^2\le 4\cdot2^{-8j}
                         \quad(j\le i,\ t_i\le t),                 \tag{3}
$$
for an absolute $C_*$. In fact, for any refinement at $t$ of the restricted partition of $W_j$, of complexity bounded for these fixed parameters, the expected squared distance of its conditional mean from $W_j$ has limsup at most $2^{-8j}$ by the error identity. One can choose the refinement using the entire history up to $t$, since its energy is still bounded by the maximum on the current board. For the first bound, take a maximizing test for $\sigma$. Decompose the two complex multipliers into combinations of indicators with total absolute coefficients at most four each, using integrals of level sets of their real and imaginary parts. Some pair of indicators and the phase capture at least $\sigma/16$. Adjoin the indicators and the phase to the partition, and use Cauchy–Schwarz. For the second bound take the common refinement of the two partitions and apply the error identity to each. In particular these bounds do not involve the alphabet sizes of the step functions.


## Small active sets

For any fixed real function $B$ of modulus at most one on a board write $\Pi_K$ for averaging simultaneous translations as in $\Pi$, but allowing shifts only in a subset $K$ of the positions. For a random restriction $B'$ to the positions $K$, with $K$ fixed, one has
$$
          \|\Pi F_B\|_2^2\le\|\Pi_K F_B\|_2^2
                     \le\mathbb E\|\Pi F_{B'}\|_2^2 .               \tag{4}
$$
The first inequality is by inclusion. To prove the second, fix the two outside row words and two outside column words in the middle expression. Average over the remaining positions. Writing $x'=x+d,y'=y+h$ on $K$, the integrand is a product over an additive cube with initial point $(x,y)$ and independent uniform steps
$$
                        (d,0),\qquad (0,h),\qquad (v,w)
$$
on the restricted board. At each vertex the function is $B$ restricted by the corresponding outside row and column, the same outside values on both sides of the third direction. This expansion uses $\|\Pi_K F_B\|_2^2=\langle F_B,\Pi_K F_B\rangle$. By cube Cauchy–Schwarz its absolute average is at most the geometric mean of the eight averages obtained by using just one of these functions on the whole cube, counting repetitions. Indeed write the initial point as a uniform translate plus the sum of three independent uniform elements of the three step subgroups. Each step replaces its element by a fresh copy. The ordinary box Cauchy–Schwarz inequality in the three pairs of copies gives the bound for a fixed translate, and Hölder averages the translate. Each resulting cube average is $\|\Pi F_{B'}\|_2^2$ for the corresponding restriction. Use the arithmetic mean and then average the outside words. Each of the four outside pairs is uniform, giving (4).

Take $B=A-W_j$, frozen from $t_j$ onwards. For each fixed partition index $j$ and each fixed stage $t\ge t_j$, pass to a common subsequence so that the mean energy $\|\Pi F_B\|_2^2$ at $t$ has a limit. These limits increase in $t$ by (4) and are bounded by one. For each fixed $h\ge1$ it follows that
$$
    \lim_{t\to\infty}\limsup_{k\to\infty}
       \mathbb E\sum_{1\le |S|\le h}\|(F_{A-W_j})_S\|_2^2=0,        \tag{5}
$$
where $S$ denotes the active set of a Fourier term, defined by its two total frequencies as in [the spectral estimate](ternary-spectrum.md). Indeed $\Pi_K$ retains exactly the terms with $S\cap K=\varnothing$. For a uniform subset $K$ of size $k_{t+1}$ this happens with probability at least $1-hk_{t+1}/k_t$ for $|S|\le h$. Subtract the first term of (4) from the last and use convergence of the limiting energies.

## Which bilinear phases can match?

Write $P_a$ for diagonal multiplication by a sign word. For a matrix $R$ let
$$
                     d(R)=\min_{D\ {\rm diagonal}}\operatorname{rank}(R-D).
$$
When passing to a restriction, the bilinear matrix becomes a principal submatrix, so $d$ cannot increase. Consider any fixed linear combination $R$ of the matrices from a finite number of the frozen partitions, from a stage when all have been chosen. Pad the lists by zero matrices as necessary. For every fixed integer $b\ge0$ and $\tau>0$ the probability of the following event has iterated limit zero (first limsup in $k$, then limit in $t$).

* The board at $t$ is good and $d(R)>6b$.
* For some matrix $M$ on this board,
$$
            \Pr_z(\operatorname{rank}(R^*P_{a_z}-P_{a_z}M)
                                    \le b)\ge\tau .                \tag{6}
$$

To see this take a witnessing set of signs, and fix one $a_0$ in it. For each sign $a$ of the set, multiplying the defect on the left by $P_a$ and comparing with $a_0$ gives
$$
              \operatorname{rank}(R^*P_{aa_0}-P_{aa_0}R^*)\le2b .
$$
Here $*$ is transpose. The law of $aa_0$ on this event still has the pattern bound (1) of [the spectral estimate](ternary-spectrum.md) with constant $C/\tau$. With probability tending to one a uniform subset $K$ of $k_{t+1}$ positions realizes **all** its sign patterns under this law.

Here are the details of this last assertion. For any event of probability $q>0$ under a law with the indicated pattern bound, the conditional entropy on any $s$ positions is at least $\eta s-\log(C/(\tau q))$, by the maximal atom bound. Pick $\rho>0$ sufficiently small that binary entropy at $\rho$ is below $\eta/2$. By subadditivity at most $2\log(C/(\tau q))/\eta$ positions have one conditional sign probability below $\rho$. Enlarge $C$ to at least one. Expose a uniform sample of positions in order without replacement. As long as each of the $2^i$ prefix patterns has probability at least $\rho^i$, at most $O_\tau(2^i(i+1))$ positions could prevent the same assertion at the next step. The sum of failure probabilities tends to zero since $k_{t+1}=\lfloor\sqrt{\log k_t}\rfloor$.

On such a $K$, take any disjoint row and column sets there and choose opposite signs on them. The commutator estimate bounds the rank of the corresponding submatrix of $R^*$ by $2b$. The [diagonal completion observation](ternary-spectrum.md) gives $d(R|_K)\le6b$. Thus the event under consideration forces a drop of the indicator of $d(R)>6b$ in the next restriction with probability $1-o(1)$ for fixed $t$. This indicator is nonincreasing under every restriction. Pass to a common subsequence on which the expectations of these indicators converge for all the countably many choices of matrices, stages and bounds. Their consecutive limiting differences tend to zero in $t$, proving the claim.


## Selection of good boards

Choose a sequence of good boards with $N\to\infty$ such that

1. the functions $W_j$ are defined for each fixed $j$ eventually, and for all sufficiently large fixed $j$,
$$
       \limsup_N \sigma(A-W_j)\le 2^{-j},\qquad
       \limsup_N \|W_{j+1}-W_j\|_2\le 2^{-j},
$$
2. the sum in (5) tends to zero for each fixed $j,h$,
3. for every fixed combination $R$ as above with $d(R)\to\infty$, and fixed $b$, the supremum of the probability in (6) over $M$ tends to zero.

Indeed, for a finite initial segment of the countably many conditions in (5) and (6) (use rational $\tau>0$), choose $t$ sufficiently large and then $k$ sufficiently large. We may make the probability of any exceptional event in that segment as small as desired. For (5) use Markov with a tolerance tending to zero. For (6) the exceptional event includes $d(R)>6b$. For the two bounds in item 1 use (3) and a union bound from a sufficiently large fixed starting $j_0$ up to the segment length. The sum of limiting upper bounds on these failure probabilities is at most $(C_*+4)\sum_{j\ge j_0}2^{-6j}<\beta/2$. This leaves a good board. Increase the segment length, requiring that the final dimensions tend to infinity. Pass to a subsequence so that each $d(R)$ has a limit in $\mathbb N\cup\{\infty\}$.

These choices imply
$$
                          \lim_{j\to\infty}\limsup_N
                                \Lambda(W_j,W_j)=0 .               \tag{7}
$$
In (1) take $B=A-W_j$. The norm $\|TF_B\|_2$ on the empty active set is bounded by $\|\Pi F_B\|_2$, which tends to zero in the indicated double limit by (2) and item 1 (otherwise take a diagonal sequence). The terms with $1\le |S|\le h$ have vanishing total squared norm for each fixed $j,h$ by item 2. On $|S|>h$ the operator norm is at most $C_1 e^{-c_1h}$ by the spectral bound and orthogonality of the active sets. Let $h$ increase. Replace the two factors in $\Lambda(A,A)$ one at a time using (1) and symmetry. This proves (7).

## Keeping just the diagonal phases

For each fixed $j$ take the list of all matrices in the first $j$ frozen partitions. The set $J_j$ of coefficient vectors of combinations $R$ with bounded $d(R)$ is a subspace by subadditivity. For each such combination choose a decomposition
$$
                            R=D_R+U_R
$$
with $D_R$ diagonal and $U_R$ of bounded rank along the sequence. Use consistent choices for a vector when it is padded with zeros at later stages.

Form a nested partition $\mathcal Q_j$ of the current board. Record all row and column labels in the first $j$ partitions, including separately the row and column offsets in their phase labels. For each vector in $J_j$ record the phase $(D_R x)\cdot y$ and enough row and column linear forms to recover $(U_R x)\cdot y$, by a rank decomposition. This uses bounded complexity for fixed $j$. Denote conditional expectation on $\mathcal Q_j$ by $Q_j$.

For every fixed $j$,
$$
                   \Lambda(W_j,W_j)-\Lambda(Q_j W_j,Q_j W_j)
                                      \ \longrightarrow\ 0 .       \tag{8}
$$
To prove it expand $W_j$ by Fourier inversion in its finite list of phase labels for each choice of row and column labels. One may define the function arbitrarily in $[0,1]$ on unused combinations. The result is a bounded number of terms $f(x)g(y)e((Rx)\cdot y)$ with bounded multipliers, including the offsets in the multipliers. Keep only the terms with coefficient vector in $J_j$, and call their sum $W_j^0$. This is $\mathcal Q_j$-measurable.

Each discarded term has projection of norm $o(1)$ onto $\mathcal Q_j$. Indeed, expand a test on the finitely many labels of $\mathcal Q_j$ in the same way. All new bilinear matrices are diagonal, so the resulting rank is at least $d(R)\to\infty$. The cut norm of a bilinear phase of rank $r$ is at most $3^{-r/2}$ by orthogonality and Cauchy–Schwarz. This gives $o(1)$ uniformly against bounded tests on the partition, hence in $L^1$ for the projection and then in $L^2$ by boundedness.

A discarded term on the first cross also has vanishing contribution against any term of the expansion on the second cross. The combined bilinear part in $(x,u)$ has matrix $R^*P_{a_z}+P_{a_z}M$ when the second term uses $M$. The intercepts contribute separate multipliers, as do the marking indicators. The rank tends to infinity in probability by item 3 applied with $-M$. The same cut estimate applies for each $z$. Interchanging the two endpoints handles a discarded second term. Thus replacing both functions by $W_j^0$ changes the count by $o(1)$. Since $Q_j W_j-W_j^0$ tends to zero in $L^2$ and both are bounded for fixed $j$, the uniform crossed marginals give (8).

Put $P_j=Q_j A$. We have
$$
                    \lim_{j\to\infty}\limsup_N
                               \|P_j-Q_j W_j\|_2=0 .              \tag{9}
$$
Indeed, for fixed $j$ every bounded test on $\mathcal Q_j$ expands into a bounded number (depending on $j$) of the tests in $\sigma$, with uniformly bounded coefficients. Thus
$\lim_{i\to\infty}\limsup_N\|Q_j(A-W_i)\|_2=0$
by item 1 and boundedness. Also for every fixed $i\ge j\ge j_0$ the limsup of $\|W_i-W_j\|_2$ is at most $2^{1-j}$ by telescoping. Project and then take $i$ to infinity. This order of limits avoids multiplying the approximation error for stage $j$ by its own complexity. Combining (7)–(9) gives
$$
                     \lim_{j\to\infty}\limsup_N
                                \Lambda(P_j,P_j)=0 .             \tag{10}
$$

## Returning to both marks

For completeness we specify how to apply the [metric return theorem](../team/810/orquestador/retorno_metrico.md). Take a subsequence on which the energies $\|P_j\|_2^2$ have limits for each $j$. These limits increase to a number at most one. Choose a slowly increasing $i=i(N)$ so $W=P_i$ has energy tending to this number and $\Lambda(W,W)\to0$ by (10). For each fixed $j$, nesting gives
$$
                         \|W-P_j\|_2^2=\|W\|_2^2-\|P_j\|_2^2
$$
eventually. In particular its limit can be made arbitrarily small by choosing $j$ large.

Let $d_0=\delta/(4L)$ be the lower bound on the marked row density in each listed graph, and $C_0=4/\delta$ so that $\Pr_z(x\in D_z,\ p_zx=y)\le C_0/N$. Choose $\kappa>0$ with $2\kappa C_0\le d_0/2$. Discard the listed marks at which $P_j<2\kappa$. This costs at most $2\kappa C_0$ in the normalized list average, since the total board mass of $A$ there is at most $2\kappa$. Retain the remaining marks. Choose $j$ large enough that
$$
          U=\{P_j\ge2\kappa,\ W<\kappa\}
                \quad\text{has density at most}\quad
                               (d_0/2)^2/(10^5 C_0)
$$
eventually, by the energy estimate. Use the row classes of $\mathcal Q_j$ and as metric label the tuple of its diagonal phases with the discrete metric. Take radius $1/2$. For a retained mark, changing its row within the class and keeping this tuple fixes the entire atom. Thus the value of $W$ at the new cell is at least $\kappa$ outside $U$.

Give each retained endpoint $x$ a type recording for each diagonal matrix $D$ in the tuple the value $(Dx)\cdot p_z x$ and the correction $(Dx)\cdot b_z$. For equal types the two crossed values agree, since
$$
        (Dx)\cdot p_z u-(Du)\cdot p_z x
                           =(Dx)\cdot b_z-(Du)\cdot b_z .
$$
Here $D$ and $P_{a_z}$ are diagonal. The distances from the two crosses to their respective marks are therefore equal. The finite metric space is compact and doubling, the number of types is bounded for this $j$, and the retained mass is at least $d_0/2$. The metric return theorem gives $\liminf_N\Lambda(W,W)>0$, contradicting the choice of $W$. This proves the theorem.

