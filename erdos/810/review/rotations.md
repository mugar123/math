# Independent review of rotations and affine reflections

28 December 2026. Internal AI reviewer `/root/review_rotations`, without the authors' conversation history.

**Verdict.** I accept the [rotation lemma](../notes/rotation-box.md) and the [revised reflection proposition](../notes/affine-reflections.md). I found no remaining objection. The prime is fixed and $k$ tends to infinity. The first result allows arbitrary nonzero $K$-dimension and independently chosen signs of the rotation exponents. The second allows $W=0$ or unrestricted finite dimension, the specified full family of maps, arbitrary deletions and disjoint marked cells. Its count is on the scale $mn^2\sim n^3$ for board side $n$. There is no reduction of [Erdős 810](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean) for general graphs to this family. This review covers only those two results and the finite checks below.

## Rotation lemma

Expanding the three-variable box average leaves one uniform relative group element, giving the squared norm of the projected rectangle product. The translation projection dominates this norm by inclusion of the invariant spaces. I checked [Ziegler v2, Theorem 1.1 and (1.1)](https://arxiv.org/abs/2612.23315v2). After $t\mapsto-t$ it gives exactly the translation phases, including in characteristic two, with a bound depending only on the prime and threshold. Ziegler credits Astra for the first proof.

The limit argument uses an arbitrary sequence of witnesses as a single coordinate. Finite-coordinate continuous approximations, clipped to the bound, have a diagonal representative by summing their geometrically decreasing $L^2$ errors on nested ultrafilter sets. This also applies to conditional expectations. Trigonometric polynomials in phase coordinates approximate in $L^8$ since the phase families are groups. The $L^8$ bound on the seminorm makes passage from individual phases to the projected function valid. Pullback by the difference map is isometric on each finite board and hence on the limit classes. A nonzero limiting correlation supplies witnesses along an ordinary subsequence.

The [twisted shift bound](../notes/affine-rank.md) applies with $-D$ and normalized $L^2$ norm at most one. The scalar commutators distinguish $p^t$ orthogonal operators on each nonzero eigenspace, giving the claimed exponent. The dense set of rotations of bounded defect has bounded diameter in its generated subgroup by disjoint translates along a geodesic. For the graph argument, submodularity gives a largest minimizer and its distance to the initial graph is at most twice the mean displacement. A kernel or image annihilator of dimension $d>0$ would require $p^d-1\ge |H_0|$, impossible for bounded $d$. The same argument forces $A_0+A_0^\top=0$ and, in characteristic two, the vanishing of the invariant diagonal functional. The prime-field span of $H_0$ eventually fills $K$ by the subfield bounds. Both sides of the intertwining identity are linear in $\mu,\bar\mu$, so invariance extends. Triangular lifting and the fourth-root refinement handle characteristic two without dividing by two.

For the difference kernel, Parseval bounds the number of large coefficients over each rotation. Alignment gives a dense set of pairs with only $O(k)$ products $s^{-1}t$. I checked [Tao v3, Theorem 5.4(ii) to (iv) and Definition 3.8](https://arxiv.org/abs/math/0601431v3) with $A=S^{-1}, B=S$ and counting measure. The resulting right translate $Py=y(y^{-1}Py)$ gives a left translate. A nonzero translation in $P^4$ produces $\gg k$ distinct conjugates in $P^6$ and, by distinct rotation coordinates, $\gg k^2$ elements in $P^7$. Thus the commutators vanish for large $k$. The common fixed point gives $\xi=w-\rho(\mu)^*v$, the sign required for the two modulations. Character orthogonality then forces a large eigenprojection. Its bounded values split into two unit phases on the free nonzero orbits. This proves the claimed contradiction after projecting the difference factor.

## Reflections and resolved objections

I compared the three changed paragraphs with the [archived input](versions/affine-reflections-input.md). All four clarifications are correct.

* The denominator is $mn^2$. Coincident pairs cost at most $1/n$. Two distinct rows on one map have distinct columns, so a counted pair gives a repeated colour on a four-cycle.
* Recording the companion can increase the energy gain. The required lower bound survives refinement. Assigning separate indices to the two partitions preserves the summable boundary budget in [metric return, detection by phases](../team/810/orquestador/retorno_metrico.md).
* That criterion requires a discrepancy at most $\epsilon$. For equal types the $M_z$ terms cancel exactly in the ratio. Replacing the first diagonal phase by the second costs at most $\epsilon/2$. Taking maxima works because the companion operation permutes the list.
* An individual map could mark only its diagonal. The fraction $1/k$ refers to all rows, by surjectivity of the quadratic trace even in characteristic two. The retained mass is at least $\delta k/(k+1)-1/k$, uniformly in the list and tolerance. Each crossed cell is uniform before restriction, so the two diagonal exceptions cost at most $2/k^2$.

For distinct slopes the two intercept lines differ and the two $W$ shifts have invertible coefficient matrix. Equal slopes cost at most $2/(k+1)$ in operator norm. Self-adjointness, the equivariant lift and the [two Cauchy–Schwarz steps](../notes/two-swap-paths.md) give detection on every subsequence. In the phase descent, a nonzero invariant alternating restriction on either unused coordinate would have rank at least $\log_p(k+2)$. The shift bound rules this out. Averaging the block lift preserves its two zero blocks. Taking the product of the rotated refinements to the stated inverse power is valid since $p\nmid |H|$. After setting $h(0)=0$, each discarded residual has squared $L^2$ norm at most one. Its Fourier masses on the restricted dual vanish at zero and are constant on orbits of size $k+1$, bounding the squared correlation by $(k+1)^{-1/2}$. Both residuals vanish identically when $W=0$. The remaining phases include the constant and their conjugates. Disjoint marks give pointwise dispersion $1/m\le1/n$.

## Exact finite checks

I reran the [author's script](../experiments/affine_extensions.py) and independently reconstructed its columns by enumerating the candidate second frequency before computing the product. The author's five fields have prime base. My [checker](rotations-check.py) also uses $k=4,8,9$. The [output](../outputs/rotations-review.txt) reproduced byte for byte with Python 3.12.14, standard library only.

```sh
python3 -B experiments/affine_extensions.py | cmp - outputs/affine-extensions.txt
python3 -B review/rotations-check.py > outputs/rotations-review.txt
python3 -B review/rotations-check.py | cmp - outputs/rotations-review.txt
```

The tests include 512 sign boards modulo row and column signs, 10,240 Fourier comparisons, graph minimization, both residuals, direct permutation compositions and crossed phase identities. They expose limits of stronger finite assertions.

* A nontrivial eigenphase on $\mathbb F_4$ with value one at zero has $\eta_G^8=17/32$. Invariance under modulation here is a limit assertion. At $k=8$ a subgroup of order three spans only $\mathbb F_4$ and admits extra invariant forms.
* At $k=8,W=0$, 3,072 matched ordered pairs have unequal distances within the allowed margin. With exact endpoint phases, dropping the companion or dropping the linear labels gives 3,456 or 9,216 failures respectively in the tested comparisons. These are local tests on full maps.
* Enumerating all 1,048,576 disjoint marked assignments at $k=2,W=0$ gives maximum rainbow size 12. The minima at sizes 13 through 16 are 4, 10, 18 and 28 ordered pairs. These computations do not establish an asymptotic estimate.

## Reviewed versions

SHA-256 relative to the project root.

```text
07415f3090d2433689851b232300508a27eeb21098bb0fe4adb1dd03be417272  notes/rotation-box.md
c95636901fabbee99d5a36c9e712da22620193d3e61723a183da108c9fd06343  review/versions/affine-reflections-input.md
00fda1683ea180a61f8a821938e690b57a2ddb5225bf19d7fc75e7f9d9736118  notes/affine-reflections.md
92c6572d5ffb653435f725170655680408f3d385c43421dfae958535caee2dfd  experiments/affine_extensions.py
b894932159c5fc4665ae339c0108bbb4624332af9aa50250f6c553a7bd34215e  outputs/affine-extensions.txt
87015c113822f056d01bafbfda25fc01b287bbc3c30e7be7e1a715bdd9904e7e  review/rotations-check.py
d5b85a1b69534149ec56ce8df9609f597e1dd2740ab6c8079caff06d8325c71d  outputs/rotations-review.txt
```
