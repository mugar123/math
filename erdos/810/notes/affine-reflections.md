# Arbitrary selections on a family of affine reflections

28 December 2026. A restricted counting result for problem 810. The number of ordered pairs here is on the scale of the cube of the full order, even when the space of translations at each slope is small.

Keep the notation $p,E,K,H,\bar x$ of [the rotation estimate](rotation-box.md), with $p$ fixed and $k=|E|\to\infty$. Let $W$ be any finite-dimensional space over $K$, including the zero space. Label both axes by $K\oplus W$ and set $n=k^2|W|$. Consider all maps
$$
          p_z(X,u)=(-\lambda\bar X+c,\lambda u+d),
   \qquad z=(\lambda,c,d),\quad
   \lambda\in H,\quad c=\lambda\bar c,\quad d\in W.              \tag{1}
$$
There are $(k+1)k|W|\asymp n$ maps, since for each $\lambda$ the possible $c$ form a line over $E$. Use arbitrary subsets $D_z$ of their row sets as marks, with the marked cells of the maps disjoint. A map can be left unused. Write $A$ for the indicator of the marked cells.

**Proposition.** If $\mathbb E A\ge\delta>0$ then the number of ordered pairs of distinct marks on the same map with both crossed cells marked, divided by $mn^2$ for $m=(k+1)k|W|$ maps, has positive lower limit. In the proof we include coincident pairs, which contribute at most $1/n$ after normalization. In particular every rainbow selection on these maps has size $o(n^2)$.

## The average of two swaps

The map $r_{\lambda,c}(X)=-\lambda\bar X+c$ is an involution. The swap of a cell $(x,y)=((X,u),(Y,v))$ is
$$
 R_z(x,y)=(p_z^{-1}y,p_zx)
       =\big((r_{\lambda,c}(Y),(v-d)/\lambda),
             (r_{\lambda,c}(X),\lambda u+d)\big).
$$
Let $T$ average its simultaneous action on two cells by pullback. Put $V=K\oplus W\oplus W$ with action
$$
                  \rho(\mu)(X,u,v)=(\mu X,\mu^{-1}u,\mu v).
$$
The group $G=V\rtimes H$ acts on cells by this rotation on the indicated coordinates, with the same rotation $\mu$ on $Y$, and translations $(t,e_1,e_2)$ adding $t$ to both $X,Y$ and $e_1,e_2$ to $u,v$ respectively. Let $\Pi_G$ be the uniform average of its simultaneous action on two cells.

For independent uniform $z_i,z_j$, $R_{z_i}R_{z_j}$ has rotation $\mu=\lambda_i/\lambda_j$. Conditional on distinct slopes its translation is uniform for each choice of those slopes. The translation on the two $K$ entries is $c_i-\mu c_j$. The two summands range independently over distinct lines since the parameters of those lines are $\lambda_i$ and $\mu^2\lambda_j$. The translations on the $W$ entries are $(d_j-d_i)/\lambda_i$ and $d_i-\mu d_j$, also independent and uniform since $\mu\ne1$. Thus
$$
                         \|T^2-\Pi_G\|_{\rm op}\le 2/(k+1).
$$

For a real matrix $B$ of modulus at most one, lift to $V^2$ by
$$
      B^*(s,t)=B(\alpha s,\beta t),\qquad
          \alpha(X,u,v)=(X,u),\quad\beta(Y,u,v)=(Y,v).
$$
Pullback by this lift preserves uniform averages and intertwines the indicated actions. For $F_B$ the rectangle product on the pair of cells and $\eta_G$ as in the rotation estimate, we obtain
$$
       \|TF_B\|_2^2=\|\Pi_G F_B\|_2^2+O(1/k)
                              =\eta_G(B^*)^8+O(1/k).
$$
In particular, writing $x,x'$ for independent uniform rows, [the box inequality for the swaps](two-swap-paths.md) gives
$$
         \big|\mathbb E_{z,x,x'}1_{D_z}(x)1_{D_z}(x')
                   B(x,p_zx')C(x',p_zx)\big|^4\le\|TF_B\|_2     \tag{2}
$$
for arbitrary real $|C|\le1$.

## Descending the phases

We claim that if $\eta_G(B^*)$ stays bounded below, then along a subsequence $B$ has cut norm bounded below after multiplication by one of the phases
$$
       \phi(x,y)= e(D(x,y))\,h_0(X-Y),                            \tag{3}
$$
where $D$ is a prime-field bilinear form invariant under the displayed rotation on cells and $h_0$ is an eigenphase for multiplication by $H$ on $K$, with value one at zero. The cut norm uses complex separated multipliers bounded by one.

Indeed [the rotation estimate](rotation-box.md) gives correlation with $f(s)g(t)h(s-t)e(B_1(s,t))$ for invariant $B_1$ and eigenphase $h$. The lift ignores the subspaces $U=\ker\alpha$ on the first input and $U'=\ker\beta$ on the second. In particular the $L^2$ norm of the average of this phase under $s\mapsto s+a$, $a\in U$, stays bounded below. Squaring that norm and changing variables to $z=s-t$ bounds its square by
$$
                   \mathbb E_{a\in U}
                        |\mathbb E_z h(z+a)\overline{h(z)}
                                              e(-B_1(a,z))| .
$$
Here $g$ cancels and the other factors depend only on $a,s$. By [the twisted shift estimate](affine-rank.md) the restriction of $B_1-B_1^\top$ to $U\times U$ has bounded rank. It is invariant and thus zero for all sufficiently large indices, since every nonzero vector of $U^*$ has an $H$-orbit of size $k+1$. The argument on $U'$ is identical with the inputs interchanged and $h(z)$ replaced by $h(-z)$.

