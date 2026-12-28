# Independent review of the two energy estimates

28 December 2026. Internal AI reviewer `/root/review_energy`.

**Verdict.** I accept the [revised quotient estimate](../team/810/orquestador/energia_por_cocientes.md) and the [sampling estimate](../team/810/orquestador/energia_hamming.md), including their stated corollaries. Both objections below are resolved. The first theorem concerns distinct vectors over any field subject to a hereditary quadratic bound on affine flats. Its table application and the second note require proper colouring and four different colours in each complete rectangle. Neither proves or disproves [Erdős 810](https://www.erdosproblems.com/810), which asks for positive density for every sufficiently large order and permits improper colouring. This review covers the two notes and their finite checks. It makes no claim of priority or formal verification.

## Objections and corrections

I compared the [original](versions/energia_por_cocientes-input.md) with the revision and rechecked the five changed paragraphs.

1. **Transposition, line 23.** A full column of height $n$ with $n$ distinct colours has $n$ identical row masks. Taking $C=\delta=1$ from the original palette bound and the row density would give a false multiplicity bound of one. The revision changes the reference dimension in both hypotheses and permits $D=\max(1,M/b)$ with minimum mark count $b>0$. For each colour the corresponding square submatrix $B$ satisfies $B\circ B^\top=I$ and $\operatorname{rank} B\le\dim U+1$. Summing the squared rank bounds and dividing by $b$ works in either orientation.
2. **Multiplicity, lines 52, 60, 62 and 75.** The pruning bound and upper tail require distinct ordered tuples. Repeating one relation would allow several copies with identical $i,b,a$. The revision takes a set and symmetrises by union. The eight permutations of the two sides of $i+c=a+b$ and their entries act transitively even in characteristic two. They cost at most eight in the pair bound. Column indices with equal masks remain distinct in the applications.

## Quotient argument

The [Alrabiah–Guruswami overview, §1.1](https://arxiv.org/html/2404.05864v1#S1.SS1) indeed uses cancellation and edges from triples. The proof here needs no coding or rainbow cycle theorem. In a fibre of the coarser projection, any arc in direction $j$ has an endpoint away from a chosen conditional mode. Each such value costs at least one bit of surprise and each vertex pays for at most $2L$ arcs per direction. The chain rule bounds the sum by the entropy within that fibre. This remains valid with repeated labels.

Pruning preserves symmetry and loses at most half the tuples. Under the proposed contradiction $s^2\ge d>10^{12}Dm\log^2m$, so the rank bound (5) applies for large $m$. At fixed $i$, grouping by $a$ gives independent weights bounded by $L$. Fixing $b$ or $c$ as well gives distinct sampled letters. For the upper tail $\mathbb E 2^X\le e^{p_jL}$ works also for real $L$. Since $p_J>1/(128\sqrt{Dm})$, the two exponents exceed $10^6\log m/1024$ and $10^6\log m/384$, respectively. A union bound suffices without independence between levels. All vertices were tested before selecting the bases.

The selected directions account for exactly the drops in dimension. Using the same uniform vertex at all levels, the conditional entropies telescope to at most $\log_2 s$. The final span costs at most $4p_Js\le\sqrt{s/D}/16$. The other term costs at most $8\sqrt{s/D}/(10^6\log 2)$. This contradicts (5) without using the energy estimate.

I checked the contribution of opposite classes independently. Write $A_g$ for a class of $S$ modulo $V$, with absent classes empty. Put $D_V=\sum_{v\in V}r_{S-S}(v)^2$. Classifying $i+c=a+b$ by the classes of $i,a$ gives
$$
 \sum_{v\in V}r_{S+S}(v)^2
 =\sum_{g,h}\langle r_{A_g-A_h},r_{A_{-h}-A_{-g}}\rangle
 \le\sum_{g,h}\|r_{A_g-A_h}\|_2^2=D_V .
$$
The inequality uses the involution $(g,h)\mapsto(-h,-g)$. The last sum imposes $i-b\in V$ and exchanging $a,b$ gives $D_V$. Thus the union costs at most $3D_V$, which implies (8) by the triangle inequality.

For example, $m\ge\max(10^{12}D,D^{50})$ suffices for the size comparisons. The frequent basis bound gives $h+1\le10^{-4}\sqrt{m/D}$. Any $h+1$ classes lie in an affine flat of dimension at most $2h$. Thus fewer than $h+1$ can exceed $5D(h+1)$, and their total mass is at most $m/100$. Other classes have size at most $5\cdot10^{-4}\sqrt{Dm}\le m^{0.51}$. Every nonempty class is strictly smaller than $S$ and inherits the same $D$. The induction coefficient is $3(0.54)^2=0.8748$. The remaining term and the finitely many base sizes can therefore be absorbed.

## Sampling and information

After restriction to $T$, each colour still gives distinct masks and the same affine bound with parameter one. Applying the quotient result separately avoids a parameter depending on $M/k$. Cauchy on autocorrelations yields the fourth-root triangle inequality. Each retained **index** contributes at least $\delta k/2$ to the sum of the colour measures, even when masks coincide. This proves the claimed retained-column estimate.

Thinning gives the stated negative moment by conditioning on the size of the thinned sample. With $c=(1-\log 2)/2$, the discarded contribution divided by $M^2m^2$ is at most $4\delta^{-2}e^{-c\delta k}$ since $m\delta\le M$. For the radius bound the positive floor satisfies $k\ge n/(4(h+1))$ and avoidance has probability at least $1/2$. When the floor is zero, $(h+1)/n>1/2$ suffices.

The parity calculation is conditional on $T$ for fixed bounded weights. The entropy bound uses the average collision probability by convexity of $-\log$. For independent uniform indices the remaining conditional entropy is exactly $2\log m$ minus the entropy of the observed sum given $T$. Thus $O(\log\log n)$ nats concerns average uncertainty about the ordered pair. It gives no reconstruction guarantee for the colours.

## Reproduction

I reran both supplied scripts with CPython 3.12.14 and obtained byte-identical outputs. The [independent program](energy-check.py) uses the standard library, integer or rational comparisons and no random choices. Run from the repository root to reproduce its [output](../outputs/energy-review.txt).

```sh
python3 -B review/energy-check.py | cmp - outputs/energy-review.txt
for name in cocientes hamming
do
  file=team/810/orquestador/verifica_energia_$name
  python3 -B "$file.py" | cmp - "$file.out"
done
```

* The tests cover all subsets other than the empty set of three fixed configurations over $\mathbb F_2$ and $\mathbb F_5$, with 6,784 threshold choices. A negative control uses $(1,\pm e_j)$ for $1\le j\le3$ over $\mathbb F_5$. Omitting $-S$ at $L=2$ leaves four completions of a fixed pair. Including it gives zero in the low-frequency family.
* Nested samples give 85,002 strict rank drops. Another 34,317 tests maximise directed matchings on repeated labels in the ternary plane.
* Across the five sizes and palettes in the output, enumeration up to colour renaming gives 1,833 proper rainbow tables with no empty column and 14,977 nonempty row samples. Tests include binary and ordinary sums, repeated masks, complex weights and the exponentiated conditional entropy bound. The hypergeometric checks cover all $1\le b,k\le n\le32$ and every radius from zero to $n$. These finite tests do not establish the asymptotic bounds.

## SHA-256

```text
8987127d8592b722a478ed7c52c68c3aa9b8bd64b8243c42bdccc92217a3565b  team/810/orquestador/energia_por_cocientes.md
97de7e806d471077cf6775850f722c0d3534acbd436d74d3a6f652e213a77e76  team/810/orquestador/energia_hamming.md
c6678d0fb4c5259ec9aac488aa66a08fd5a48f42af58a66e4c6be7ef58816916  team/810/orquestador/verifica_energia_cocientes.py
10b463e8381d4d0a512cbe6f0e944b616f33fcac800ea0388fca8ca551f89df1  team/810/orquestador/verifica_energia_cocientes.out
0f8fd602dd612f6a71d79e11f1a7744dbe932f7895188ab5f4515903871e9890  team/810/orquestador/verifica_energia_hamming.py
6f2c231580694b760b09ce0b1883c039bff049bbe35a24ebf0c48d7b20f55d00  team/810/orquestador/verifica_energia_hamming.out
f1edcd21944e9b31a03b7e43c17910caf434573f8f1246adaa63428300c493bc  review/versions/energia_por_cocientes-input.md
68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f  sources/ErdosProblems/810.lean
f77d974b404950e22d9296ebc46ea2c6060e6efec341280dae142e7efc7ff293  review/energy-check.py
d3f0268239dd559f50a527f048a3ec8f4f0e1f9100f3370a95afdffcbd5e08cb  outputs/energy-review.txt
```
