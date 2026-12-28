# Independent review of the window estimates

28 December 2026. Internal AI reviewer `/root/review_windows`, working without the authors’ conversation.

**Verdict.** I accept the revised [energy estimate](../team/810/obstruccion/energia_ventanas.md) and [symmetric example](../team/810/obstruccion/simetria_ventanas.md). I checked the three changes below against the saved inputs. All three objections are resolved.

The estimate applies to any growing family of dense columns of a **proper** rainbow table with fixed palette ratio. It rules out a rainbow recolouring of this particular example even with a vanishing fraction of changes and without assuming properness in advance. The example passes several weaker tests but has four-cycles with repeated colours. Neither note establishes a uniform density gap below a quarter or answers [Erdős 810](https://erdosproblemaday.com/problem/810). The [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean) asks for one positive constant and examples at **every** sufficiently large order, with at most as many colours as vertices, including cycles with chords. It does not impose properness. This is a mathematical review with finite checks. No priority claim or formal verification is implied.

## Objections and resolutions

1. **Bicliques, [symmetry input](versions/simetria-ventanas-input.md), lines 34–36.** Alternating two colours around $K_{2,2}$ gives a proper colouring with repeated colours. The revision invokes the rainbow hypothesis. When both sides have at least two vertices, any two edges lie together in a four-cycle. A side of size one gives area at most $n-1$ because loops are absent. This proves the claimed area bound in the original problem.
2. **Packing endpoints, [energy input](versions/energia-ventanas-input.md), lines 179–192.** Disjointness of centre lists for different targets requires common endpoints. The revision chooses the endpoints once per $k$. With these fixed, every list places its target in a single ball of radius $C_k\xi/2$. Only the representation of the target as $r_1+\cdots+r_k$ may vary.
3. **Recolouring, energy input, lines 324–334.** The input used a proper table for a claim allowing arbitrary recolouring. The revision supplies the missing reduction. In the initial symmetric mask, degrees are $(1/2+o(1))n$ and distinct rows have sign inner products $o(n)$ uniformly. Expanding $(1+H_u)(1+H_v)/4$ gives $(1/4+o(1))n$ common neighbours. The same holds for columns. A perturbation of $o(n^2)$ cells has only $o(n)$ rows and columns with more than $n/32$ changes. After those lines are emptied every pair of surviving parallel lines still has at least $(1/4-2/32-o(1))n$ common neighbours. Any two incident marks extend to a rectangle, forcing properness. This keeps the original dimensions and costs $o(n^2)$ changes. In a graph adjacency table every full nondegenerate rectangle uses four distinct vertices because the diagonal is empty. This argument uses the specific pair bounds of the example.

## Energy estimate

**Rank.** A row of the sampled product is zero or a product of $t$ elements in one row space. Expanding in a basis gives at most $\binom{r+t-1}t$ monomials even in small characteristic. The entrywise product with its transpose costs at most the square of this rank. For a common colour of distinct columns, the marked rows differ by properness, and at least one cross must be empty. Each erroneous nonzero cross consumes a discrepant coordinate in one column, with no reuse in that direction because the other column assigns at most one colour to a cell. Thus at most $2\eta n$ colours survive for that pair. Each diagonal has at least $\delta n/2$ surviving colours under $\eta\le\delta/2$. Independent draws raise these fractions to power $t$. Removing a row for each nonzero off-diagonal entry leaves the diagonal lower bound of (3).

For $\eta'=\max(\eta,s^{-1/2})$ and $L=\log(1/(b\eta'))$ large, $L\le (\log s)/2$. The chosen ceiling gives $s(b\eta)^t\le 1/s$ and $a^t\ge s^{-3|\log a|/L}$. This verifies the lower bound $s^{1/2}$ for large $L$. Consequently $r/\log s$ is bounded below by a constant times $\exp(L/12)/L$, which yields (2). The complementary range follows by decreasing the constant. Transposition changes the reference dimension in both the palette and density hypotheses.

**Uniformity of the extraction.** Charging common colours to the symmetric difference and applying Cauchy gives $t\le4C/(3\delta^2)$ indices in any radius-$\kappa$ ball. All counting before thinning to $X$ respects multiplicity. For an independent check on the dependence on $B=B_0$, the following bounds suffice. Constants may depend on $C,\delta$. All powers below are independent of the contradiction parameter $D$.

