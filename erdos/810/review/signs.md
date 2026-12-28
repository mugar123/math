# Independent review of signs, collisions and polynomial return

28 December 2026. Internal AI reviewer `/root/review_signs`. I received the notes without the research conversation or a suggested verdict.

**Verdict.** I accept the five notes at the hashes below. I checked the four revisions against the [saved inputs](versions/). No objections remain. This is a mathematical and computational review. I make no finding on priority or Lean verification.

[Erdős 810](https://erdosproblemaday.com/problem/810) asks for a fixed positive edge density at every sufficiently large order, with at most as many colours as vertices and every four-cycle rainbow, including cycles with chords. The partial permutation bound $\eta\ge c_\alpha/\log^2 n$ requires $m\ge\alpha n$ signed partial injections with disjoint graphs and exact opposition between distinct covered indices. The state bound $r\le N-cN/\log^2 N$ requires a permutation of the states for each index, exact opposition in every state, and permits arbitrary signs depending on both state and index. A general table may have two absent crosses. The bounds here still allow $r=\delta N$ for small fixed $\delta>0$. Neither the commutation assumptions nor a polynomial description of the mask follow from the graph question.

## Signed partial permutations

In [antisymmetry](../team/810/construccion/antisimetria_completa.md), right multiplication by the normalizing signed permutation preserves $AP_z^{\mathsf T}$ and original graph disjointness. Inverting each partial map and transposing the matrix together preserve (1) by multiplying by the product of the two signs. Three close good rows would occur together at least $0.7m$ times. At most $0.06\alpha n$ of these indices can hit the exceptional columns, forcing three signs to be pairwise opposite. The same separation holds for columns.

One can take $L=\lfloor\log n/\sqrt\epsilon\rfloor$ and $\delta=(L\epsilon+\log^2(n)/L)^{1/2}$. Signed preimages of the sampled lists align the two conditional copies, even with repetitions. Left cancellation of a prefix changes the input indices and signs together. Data processing applies to the prefix and code jointly. The possible second substitution has at most two preimages per intermediate row, giving $|E|\le3\delta n^2$. The dependent test reads the transposed graph through the independent suffix since the two signs square to one. Replacing $WB$ by $B$ costs at most $2(n/m)\mathbb E D(WB,B)+2\eta$, and the independent test permits the same bound with $V$. The diagonal weights give opposite limits for the two tests with arbitrary diagonal signs.

## Collision expansion

[Expansion](../team/810/construccion/expansion_por_choques.md) now requires a set of columns in (3). A list with repetitions would fail for $r=N=2$, identity maps, $A=1$, signs $(+,-)$ at both states and three copies of the first column. All later applications use sets.

For each pair and sign, (2) forbids both cross positions between distinct meetings. In both uses of Ruzsa–Szemerédi, after splitting conflicts and removing duplicate positions where needed, the auxiliary triangles are edge-disjoint and there are no other triangles. Equivalently their triples are linear and three on six vertices would produce an extra triangle. The $(6,3)$ theorem, as stated by [Gyárfás and Sárközy, p. 110](https://doi.org/10.1556/012.2023.01539), applies since the third part has $O(N)$ vertices for each fixed threshold. In the private-label argument, retaining the first occurrence of each column preserves a constant fraction in expectation by $1-(1-p)^N\ge(1-e^{-C})Np/C$ for $Np\le C$.

The first-arrival tree costs at most $b(|B_t|-1)$ columns. To bound the first collision one may drop the previous success event after conditioning on the past, then use the column sum bound for the unconditional reach probability $D^{a-1}/r$. The symmetric Jensen step uses only even powers. The two-state kernel need not be symmetric. The first application gives $\mathbb E d_z(1-2d_z)=o(1)$ as $r/N\to1$.

At distance four a common endpoint requires different two-step orders. The second label on the fifth transition occurs just once, by distinct fibres within one state and injectivity across adjacent states. This gives a private discrepancy. Even if $f$ is many-to-one, the fourth transition recovers the opposite start uniquely. The same unique label rules out a square when $|S|>4$. The fifth transition thus contributes at least $1/16-o(1)$ in (11). The powers of $4p_y^2$ first force $p_y\to1/2$ in mean absolute deviation. The terms with one fifth transition then give $3-o(1)$ at $t=32$, contradicting (6). In the remaining regime each close pair contributes at most one to the final reciprocal sum, leaving at least $N/4-o(N)$ usable states. Padding unused rows meets the previous theorem with $\alpha=1/5$.

## Double fibres and conjugate actions

In the separate [unsigned double-fibre argument](../team/810/construccion/fibras_dobles.md), row balance and the [bipartite local bound](../paper/rainbow.tex) give two-sided cut control by splitting a rectangle's complement into two rectangles. In a triple only a source contributes odd parity. Equal cyclic triples forbid the indicated directed cuts, so cut control forces alignment up to sign on large intersections. Both $|Y_z|$ and $|Z_y|$ equal $n/2$, giving the common denominators in (4). The revision specifies real matrices. With complex entries the unmodified formula for $Q$ would give zero on $(1,\mathrm i)$. The real Schatten estimate yields $Q(U_y)\le(1-d_y)/4+o(1)$ uniformly, forcing mean disagreement $o(1)$. Close pairs can cover only $n^2/20$ of the $n^2/2$ double fibres.

[Conjugate actions](../team/810/construccion/cajas_conjugadas.md) now assumes $r\to\infty$ in the density claims and $m\ge1$ for the cyclic example. For fixed $r=2$, identity maps and disjoint equal halves have density $1/2$ and commute. In general $\mu=\mathbb EF$ satisfies $\mu^2\le\mu/r+\Pr[T_h S_h\ne S_h T_h]$ by projection. Averaging disjointness over distinct rows gives $\mu\le1/2$. Fourier transposition exchanges the two indices. The vertical difference in the last observable removes $t$, and averaging its increment enforces the additive energy identity.

I checked [Yang's binary obstruction](https://github.com/HandsomeSteven666/math-physics/blob/e66a23bef8a6660cc1466bce8fd71a76259dc5da/erdos-810-rainbow-c4/stage-report-2026-12-25/additive-energy-obstruction/proof.md). The transversal condition forces both injections. Positive normalized energy would give a linear-sized affine agreement set, where the four-letter density Hales–Jewett line violates that condition. [Ziegler, Lemma 3.4(b) and Theorem 1.1](https://arxiv.org/abs/2612.23315v2) give the cited correlation bound and fixed-prime inverse statement. The [companion Theorem 1.1](https://arxiv.org/abs/2612.22494v1) assumes commuting actions.

## Polynomial return

[Polynomial recurrence](../team/810/construccion/recurrencia_polinomica.md) now fixes positive $\delta,C,\epsilon$ and defines the mask. Empty $D$ defeats any positive pair bound at $\delta=0$. The exclusion of approximable masks explicitly retains density, a linear palette, few violating pairs and one common group of rows. A sparse diagonal is approximated by zero, and a full Latin square has constant mask and many violations. A common row factor can be discretized within the stated margin by retaining one positive class. Mere correlation supplies no such approximation.

The [product Ramsey preparation](../team/810/construccion/recurrencia_diamantes.md) applies with fixed parameters. The reserved point and initial segments give nonempty disjoint increments. Induction makes the colour depend on the first participating block, then pigeonholing suffices. Any two distinct sample indices give independent uniforms before selection. The union bound uses this unconditional law. On the selected cube the two components of the colour control the two opposite anchors separately. Subtracting the opposite value leaves at most $2^{d+1}-2$ nonzero error terms. This gives $\delta n^2/(3M^{2b})$ ordered pairs for sufficiently large $n$. Each retained colour loses at most $2\tau n^2$ ordered pairs, allowing a different row group for each colour in the criterion for selected marks. For $\tau<c/4$ this leaves $\Omega(n^3)$ violating ordered pairs in total.

## Reproduction and attempts at falsification

Python 3.12.14, standard library. I inspected both author programs and reproduced all three outputs byte for byte. The author's cube program uses seed 8102808. The [independent program](signs-check.py) uses no sampling. [Its output](../outputs/signs-review.txt) records finite tests only.

```sh
python3 -B review/signs-check.py | cmp - outputs/signs-review.txt
cd team/810/construccion
python3 -B verifica_expansion.py | cmp - verifica_expansion.txt
python3 -B verifica_fases_cubos.py | cmp - verifica_fases_cubos.txt
```

* I fixed the first state and first index signs to positive, restoring their $2^{N+r-1}$ choices for complete systems. I propagated truth tables along a graph of entries of $A$, allowing one free bit per component. With $q_0$ fixed to identity, order four gives 4,485 compatible families and 29,491,200 sign assignments in total. For odd $N$ and $r\ge3$, multiplying all three pair equations on a triple over all states cancels every sign and would require $(-1)^{3N}=1$.
* Of 197,120 three-step path samples at order four, 95,520 have repeated endpoints. The separate third moment count includes multiplicities. On the 89 compatible two-state restrictions, 312 distance-four events have private labels, counted once per fifth-transition start. The author's loop counts both orientations. Dropping label membership admits 622 further events. These restrictions need no extension to a complete system. In a separate substitution test, allowing an adaptive suffix increased hits on the same 32 exceptional cells from 32 to 256.
* Among 9,912 pairs of five-vertex tournaments with identical cyclic triples there are 35,560 row comparisons failing exact alignment up to sign. I also checked 9,216 local fourth moment configurations. Replacing transposition by an independent shift changes the average in 22,440 of 33,912 valid four-row lists on three states with first map fixed. All 625 partial maps on the binary plane passed the box identity.
* Cube tests include all 512 degree-at-most-two maps from the binary three-space to fourth roots fixing zero, and 16 translated cubics to eighth roots. Across 262,144 mask-colour tests on the cyclic Latin square of order four, 8,192 attain a positive loss twice the actual directed hole count.

## SHA-256

```text
786c56100604362ef7415800efdc7a9776740bcc986bce9c13ad2b61927a7d2f  team/810/construccion/antisimetria_completa.md
20aec6de24a74cd9f7a0f285a132e01518d8446c673aef7aafcbc90d0034c6f5  team/810/construccion/expansion_por_choques.md
8e7df659dea398f09f8a7cc4666ca51ce1be9f45a26dcf70999b40b2db3e1c4d  team/810/construccion/fibras_dobles.md
344e818a785e758e03b5746be4f9d09a58431d7687cb13ec8a2355bb496cb7be  team/810/construccion/cajas_conjugadas.md
802bff5a669aa6a9d038b2883120f2ad231b936a7c2931e95df6f135a4cad1ef  team/810/construccion/recurrencia_polinomica.md
786c56100604362ef7415800efdc7a9776740bcc986bce9c13ad2b61927a7d2f  review/versions/antisimetria_completa-input.md
d06d2bb01f4de33d607906f940f57b4781e13e53d5a21ee0830e47f01cf9942e  review/versions/expansion_por_choques-input.md
8dc76daec6c0b2132ae56d48a3b61662a119707931f51ae6b7d9c3d6940b9d71  review/versions/fibras_dobles-input.md
c00c3bb8195240419431cc2df76365ecccbed5f01e777378189702aacc2d013b  review/versions/cajas_conjugadas-input.md
01b87c89bd1040c5ef7492796a7fe57621be4702d77a3c817c1cf55310baa770  review/versions/recurrencia_polinomica-input.md
a76099ba877543057ae33bfabdb31d4e67399efd1dfe3bfba08774f8689e91c4  team/810/construccion/verifica_expansion.py
e780ad0031c5355eb7ab78c285deb2441355f603613dc6a3921386ccfc67a231  team/810/construccion/verifica_expansion.txt
782d5ab53691ad0fc1d515d0efd36fa6e2f885cbd8519ff42a571833742cb935  team/810/construccion/verifica_fases_cubos.py
f66c818c288ea9f7f90644eb8ea228c397cdf8a9151c23688ccaafa9959ceae5  team/810/construccion/verifica_fases_cubos.txt
16edd544573acd444b64fc06e26c8e65242f6d39a9e54ab2c6353f9e2e1863d4  review/signs-check.py
c71834b9326482dc047b1b879a8bff4d6aeca117520d8ccdab79690545d2bd47  outputs/signs-review.txt
```
