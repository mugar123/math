# Signed rotations, fixed coordinates and an exponential enlargement

27 December 2026. Working note for problem 810.

## A geometric attempt

Take two lists of vectors $(x_a)_{a=1}^n,(y_b)_{b=1}^n$ in $\mathbb R^D$. We tried to match the first list to the second by orthogonal transformations $U_i$ with
$$
                  U_i+U_i^\top =2\Pi_i ,
$$
where $\Pi_i$ projects onto some coordinate set $F_i$. A concrete choice is to fix the indicated coordinates and to rotate the remaining coordinate pairs through right angles. For a bijection $p_i$ with $y_{p_i a}=U_i x_a$, the matrix of scalar products $B(a,b)=\langle x_a,y_b\rangle$ satisfies
$$
 B(a,p_i a')+B(a',p_i a)=2\langle \Pi_i x_a,x_{a'}\rangle .
$$
If the projections $\Pi_i x_a$ have common squared norm $h>0$ and are distinct, the sum is strictly less than $2h$ for $a\ne a'$, whereas $B(a,p_i a)=h$. Thus the threshold $B\ge h$ would allow this matching. For this last conclusion the identities and conditions need only hold on the matched rows.

One idea for sparse input vectors is to encode incidences with $q^2$ points. The graphs of the $q^2$ affine functions $f(u)=au+b$ over a field of odd order $q$ form the first supports, and graphs of $u^2+cu+d$ the second. The involution
$$
          (u,v)\mapsto (u,u^2+tu+s-v)
$$
takes the first family to the second and fixes the points $2v=u^2+tu+s$. For each $(t,s)$ exactly $\binom q2$ lines have two fixed points, and the pair identifies the line. The matching of supports, however, has $(c,d)=(t-a,s-b)$. Any colouring by $(t,s)$ on any subsets of these pairs is a subtable of the additive group table. [Solymosi's Theorem 5](https://arxiv.org/abs/1309.0133) excludes positive density for that colouring. Choosing signs on incidences to make the nonfixed coordinate swaps skew cannot rescue these particular supports and maps.

## A condition independent of the two lists being equal

Assume the maps between lists are defined on *all* rows, but allow a marked subset of each matching, with the distribution, multiplicity hypothesis and $R_i$ from [the entropy bound](swap-entropy.md). Suppose the marked fraction is at least $\gamma_0>0$ on average, with $B(a,p_i a)\ge h$ on marked rows. For $f=\operatorname{clip}_{[-1,1]}(B/h)$ we have
$$
  \gamma\ge\gamma_0,\qquad
  \mathbb E_i\|f+f\circ R_i\|_2^2
  \le \frac4{h^2}\mathbb E_i\operatorname{tr}(\Pi_i Q\Pi_i Q),
  \qquad Q=\frac1n\sum_a x_a x_a^\top .
$$
Indeed, clipping is odd and $1$-Lipschitz. Averaging the square of the scalar product over $a,a'$ gives the trace. The mean square version of the entropy bound yields
$$
       h^2 \le O_{C,\gamma_0}\big((\log n)^4\big)
           \,\mathbb E_i\operatorname{tr}(\Pi_i Q\Pi_i Q).
$$
For orthogonal columns of signs, $Q=I$. If every $|F_i|=h$ then $h=O_{C,\gamma_0}((\log n)^4)$. If, in addition, the permutations are affine bijections of $d$-bit strings with $n=2^d$, then $h=O_{C,\gamma_0}((\log n)^2)$. After identifying the two label sets the swap group has size at most $2(2^{d^2+d})^2$, so the smaller entropy budget applies.

This does not exclude small fixed-coordinate sets, or general actions available only on a fraction of each list. The argument for a [symmetric relation](dual-neighbours.md) imposed a common ambient family. This one permits the two lists to differ.

## Why giving each pair a sign bit costs too much

There is a cheap construction in *number of bits*, but an expensive one in number of labels. It also tests how close to a perfect sign change one can get without any input table.

Let $n\ge2$ be even. Start from any disjoint permutations $p_i$ of $[n]$. Replace each row and each column by $K=2^n$ copies, indexed by binary strings with coordinates in $[n]$. Use the sign matrix
$$
              f((x,s),(y,t))=(-1)^{s_y+t_x}.
$$
Partition the edges of the complete graph on $[n]$ into $n-1$ perfect matchings. For example, identify its vertices with $\infty$ and the residues modulo $n-1$. The matching labelled $a$ pairs $\infty$ with $a$ and $a+b$ with $a-b$ for $1\le b\le(n-2)/2$. Write $\lambda(x,x')$ for the matching of this pair. For every $v\in\{0,1\}^{n-1}$ take a matrix of bits
$$
      D^v_{xx}=0,\qquad
      D^v_{xx'}=1_{\{x>x'\}}+v_{\lambda(x,x')} \pmod 2\quad(x\ne x').
$$
For every $i,v$ define a lifted permutation taking $(x,s)$ to $(p_i x,t)$ by
$$
                   t_{x'}=s_{p_i x'}+D^v_{xx'} \pmod 2.
$$
They are bijective, and their graphs are disjoint since every row of $D^v$ determines $v$. Each graph has sign $+1$. The two crossed scores from input rows $(x,s)$ and $(x',s')$ multiply to $(-1)^{D^v_{xx'}+D^v_{x'x}}$, hence to $-1$ exactly when $x\ne x'$.

Taking $n$ disjoint base permutations gives $nK/2$ permutations on $N=nK$ points. Each is perfectly marked and has mean absolute sign error $2/n=\Theta(1/\log N)$. The pairs with $x=x'$ cannot be dropped. For a fixed lifted permutation, all rows with the same $x$ and same bit $s_{p_i x}$ have both crossed scores $+1$. Its largest compatible submatching in the positive support has only $2n$ edges. In fact one may choose one row for each of the $2n$ choices of $x$ and the indicated bit.

The full family covers the entire positive support. The construction gives neither a rainbow example of fixed density nor small enough sign error to contradict the entropy bound. It shows why one cannot assert a constant error for arbitrary bounded matrices in the entropy problem.