We can now choose $B_2$ with the same alternating part as $B_1$ and
$$
                 B_2(U,V)=0,\qquad B_2(V,U')=0 .
$$
In the decomposition $V=K\oplus U'\oplus U$, put the prescribed alternating part on the blocks $U'\times K,\ K\times U,\ U'\times U$, leave their transposes zero and lift the alternating part on $K\times K$ by a triangular matrix. Average over $H$ to make $B_2$ invariant. The symmetric difference $S=B_1-B_2$ has an invariant quadratic refinement. Start with the one in [the rank estimates](affine-rank.md) and take the product of its rotations to a power inverse to $|H|$ modulo $p$ for odd $p$, or modulo four for $p=2$. This gives the required identity and invariance. Absorb the refinement into $f,g,h$ as in the rotation estimate. The new $h$ is still an eigenphase. Now $B_2(s,t)=D(\alpha s,\beta t)$ for an invariant form $D$.

Average $h$ over translates by $U$, then over $U'$. Each step preserves the eigenfunction identity in $L^2$ up to $o(1)$, since the subspace is invariant. For clarity set $h(0)=0$ first, at negligible cost, so the identities are exact for the bounded functions we average. Each discarded part contributes $o(1)$ to the correlation. For the first step, write $b$ for the part with zero average on every coset of $U$. The same shift argument with $B_2$ in place of $B_1$ bounds the squared correlation by
$$
          \mathbb E_{a\in U}|\mathbb E_z b(z+a)\overline{b(z)}|
          \le\left(\sum_{\xi\in U^*}
                    \left(\sum_{\gamma|_U=\xi}|\widehat b(\gamma)|^2
                         \right)^2\right)^{1/2}.
$$
The summand for $\xi=0$ vanishes. The inner sums are constant on the orbits of size $k+1$ for nonzero $\xi$, by the eigenfunction identity. Their total is bounded, so the displayed expression tends to zero. Use $U'$ and the second input for the next step.

Only a bounded eigenfunction on the first coordinate $X-Y$ remains. Average $f$ and $g$ along the unused coordinates to get bounded separated multipliers. On the nonzero orbits express the bounded eigenfunction as the average of two eigenphases by choosing two unit values on each representative. The diagonal $X=Y$ has measure $1/k^2$ on the board. This proves the claim about (3).

## Returning to both crossed cells

We use [the metric return theorem, section on detection by phases](../team/810/orquestador/retorno_metrico.md). For specificity, each phase (3) will be recorded **together** with one companion. In the energy increment in that section record the two phases whenever the first gives a failed test. The lower bounds for the increments are preserved by this further refinement, and both intervals can be given the specified decreasing margins, using one index per interval partition. Thus it suffices to show that the two distances there differ by at most $\epsilon$ for lists closed under the companion operation. The metric is the maximum of angular distances over the list. The detection hypothesis follows from (2) and the claim just proved. The pointwise dispersion bound on marks there holds with constant one since all marked cells are distinct and the number of maps is at least $n$.

Let $S=R_{1,0,0}$ and define $\phi^\#=\phi\circ S$. This is a phase (3). The form remains bilinear and invariant because $S$ exchanges the two inputs by linear bijections and intertwines a rotation with its inverse. The argument $X-Y$ is conjugated and $h_0(\bar t)$ is an eigenphase with the conjugate character. This operation is involutive. Now $R_z$ acts as $S$ followed by rotation $\lambda$ and then translation in $G$. On $X\ne Y$,
$$
            \phi(R_z(x,y))=\phi^\#(x,y)e\big(L_z(x)+M_z(y)\big)
                                      \,\zeta_z ,                 \tag{4}
$$
where $L_z,M_z$ are prime-field linear forms and $|\zeta_z|=1$, all allowed to depend on the phase. This follows by expanding the bilinear form at the translation, and by the character identity at $\lambda\overline{X-Y}$.

Discard marks with $X=Y$. This discards at most $n/k$ marks per map and leaves mass at least $\delta k/(k+1)-1/k$ over uniform pairs of a map and a row. Indeed, the fraction of all rows giving $X=Y$ is $1/k$ since $X+\lambda\bar X=c$ has $k$ solutions. This follows from the trace map of the quadratic extension after rescaling by any nonzero point of the line $c=\lambda\bar c$. Crosses with $X=Y$ have measure at most $2/k^2$ in the two orientations before restricting the pair, so they may be excluded in checking the distance condition. For each fixed list closed under $\#$ and any tolerance $\epsilon>0$, record at a marked endpoint $(x,p_zx)$ its phase values to angular precision $\epsilon/2$ in bins of diameter at most $\epsilon/2$, and the exact values $M_z(p_z x)$ for all phases. There are boundedly many types since $p$ is fixed.

Let $C_1=(x,p_zx)$, $C_2=(x',p_zx')$ and $B'=(x,p_z x')$. Then $R_z C_1=C_1$. For equal types formula (4) gives
$$
                \frac{\phi(R_z B')}{\phi(C_1)}
                           =\frac{\phi^\#(B')}{\phi^\#(C_1)} .
$$
Changing $C_1$ to $C_2$ on the right costs at most $\epsilon/2$ in angle. Taking maxima over the list gives the required comparison of the two distances. The retained mass is bounded below independently of the list and of the tolerance, since only the diagonal was removed. The metric return theorem proves the proposition.

