# Independent review of the color frequency potential

28 December 2026. Internal AI reviewer `/root/review_potential`. I received the note without the research conversation or a suggested verdict.

**Verdict.** I accept the revised [second potential argument](../notes/color-potential.md) at the hash below. I checked the written proof, its use of the [earlier manuscript](../paper/rainbow.tex), and its finite and asymptotic consequences. I have no outstanding objections. This review makes no finding on priority or on the separate Lean development.

The [formal statement of Erdős 810](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean) asks for one positive $\epsilon$ and a simple graph with at least $\epsilon n^2$ edges at **every sufficiently large** $n$. The symmetric edge coloring uses at most $n$ colors. Every four-cycle on distinct vertices must be rainbow, including cycles with chords. The note applies to arbitrary such graphs and permits up to $Cn$ colors. For $C=1$ it forces $\epsilon\le 1/4$. Existence at any fixed positive density up to this limit remains open. This is a quantitative partial result.

## Objection and clarifications

**Round hypotheses.** The [input](versions/color-potential-input.md) introduced (7) after two unconditional inequalities. Its existence assertion needs both hypotheses of (4). Take $P$ with one part, $C=1$ and one full monochromatic column, with every other column empty. There are no full rectangles, $h=1/(2n)>0$, and $A_Q=A$ for every refinement. The left side of (7) is zero. At $n=16,K=1$ the size assumption holds but $h<1/K$. At $n=2,K=4$ we have $h=1/K$ but the size assumption fails. The revised statement specifies both hypotheses. I checked their propagation through the iteration below.

**Choice of parameters.** A fixed $K$ leaves the displayed allowance $2n^2/K$ unchanged as a fraction of $n^2$. The new text makes the optimization in (3) explicit. I also requested a qualification about finite heights. For $C=1,K=4$ the least admissible height in (1) is 213, compared with 68 in the first paper. At $C=1,K=1024$ the heights are 4,806 and 17,408. The revision expressly limits the improvement to the asymptotic comparison. I compared the two files and verified these three edits.

## Original estimates and improper colorings

Row averaging is orthogonal projection in each column, also for the rectangular row-by-color array. Thus $\langle A,A_P\rangle=\|A_P\|^2$, which proves the occupied-cell excess identity. For $Q$ refining $P$ the projection difference gives $n^2\Delta h=\|A_Q-A_P\|^2$. In particular $h_P\le d/2\le 1/2$. Negative starting values of $h_P$ never enter a reciprocal.

I checked the counting argument against the section on crosses in the first manuscript. For a group of $a\ge 2$ equal colors in row $x\in I$, each other row meets at most one column of the group. The group's excess is bounded above by
$$
 \frac{a+|I|-1}{|I|}-\frac a2\le\frac{a}{|I|}.
$$
Summing the sizes of these groups within $I$ costs at most $|I|n$ before division. For the original column-color counts $r_{yz}$ any two rows can agree in at most one column, even allowing the common color to depend on the column. Hence
$$
 \sum r_{yz}^2\le dn^2+2\binom n2\le 2n^2.
$$
Entries with $r_{yz}>4K$ number at most $n^2/(2K)$. Each remaining discarded cell costs at most $1/2$ in excess. These are upper bounds for signed contributions, so negative terms cause no difficulty.

The kept set is fixed after any initial rectangle restriction. For every $I,z$ with $m>0$ its $m$ cells have distinct rows. The block of $W_z$ has mass $m$, pairs with $A_P$ to give the sum of the $m$ occupied-cell averages, and has squared norm $\sum_y b(y)^2/m\le4K$. In the pairing with $A$, count the $m^2$ ordered pairs of cells before division by $m$. Exactly $\sum_y b(y)^2$ pairs share a column, including the identical pairs. Each contributes one. Of the rest, reversal pairs up terms of sum at most one, since two occupied crosses would complete a rectangle with a repeated diagonal. The cost beyond $m/2$ is at most $2K$. Empty blocks contribute zero. There are at most $Cnk$ blocks. At $n\ge16CkK^2$,
$$
 kn+\frac{n^2}{4K}+2KCnk
 \le\left(\frac1{16CK}+\frac14+\frac18\right)\frac{n^2}{K}
 \le\frac{7n^2}{16K}.