* The random neighbourhood gives $|U|\gg s/B$ and at least a constant times $s^3/B^5$ walks per ordered pair, allowing repetitions. Each interior step has at most $L_0$ choices given the previous mask and label. At most $(Bs/L_0)^4$ lists therefore give a cover of $U+U$ of size $O(B^9s)$.
* Cauchy on that cover gives $\gg s^3/B^{13}$ quadruples. Any fixed pair accounts for at most $L_0s$. A sufficiently small constant times $B^{-13}$ works for $\lambda$ and gives $|X|\gg s/B^{13}$ after thinning. It can also be taken at most $|U|/s$ to include zero in $R$.
* For fixed $k$ a list of centres and the chosen $r_i$ determine each $b_i$ and then each $a_i$ up to $L_0$ choices apiece. The revised common endpoints give a cover of size $O(B^{9(k+1)+13k}s)$. The exponents for $2R,5R$ are 53 and 119. Packing the translates of $X$ then gives $|Q|=O(B^{132})$.

The extraction follows ideas from [Tao, Proposition 4.5](https://arxiv.org/abs/math/0601431) and [Gowers–Long, Appendix A, especially Lemmas A.4 and A.11](https://arxiv.org/abs/1904.08732). I checked those comparisons. The list argument here proves the needed estimates directly for repeated labels at fixed scales.

**Quotient and linearisation.** Maximality gives $4R\subset Q+2R+\mathcal B_e$. Adding the binary span of $Q$ costs at most $2^{|Q|}$ translates, with no further error. A $6e$-separated family near zero times $X$ injects into a cover by radius-$2e$ balls, since different $X$-coordinates force distance greater than $\kappa/2$. Thus the logarithm of both cover factors is $O(B^{132})$. In particular $b=O(B^{132})$ in section 3, independent of $s$ at fixed $B$.

If the greedy procedure selected $b$ vectors, their subsums after approximation would have norms at most $10b\tau+be<\kappa/4$ and separation greater than $\tau-2be>12e$. Hence the small span has dimension below $b$. For the gap (5), adding a member of this span to a sum of two elements costs at most $(b+1)e$ to return to $S$. This is below $0.1\tau$. The gap makes equivalence transitive since $2.2\tau<5\tau$, and the additional $2e$ for changed sum representatives and $4e$ for reassociation are harmless. Every class is its own inverse. A single radius-$e$ ball meets only one class.

The Fourier cubic sum is an average of real coefficients weighted by their squares. Hence even a negative maximum is valid as an upper bound. Choosing each best character gives average error at most $D_*$. For fixed $a$, compare $a$ with $a+b'$ and $b'$ for uniform $b'$. Both translated errors have this same average, giving $3D_*$ with no dimension factor. Restoring the original translation adds at most one to rank. The preceding counts give error $O(B^{264}\xi)$ and rank at most $1+\log_2 s+O(B^{132})$. Under (4) and $s'\gg s/B^{13}$ the rank bound (2) has right side $\gg B^{-3168}$, while its left side is $O(B^{264}\xi+B^{13/2}\xi^{1/2})$. Large fixed $D$ gives a contradiction since $B\ge2$. The repeated-index tuples guarantee $\theta>0$.

Fixing all but three positions in the corollary costs exactly $s^{k-3}$. Cauchy gives $T^2/s$ pairs with a shared third index, and at most $L_0$ choices of that index correspond to any quadruple at distance at most $2\epsilon$. This confirms uniformity in $k$. The sharper zero-error reference applies with bounded mask multiplicity as verified in the [earlier review](energy.md).

## Symmetric example

**Choosing the maps.** For the bias bound, the union cost is at most $2^{l+1}\exp(-9lm/(2(m-1)))$. The probability of a zero or repeated $g$ is $O(m^2/2^l)$. Conditional on $g_i\ne0$, restriction to the dual of $g_i^\perp$ is uniform, even if $g_i$ belongs to its own orthogonal complement. In a proposed dependence of quotient rank $a$, condition on all but $a$ independent quotient directions. Each remaining restriction is then forced. The cost $2^{-(l-1)a}$ offsets the count of subsets in a lifted $a$-space. Below $d/2$ the positive part of the exponent is at most $d^2+4\sqrt m$, and above $d/2$ it is at most $d^2+m$. Both ranges survive a union over all $i,U$. For a fixed admissible $g$, taking $U$ of dimension one gives solutions. Taking $U$ of dimension two proves surjectivity onto the stated possible values of $h_i(x)$. Each atom has mass at most $2^{3-l}$. The maps can be sampled independently given $g$, and $m^5 2^{3-l}=o(1)$ gives simultaneous injectivity for every four distinct indices.

**Signs and patterns.** The equation $h_i(i)=0$ both makes $p_{i,c}$ an involution and keeps the edge colour unchanged on reversal. For fixed $u$ the two exceptional first-coordinate fibres have $2K$ vertices. Erasures can add at most the combined losses of $u$ and $p_{i,c}u$ to the exception count. When the signs invert for both $v$ and its mate, this leaves one occupied position on each cross diagonal, hence two sharing an endpoint. Character orthogonality gives the row products in the note. For $U\subseteq S$, the squared norm of the sum of those rows is at most $n|U|+o(n)|U|^2$ uniformly, giving the stated cut bound after Cauchy. It concerns a growing set on one side and the whole opposite side.

I checked the convention in [Gowers–Long, Definition 1.7](https://arxiv.org/abs/1904.08732), including degeneracies. For each ordered colour pattern the starting row determines its rectangle if the four steps close. Squaring counts two independent starting rows. Distinct indices force equal initial first coordinates, contributing at most $m^3mK^2K^3$. A repetition forces two pairs, contributing at most $3m^2m^2K^2K^3$. Erasure can only reduce this. A local complete block of side $K/2$ has $(K/2)^5$ pairs of rectangles. Fixing an edge at one of eight positions costs two free coordinates by translation, so $o(K^2)$ deletions cost $o(K^5)$ pairs. The average loss ensures such growing blocks exist.

**Perturbation.** One Bernoulli trial per unordered edge preserves symmetry. Trials at a vertex and trials within a fixed matching are separately independent, which suffices for both tail bounds. For small $t$, the one-sided variance bound needs $\eta t(t-1)\le1$, valid up to $d^{1/8}$. For larger $t\le\lceil\sqrt n\rceil$, rounding $u=\lceil n/t\rceil$ adds at most $\log(et)$ to the positive exponent. Together the positive terms are $o(\rho n)$ uniformly since $\log(et)/t$ decreases on this range. The two sides of an occupied rectangle are disjoint, so it has $tu$ separate trials.

For any specified $s\le n/8$ columns, excluding their vertex labels from the rows makes the remaining trials mutually independent. Even after the allowed row deletions, at least $n/3$ occupied positions per column are available before random erasure. Fixing at most $s$ determining coordinates leaves at least $5n/24$ independent bits with most likely atom $1-\rho$. Failure of half rank requires at least $s/2$ dependence events, and the uniform conditional upper bounds multiply along any specified subset of steps. A nonzero integer minor survives in characteristic zero and in every prime characteristic larger than the Hadamard bound. The union over smaller primes, row deletions and column sets costs $\exp(O((s+n^{2/3})\log n))$, absorbed uniformly by the tail estimates. For $s>n/8$, a fixed subset of $\lfloor n/8\rfloor$ columns suffices.

In a four-column relation with fewer than $n^{2/3}$ discrepancies, independence on the remaining rows forces every coefficient to vanish after grouping equal indices. Even in characteristic two there can be at most two distinct indices. The other discrepancy ranges in the note give the cumulative bound $N(h)=O((h+1)^2s^2)$. This also implies the expectation in the [sampling estimate](../team/810/orquestador/energia_hamming.md). Avoidance of $h$ discrepancies by $k$ sampled rows has probability at most $q^h$ for $q=\exp(-k/n)$. Extending $N(h)$ constantly past $n$, summation by parts gives at most $(1-q)\sum_{h\ge0}q^hN(h)=O(s^2(n/k)^2)$. The palette has order $n$ here.

**Two different obstructions.** In a fixed pair of first-coordinate fibres a colour is an injective relabelling of $a+b$. I checked [Polymath, Theorem 1.4](https://arxiv.org/abs/0910.3926v2) with alphabet the four bit pairs. The shared nonempty wildcard set gives a nonzero common increment in both arguments, so both diagonals repeat their colours. Its threshold is uniform over the blocks at each fixed density. This gives $o(n^2)$ edges in any rainbow subgraph retaining the colours.

For arbitrary recolouring use the corrected reduction above. Averaging over the $m$ fibres leaves one with $o(Kn)$ changes, and Markov with a vanishing threshold leaves $(1-o(1))K$ rows each having $o(n)$ changes. The unperturbed column functions on this fibre are affine in $l=\log_2 K$ bits, of rank at most $l+1$. The row version of (2) gives a positive lower bound on the error since $K\to\infty$. Also, the $K^3$ ordered zero sums in the original fibre survive the prescribed sparse perturbation with uniformly vanishing relative error. No argument guarantees such a fibre in a general candidate graph.

## Finite checks

I reran the supplied scripts with CPython 3.12.14 and obtained byte-identical logs. The [independent checker](windows-check.py) uses integers, no random choices and no imports from the authors’ programs. Run from the repository root to reproduce its [output](../outputs/windows-review.txt).

```sh
python3 -B review/windows-check.py | cmp - outputs/windows-review.txt
for name in energia simetria
do
  dir=team/810/obstruccion
  python3 -B "$dir/verifica_${name}_ventanas.py" | cmp - "$dir/verificacion_${name}_ventanas.txt"
done
```

* There are 80 proper rainbow two-by-three tables up to colour renaming with four available colours and no empty column. I tested every approximating matrix over the binary and ternary fields and every ordered colour word of length one or two, including unused colours and repetitions. This gives 1,268,800 products with ranks calculated from minors.
* A weighted nine-point example gives $|S|=248<256=|S+S|$. All four maximal small spans give the same 32 classes and the same operation under every allowed rounding. A separate exhaustive Walsh check covers all 65,536 pairs of Boolean functions in dimension three. The conditional rank test covers 1,536 combinations of characteristic, two prior vectors and a support under independent erasure of probability $1/3$.
* For $d=2,3$ I chose the $g_i$ to be standard basis vectors, enumerated admissible coordinate forms and used backtracking for the kernel condition. Direct convolution of the shift counts gives the octahedron counts, including 168 ordered words of four distinct first indices at order 1,024. At order 32 direct rectangle enumeration gives 786,432 octahedra and 279,936 after 28 deterministic edge deletions. The small examples check identities. They use $l=m-1$ and do not test the asymptotic bias, the probabilistic existence proof or an optimal exponent.

## SHA-256

```text
9e5bf3395ab921084f6cd186d3c700b8f81ceac92d38ad5745344bce8761aede  team/810/obstruccion/energia_ventanas.md
5445b52514e3ffaca9934bc93a2e27424f3bbae6f9cea9a270335f83f35d5384  team/810/obstruccion/simetria_ventanas.md
74c23038873d47159f43fae48d9acd67902d7da9ad8be7a5573756aebcbadde6  team/810/obstruccion/verifica_energia_ventanas.py
592660d39eed4508202a513862b50827cfcf816d751d7d5a915b17081a0203be  team/810/obstruccion/verifica_simetria_ventanas.py
c0f9e4b331e363a61948fab258e71af63b2f8f764f9218cb301ff0a0b68781c7  team/810/obstruccion/verificacion_energia_ventanas.txt
2bf1cc866c7bed50f573ae7be2a52022be2246933dfb2c7df93b59021f916d44  team/810/obstruccion/verificacion_simetria_ventanas.txt
2e730c94c909b1fb8e2e5da9c7762503e984815de65fe22830f765622b7e5db5  review/versions/energia-ventanas-input.md
d6ed9fd87bf68c428748c957a38b63109f2a11d3ffa3797ec63b7816141685d3  review/versions/simetria-ventanas-input.md
8987127d8592b722a478ed7c52c68c3aa9b8bd64b8243c42bdccc92217a3565b  team/810/orquestador/energia_por_cocientes.md
97de7e806d471077cf6775850f722c0d3534acbd436d74d3a6f652e213a77e76  team/810/orquestador/energia_hamming.md
f6c4fb87e11b3e07d076f4efe887529181fa2da0e258916d2cd1f6f9a1256814  review/windows-check.py
dde68210c46bc6d8fe619012817f717d5d387164ce02e86c5bb068d3e20a71b6  outputs/windows-review.txt
```