$$
For $h\ge1/K$ this proves (4), including its sign. No step requires distinct colors at a vertex.

## Logarithmic estimate and the changing projection

The potential sum has at most $Cn^2$ terms and $\sum B_P=\sum B\le n^2$. The factorization bound in the note follows by expanding $(1+8K)(1+Cb)$ and using $\log(1+Cb)\le Cb$. Alternatively, padding to $Cn$ colors and using Jensen gives $\Psi_P\le C\log(1+8K)$. Concavity on each old part gives monotonicity under refinement.

For (5), $\tau>0$ makes both endpoint frequencies harmless. The difference between $t-1-\log t$ and $(\sqrt t-1)^2$ is $2(\sqrt t-1-\log\sqrt t)\ge0$. The squared sum of the two square roots in the denominator is at most $4(1+\tau)\le9/2<8$. For fixed $I,z$, $\sum_{x\in I}(q-p)=0$, so the sum of $t-1$ vanishes with the old denominator. The sum of $-\log t$ is precisely $n^2\Delta\Psi$.

For (6), the blocks with $p<\tau$ have total mass at most $Cn\sum_I\tau |I|$. Each entry of $D=A_Q-A_P$ has absolute value at most one, so this bounds the absolute contribution of all such blocks. On the other blocks take the **same** $W^+$ for both projections. Since $D$ is constant on the new parts and has zero mean on the old parts,
$$
 \langle D,W^+\rangle=\langle D,W^+_Q-W^+_P\rangle .
$$
The old $m,b(y)$ stay fixed. Only $B(x,z)$ is averaged, giving the factor $q-p$. For a row $x\in I$ use weighted Cauchy–Schwarz in each column with nonnegative weights $b_z(y)$ summing over $z$ to at most $|I|$. Summing the resulting squares over $y$ replaces $b_z(y)$ by $m_z$. This yields $\sum_{z:p\ge\tau}(q-p)^2/p$ as an upper bound on the row's squared norm. Even at $p=\tau$ we have $1/p\le2/(p+\tau)$. Applying (5) now gives the squared norm bound $16n^2\Delta\Psi$. Pairing with $D$ gives $4n^2\sqrt{\Delta h\,\Delta\Psi}$, as required.

## Within one round and between rounds

Until (7) holds, (6) is bounded by $1/(8K)+4h/32\le h/4$. Adding the signed change to (4) leaves at least $hn^2/4$ in the sum of the color pairings with $A_Q-A$. Some summand is at least $hn/(4C)$. The positive sum also excludes an empty palette. Splitting the current parts by that color's bit makes its old $W_z$ constant on the new parts. Projection of $A$ to $A_{Q'}$ leaves the pairing unchanged. Squaring Cauchy–Schwarz gives
$$
 \frac{h^2 n^2}{16C^2}\le n^2(h_{Q'}-h_Q)\,4kK.
$$
Here $k$ counts the parts at the **start** of the round. The matrices used for this split are the full $W_z$ of (4), including any small blocks left out in the intermediate estimate of (6). The increment is at least $1/(64C^2kK^3)$. If $128C^2kK^3$ successive splits were necessary their gain would be at least two, impossible for $0<h_Q\le1$. Each split at most doubles the part count. The size premise for (4) is needed once per round.

Put $a=\Delta h$ and $b=\Delta\Psi$ for a completed round. Both are positive by (7). The left side of (8) is $a(a+b)/(h(h+a))$. For $a\le h$ it is at least $ab/(2h^2)\ge1/2048$. For $a>h$ it exceeds $1/2$. Let $u_j$ be the reciprocal decrease and $w_j$ the sum of increments in round $j$. Then
$$
 \frac{J^2}{2048}
 \le\left(\sum_j\sqrt{u_jw_j}\right)^2
 \le\left(\sum_j u_j\right)\left(\sum_j w_j\right)
 \le K\bigl(1+C(1+\log(1+8K))\bigr).
$$
The telescope uses one fixed $B,\tau$ across all rounds, even as the weights are rebuilt at each new start. The last expression is at most $CK(2+\log(1+8K))$, in strict conflict with (1).

## Tower threshold and comparison with the first paper

For $v_j=256C^2k_jK^3$ the exponent governing one round is $v_j/2$. Since $v_j$ is even and at least 256, $v_j\le2^{v_j/2}$, so $v_{j+1}\le2^{v_j}$. With at most two initial parts,
$$
 16Ck_jK^2\le v_j\le T_j(512C^2K^3)\le n \qquad(0\le j\le J).
$$
The induction needs the size premise only for $j<J$. Starting with $h_P\ge1/K$ would preserve that inequality by monotonicity and hence allow all $J$ rounds, already ruled out.

The earlier proof used $\|W\|^2\le Cn^2$ to obtain a gain $h^2/(16C)$ within $4CkK$ splits. Its reciprocal decrease of at least $1/(17C)$ gives the sufficient threshold $T_{17CK}(32CK^2)$. The new proof replaces this use of the full norm by (6) and increases the split allowance. For the least admissible $J$ in (1),
$$
 J\le 1+\sqrt{2048CK(2+\log(1+8K))}=o(CK)
$$
uniformly as $CK\to\infty$, since $K\le CK$. The larger initial argument also fits the comparison. With $t=32CK^2$ we have $512C^2K^3\le t^2<2^t$, so the new threshold is smaller once $J+1\le 17CK$. Both are sufficient thresholds. Neither proof establishes an optimal height.

## Restriction, graphs and asymptotic bounds

Erasing all cells outside $S\times U$ preserves the rectangle condition. The row partition by membership in $S$, omitting empty parts, keeps the projected support inside $S\times U$. Its sum is $dn^2$ for the restricted density. If $\alpha>0$, Cauchy–Schwarz gives
$$
 h_P\ge \frac{d}{\alpha}\left(d-\frac{\alpha}{2}\right).
$$
At $d\ge\alpha/2+2/K$ the right side is at least $1/K$, excluded above. When $\alpha=0$, the strict bound holds because $2n^2/K>0$. This argument works uniformly for all ordered pairs of sets.

In the symmetric adjacency table an overlap between the row and column labels of a full rectangle would force a loop. The rectangle therefore gives four distinct vertices in cyclic order, alternating row and column. The formal condition covers that cycle regardless of chords. Taking both sets to be the vertex set counts exactly twice the number of edges. For a balanced bipartite graph the table has side equal to the size of one class and counts each edge once.

Here are explicit choices checking the two limiting arguments. Use base two for $L=\log^* n$, with stopping value one as in the original paper. For $b>1$, $\log^*T_J(b)=J+\log^*b$. To infer $n\ge T_J(b)$ it suffices to have **strictly** larger $\log^*n$. Equality can occur even for $n=T_J(b)-1$. For $J=\lfloor L/2\rfloor$ and $1\le C,K\le L^2$,
$$
 \log^*(512C^2K^3)\le\log^*(512L^{10})=O(\log L)=o(L).
$$
This is uniform since $T_r(1)\ge 2^r$ for integer $r\ge1$, so $\log^*m\le\lceil\log_2 m\rceil$ for $m\ge2$. Thus the strict comparison holds for all large $L$.

* **Local error.** Round a real $C\ge1$ up to $C_0\le2C$. Set $x=L^2/(2^{18}C_0\log(2L))$ and $K=\lfloor x\rfloor$. For $x<1$ the trivial upper bound $n^2$ suffices. Otherwise $K\ge x/2$ and $C_0,K\le L^2$ for large $L$. Since $2+\log(1+8K)\le6\log(2L)$, the right side of the height condition is at most $6\cdot 2048 L^2/2^{18}<L^2/9\le J^2$. The error $2n^2/K$ is at most $4n^2/x$, proving (3). Bounded $L\ge1$ can be absorbed in the absolute constant. This improves the old $O(Cn^2/L)$ allowance by the asymptotic factor $\log(2L)/L$.
* **Palette size.** Fix $\epsilon>0$ and choose an integer $K>1/\epsilon$. Take
  $$
   C=\left\lfloor\frac{L^2}{2^{16}K(2+\log(1+8K))}\right\rfloor .
  $$
  For large $L$ this is positive and $\gg_\epsilon L^2$. The height condition has right side at most $L^2/32<J^2$. The same tower comparison applies. Any graph with at least $(1/4+\epsilon)n^2$ edges and all four-cycles rainbow thus needs more than $Cn$ colors. This proves $\Omega_\epsilon(nL^2)$, improving the first paper's $\Omega_\epsilon(nL)$. Fixing $K$ separately avoids the logarithmic loss that would arise by simply inverting (3).

## Independent checks

I wrote [a standalone script](potential-check.py) using the Python standard library. The source parses under the Python 3.10 grammar. I ran it on Python 3.12.14 and reproduced the [saved output](../outputs/potential-review.txt) byte for byte with

```sh
python3 -B review/potential-check.py | cmp - outputs/potential-review.txt
```

The script uses exact rational arithmetic and integer-scaled matrices. For $\log x$ it factors out a power of two and treats the remaining $1\le u\le2$ by summing $2z^{2i+1}/(2i+1)$ for $0\le i<65$, where $z=(u-1)/(u+1)$. The remainder lies between zero and $2z^{131}/(131(1-z^2))$. Rounding each endpoint outwards in units of $2^{-192}$ also encloses $\log 2$. The script uses opposite endpoints for differences. In particular it checks both sides of the claimed least heights. The following are finite tests of the reasoning.

* I enumerated all 877 graph colorings of order four up to color relabeling, with blanks allowed. I compared the cycle condition on ordered quadruples with the rectangle condition and checked the restriction inequality on all 89,856 pairs of vertex subsets in the 351 valid graphs.
* Of 115,975 partial tables of side three up to color relabeling, 10,601 were rainbow, including 6,963 improper tables. Further quotienting by independent row and column permutations leaves 391 representatives. I tested all 12 nested pairs of row partitions on each. Recomputing the weights at $Q$ changed 943 pairings. For 25 pairs the measured correlation and $h$ met the requirements for the split argument. Twenty already satisfied (7), and I tested every admissible color for the others.
* A table of side 17 includes a full rectangle, column counts $4K$ and $4K+1$ at $K=1$, and an overlapping repeated row group. Recounting columns after deleting repeated row colors changes the kept set by four cells. Among 768 partition and parameter choices, 201 had nonzero contributions from the omitted low-frequency blocks. The tests include exact equality $p=\tau$.
* Two improper boards admit a split under directly measured (4). A direct sum of six three-row blocks gives three consecutive rounds with $n^2h=6,7,8,9$. In each block the diagonal is blank and the three transposed pairs have distinct colors. A sum of 4,096 such blocks on disjoint palettes tests a longer round. Splitting one untouched block per step first reaches (7) at step 38. These examples verify the split mechanism using the measured input inequalities. They fall below the size hypothesis that guarantees (4).
* I tested 600 scalar frequency pairs, including endpoints and separations of $2^{-63}$, and 25 cases of (8) at the product threshold. The 2,646 parameter tests at the size boundary include very large part counts. Of 441 pairs $(C,K)$, 336 gave smaller sufficient heights and 105 larger ones. The final tests use symbolic values of $L$, including the transition from $K=0$ to $K=1$. They compare integer log-star values without constructing large towers.

## SHA-256

The separately cached [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean) has SHA-256 `68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f`.

```text
3b72735b40c257c2d80f4cb7dbafac6d6c554a6e950b874a4b4e35b5558ed4a7  review/versions/color-potential-input.md
ca668233f842135e81bf114d80a012fcd907cb152797f9d4f13aab76ffa419e6  notes/color-potential.md
3d5c581f52efe4d3300e9468b9e412147b8b79d4076bbc2324194ca158cae8d8  paper/rainbow.tex
bef18630d01e682555e57672823657f8759d8a491ee796021852494e759be6a0  review/potential-check.py
e710790fefc499680265afab3204dfda8387b5a2be4b3671173b3b26c9183f0f  outputs/potential-review.txt
```
