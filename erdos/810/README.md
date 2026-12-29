# Erdős problem 810 · Rainbow four-cycles

**Field:** Extremal graph theory · **Status:** Open · **Lean:** Partial verification

**Partial result.** A simple graph on $n$ vertices with at most $Cn$ colours, all of whose four-cycles are rainbow, has at most $(1/4+o(1))n^2$ edges for any fixed $C\ge1$. The argument also bounds the number of ordered adjacent pairs between every two vertex sets. It allows colours to repeat at a vertex.

[Revised article (PDF)](paper/two-potentials.pdf) · [LaTeX](paper/two-potentials.tex) · [Lean 4 verification](lean/README.md) · [Review](review/two-potentials.md) · [Research log](RESEARCH.md)

[Original paper (PDF)](paper/rainbow.pdf) · [Original LaTeX](paper/rainbow.tex) · [First review and responses](review/responses.md)

**Nicolás Muñoz García** initiated and directed this project. OpenAI Codex (GPT-6) developed the mathematical argument, wrote the paper and implemented the experiments and Lean proofs. Separate Codex agents reviewed the manuscripts. Human peer review and independent assessment of priority are still needed.

## Question and result

[Problem 810](https://erdosproblemaday.com/problem/810) asks whether some constant $\varepsilon>0$ works for **every** sufficiently large order $n$. The requirement is a simple graph with at least $\varepsilon n^2$ edges, a palette of at most $n$ colours and four distinct edge colours on each four-cycle, including cycles with chords. See the [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean).

Let $e(S,U)$ count ordered adjacent pairs in $S\times U$. Write $L=\log^* n$ in base two for $n\ge2$. The two estimates proved in Lean give

$$
e(S,U)\le \frac{|S||U|}{2}+C n^2\min\left(\frac{168}{L},\frac{524288(2+\log(1+8L^2))}{L^2}\right).
$$

The second estimate is asymptotically stronger. If the number of edges is at least $(1/4+\varepsilon)n^2$ for fixed $\varepsilon>0$, then at least $c_\varepsilon nL^2$ colours are necessary for all sufficiently large $n$. This uses the finite version of the theorem with the excess fixed before choosing the palette.

Two subsequent notes on [clipping](notes/clipped-frequencies.md) and [variational optimization](notes/variational-bound.md) improve the rates above the same density threshold. The latter gives an error of order $\exp(-cL)$ even for $n\exp(cL)$ colours, with an absolute constant $c>0$. The article and the Lean development cover the earlier estimates.

Taking both sets to be the entire vertex set counts each edge twice. For problem 810 this forces $\varepsilon\le1/4$. **The existence of a positive $\varepsilon$ remains open.**

In a balanced bipartite graph, take $n$ to be the size of one part. If each of $t$ colours occurs on $cn$ edges with $0<c\le1$, the theorem gives

$$
\frac{t}{n}\le \frac{1}{2c}+\frac{168}{c^2\log^*n}.
$$

For $2/3<c<1$ the first term improves the limiting coefficient obtained from [Gyárfás and Sárközy, Theorem 2.2](https://doi.org/10.1556/012.2023.01539) by $(1-c)/(2c)$. The original paper explains the comparison and its range.

## Research developments

<details>
<summary>Detailed history of partial theorems, models and reviews (expand)</summary>

## A further result for nested Latin squares

The [block argument](notes/block-iteration.md) gives a zero-density conclusion for nested Latin squares under a spectral hypothesis. One application concerns [random triangular Latin squares](notes/random-triangular.md). In this model, add the two binary strings digit by digit modulo two, with an independent fair random flip for each pair of earlier prefixes. For every fixed $\delta>0$, the probability that one can select a fraction $\delta$ of the cells with every complete rectangle rainbow tends to zero as the order grows. The selection can depend on the entire square.

The model has many aligned Latin subsquares. A general Latin square need not have this structure. The [second review](review/blocks.md) explains the gap and gives a reduction of the original question to **arbitrary** Latin squares of orders that are powers of two. It checks the [transfer](notes/block-transfer.md), [coupling lemma](notes/block-coupling.md), iteration and application, including a correction to the scope of the [initial application](review/versions/random-triangular-input.md). These notes received an independent Codex review. The Lean verification covers the general density bounds in the two papers. It does not cover this application.

## An obstruction for arbitrary partial Latin squares

The [octahedron bound](notes/octahedra.md) concerns any partial Latin square of order $n$ with at most $Kn$ symbols for fixed $K$. If every full rectangle on distinct rows and columns is rainbow, the number of ordered pairs of rectangles with the same symbol matrix is $o_K(n^5)$. Equivalently, two copies of a three-corner pattern in such a table rarely agree at the fourth corner on the scale $n^5$. One consequence is $\mathop{\mathrm{tr}}(L^4)=o_K(n)$ for the normalised crossing operator $L$.

The proof uses a [sampling argument](team/810/obstruccion/sanders.md), [short steps](notes/metric-paths.md), [a local group](notes/metric-quotient.md) and [Ramsey selection](notes/metric-ramsey.md). It rules out positive density in metric group models with a fixed small error. Gowers and Long's theorem then gives the octahedron estimate without assuming such a model. The [third review](review/octahedra.md) checks the argument and explains how to pass from graphs to properly coloured tables.

This leaves the case of few octahedra open. The spectral estimate still allows an unbounded number of large singular values. It supplies neither the nested blocks nor the boundedness in probability used in the earlier result. These notes have no Lean verification.

## What survives when we select a few labels?

The [extension to unequal part sizes](notes/unbalanced-octahedra.md) lets us retain any growing number $s$ of colours, rows or columns, even when the sizes of the other two parts grow arbitrarily fast compared with $s$. If $d_x$ counts the entries incident with a retained label $x$, the octahedron count on the restriction is

$$
                             o\left(s^2\sum_x d_x^2\right).
$$

The note also proves a weighted version and a comparison with an arbitrary second partial Latin table. The [fourth review](review/unbalanced.md) checks the estimates and gives an example in which the largest singular value of the weighted operator remains one. This is a partial result with a separate Codex review. Lean covers only the first paper.

## How many colours does a half-full table need?

In a properly coloured $n$ by $n$ table with every full rectangle rainbow, each colour can cover at most $n$ positions. At density $1/2$ this gives $n/2$ as a first lower bound on the number of colours. The [list argument](notes/swap-lists.md) shows that the excess over this bound must grow. For some absolute $c>0$ and all sufficiently large $n$,

$$
|A|\ge n^2/2 \quad\Longrightarrow\quad
m\ge n/2+c n\frac{\log\log n}{(\log n)^2},
$$

where $A$ is the set of occupied cells and $m$ is the number of colours. Conversely, if $m\le n/2$, the table has at most $n^2/2-c n^2/(\log n)^2$ occupied cells. The proof uses the information a product of swaps reveals about each individual swap. The [fifth review](review/swap-lists.md) checks both estimates and gives explicit constants for the underlying entropy bound. These estimates leave open the case of small positive density and a linear number of colours. They have no Lean verification.

## Looking at several colours

Take two rows that both meet colour $i$. Cross their two edges by exchanging the columns, and draw an arrow for each occupied cross. The rainbow condition allows at most one arrow between distinct rows. For any fixed number of independently sampled colours, a [singular value decomposition](team/810/orquestador/descomposicion_caja.md) gives a matrix of rank $o(n)$ that can replace the occupancy matrix when estimating these patterns in expected cut norm. This means we can still test the patterns on arbitrary pairs of row subsets after seeing the colours. The proof also gives a [nuclear norm estimate](team/810/orquestador/rango_caja.md) for projections of products of functions of pairs.

The two opposite crosses for **one** colour remain a problem. The [sixth review](review/box.md) gives both signs of the possible error under the octahedron estimate alone. It records the scope correction to the [first draft](review/versions/descomposicion-caja-input.md). A [separate construction](team/810/obstruccion/defecto_hereditario.md) has density $1/2$, few octahedra in every restriction and only $o(n^3)$ pairs of same-colour edges with both crosses occupied. Yet any rainbow restriction that keeps the original colours retains only $o(n^2)$ edges. Thus one cannot resolve the question by deleting a small number of entries from every such approximate example. These results have a separate Codex review and no Lean verification.

## A restriction on tournaments with a common distribution

In the [orientation formulation](notes/orientations.md), suppose every vertex chooses a label uniformly from the same list of $N$ labels, each describing a set of out-neighbours. There is no independence condition. Suppose also that exactly one of the opposite arcs is present on every pair of distinct vertices. The [spectral bound](notes/tournament-spectrum.md) gives $r\le(1+o(1))N$ for the number $r$ of vertices. When $r/N\to1$, [the cycle estimate](notes/tournament-cycles.md) constrains the number of small singular values of the matrix of signs if a positive fraction of choices are repeated. The proof compares the two matchings of repeated choices from independent rounds and tracks changes of sign around each alternating cycle.

The [seventh review](review/cycles.md) covers these two results and a [separate experiment with induced matchings](notes/probe-matchings.md). It documents a correction to the reported numerical tolerances. The original problem permits pairs with neither arc, and allows a larger number of labels relative to $r$. These notes have no Lean verification.

### A gap even when labels can repeat

The [new bound for this model](notes/tournament-gap.md) is $r\le N-cN/\log N$ for an absolute $c>0$ and all sufficiently large $N$. In particular the number of labels must eventually be strictly larger than the number of vertices. The [example with six vertices and four labels](outputs/tournament6.json) shows why the size qualification matters.

The proof tracks the part of the singular spectrum that grows with $N$. It must account for at least half the dimensions. If $r/N\to1$, the projected dimension count for two rounds then forces almost every round to have no repeated choices. This lets us apply the [entropy estimate for swap lists](notes/swap-lists.md). The [eighth review](review/gap.md) records the correction of a term in the spectral proof and the [independent finite checks](outputs/gap-review.txt). The proof is specific to opposite signs and a uniform marginal list. It has not been formalised in Lean.

## Random rows with a product structure

Take $r$ rows, each acting on words of length $k$ over a fixed alphabet of size $q$. Draw a permutation independently for each row and coordinate from a fixed distribution. Write $P_i$ for the resulting action in row $i$. Once all the permutations have been revealed, choose a set $D_i$ of words in each row. The [permutation formulation](notes/commutators.md) asks for $P_jD_i$ and $P_iD_j$ to be disjoint for all distinct $i,j$.

If $k$ and $r/k$ both tend to infinity, then with probability tending to one **every** such choice has average density tending to zero. In fact, a [sampling estimate](notes/product-sampling.md) gives a positive proportion of crossings for every fixed positive density. It uses a [Gaussian argument](notes/gaussian-crossings.md) that applies whenever the squared mass of the high degree terms of the neighbour averages decays exponentially in the degree. We do not know how to obtain this decay in general. The rows in the original problem can be chosen freely.

A [separate certificate](notes/marked-theta.md) shows that the Lovász theta bound on the graph of marked permutations is exactly $q^{2k}$ for $q\ge4$. Thus even adding entrywise nonnegativity to this relaxation gives only the bound from the clique partition. The [ninth review](review/product.md) covers the three notes and records a clarification of the Hilbert space norm. The [finite checks](outputs/product-review.txt) include exact calculations on the full matrices for $q=4,5$. These notes have no Lean verification.

## Information needed to recover a word on the cube

Choose an occupied cell in a proper table and write $X$ for its row and $I$ for its colour. Let $p_i$ map each row meeting colour $i$ to its column of that colour. The set $E_{ix}$ consists of the rows $u$ in the domain of $p_i$ for which $(x,p_i u)$ is occupied. No two distinct rows $x,u$ of this domain can have both $u\in E_{ix}$ and $x\in E_{iu}$.

Draw an independent uniform word $W$ with one bit per row and flip its bit at $X$ to get $V$. Suppose a decoder, given $I,X$ and a message $D$, can recover $W$ outside $E_{IX}$ with at most $s$ errors. A [forest argument](team/810/orquestador/bosque_mascaras.md) gives, in bits,

$$
 I(X;D\mid I,W)+I(X;D\mid I,V)\ge H(X\mid I)-2-\log_2(2s+1).
$$

For a uniformly sampled cell in a dense $n$ by $n$ table with $O(n)$ colours, this lower bound tends to infinity if $s=o(n)$. A [list argument](team/810/orquestador/listas_mascara.md) treats the case where the decoder does not know the row. A [two-message theorem](team/810/orquestador/entropia_vecino.md) uses weighted triangle removal to show that five bounded conditional mutual informations leave a linear amount of entropy in a uniform word. The [tenth review](review/entropy.md) checks the three results, including the need for each of the five hypotheses. We have no deduction from density alone of a coding scheme that violates these bounds. This work has no Lean verification.

## Filling all the marks with no bound on the number of rows

The [marked permutation graph](notes/marked-theta.md) has vertices $(\sigma,x)$, with $\sigma$ a permutation of $q$ letters. Two distinct vertices $(\sigma,x)$ and $(\tau,y)$ are adjacent if $\sigma y=\tau x$. The previous semidefinite calculation left open the actual size of independent sets. A [construction using rooted trees](team/810/obstruccion/marcadas.md) now gives the exact maximum $q^{2k}$ in the $k$th strong power, for every $q\ge4$. Hence its Shannon capacity is $q^2$. The [eleventh review](review/marked.md) also checks the exceptional small alphabets and [enumerates](outputs/marked-review.txt) the optimum families on four letters.

The number of different permutations is essential. For $q\ge5$ every permutation in this construction has a single mark. For $q=4$ the construction gives at most $2^k$ marks per row in the power. The original problem would require a positive fraction of $q^{2k}$ marks using only $O(q^k)$ permutations. This auxiliary result has no Lean verification.

## Arbitrary sets of rows for binary translations

Take a set $A$ of at least $2^{\alpha n}$ different $n$-bit words, where $\alpha>0$ is fixed. Let $B$ be an alternating bilinear map from pairs of $n$-bit words to $k$-bit words, with $k\le Cn$. For each $i\in A$ choose a domain $D_i$ of $k$-bit words. The [bilinear estimate](notes/bilinear-crossings.md) states that

$$
D_i\cap(D_j+B(i,j))=\varnothing\quad(i\ne j)
\quad\Longrightarrow\quad
\frac{1}{|A|2^k}\sum_{i\in A}|D_i|\longrightarrow0.
$$

The proof restricts the sets of rows and output words until the low rank Fourier terms satisfy a [moment bound](notes/alternating-moments.md). A [limit argument](notes/alternating-limits.md) then uses a Gaussian rotation to show that the average of the translated indicators cannot approach zero on a fixed positive fraction of the output words.

One application allows rows acting independently on each letter of a word by symmetries of a square. The list of rows can have arbitrary dependencies and repetitions. Its length need only grow as a fixed positive power of the number of words. More generally the result applies when the permutation group modulo its centre is elementary abelian of exponent at most two and both the state space and the quotient have size at most polynomial in the number of rows. These assumptions are absent in problem 810. The [twelfth review](review/bilinear.md) covers the three notes and [finite checks](outputs/bilinear-crossings.txt). These results have no Lean verification.

## How many rows can carry every mark?

On $q$ letters let $R(q)$ be the minimum number of permutations needed to mark every pair $(x,z)$ as $(x,P_i x)$ under the disjointness condition $P_iD_j\cap P_jD_i=\varnothing$ for $i\ne j$. The [counting argument and lattice construction](notes/marked-defect.md) give

$$
\left(\frac{191+\sqrt{118401}}{256}-o(1)\right)q
 \le R(q)\le q\exp\big(O(\sqrt{\log q})\big).
$$

The coefficient on the left exceeds $2.09$. With at most $2q$ permutations one can mark at most $203q^2/208+O(q)$ pairs. The note also gives an example in which filling missing pairs while keeping the old marks together in their rows would require a superlinear number of rows. The [thirteenth review](review/defect.md) checks the proofs and provides [independent tests](outputs/defect-review.txt).

For 810 it would suffice to cover a fixed positive fraction of the pairs using $O(q)$ rows for every sufficiently large $q$. The upper bound has an extra factor and the lower bound still permits linear growth. These results have no Lean verification.

## Dependent rows over a finite simple group

Take words of length $k$. Each letter of a word is acted on by a fixed nonabelian finite simple group $G$. A row specifies one label per letter from alphabets of bounded size. Each pair of rows specifies a permutation at each position using just the two labels there. The permutations must invert on reversing the pair and give the identity on the diagonal.

The [crossing theorem](notes/simple-crossings.md) gives a positive average overlap whenever the domains have positive average density, under two assumptions. After changing coordinates relative to a base row, the permutations at each position must generate $G$. Also, the probability of satisfying $m$ disjoint proper tests of one or two labels must decrease exponentially in $m$. The rows can have dependencies. For example, take blocks of any fixed length at least three, with the ordered product of the letters in each block equal to the identity.

The proof uses a [Fourier estimate for direct powers](notes/simple-powers.md) with arbitrary bounded scalar weights. A large operator norm would give an approximate subgroup whose coordinate relations contradict the tests. The proof and [finite checks](outputs/simple-crossings.txt) were the subject of the [fourteenth review](review/simple.md), including [independent calculations](outputs/simple-review.txt). The group generation condition can fail on restricting to fewer rows. Problem 810 has no corresponding group or test assumptions. This result has no Lean verification.

## Rectangles with a missing corner

Consider an $n$ by $n$ array with $O(n)$ colours, proper on its occupied cells $A$, in which every complete rectangle is rainbow. Start from two distinct cells of the same colour. If one of the opposite corners is occupied, the other is empty. The [selection theorem](team/810/obstruccion/giros_equilibrados.md) gives, for fixed $\epsilon>0$ and all sufficiently large $n$, at least $cn$ families of at least $|A|-\epsilon n^2$ such ordered rectangles each. Within a family no cell is repeated in any one of the four roles, and no ordered rectangle is used twice over all families. One may require the two equal-colour cells to have the same type under any fixed finite partition and forbid some $\gamma n^3$ rectangles in advance. Here $c,\gamma>0$ can depend on the parameters.

A [collision estimate](team/810/orquestador/prismas.md) allows a further requirement for a slowly growing number of families. For each empty corner, the occupied opposite corners matched to it can have distinct colours even in a second proper colouring. An empty cell can still be reused across families. The [fifteenth review](review/turns.md) checks both arguments. On one example of order ten, the [independent calculation](outputs/turns-review.txt) gives 37 as the maximum family size out of 40 occupied cells. The fractional optimum is $49201/1231$. The order of the error in the asymptotic result is unknown. These results have no Lean verification.

## Arbitrary lists on up to five symbols

Let $Q$ have one to five symbols and let $r\ge\exp(\alpha n)$ for any fixed $\alpha>0$. Choose $r$ permutations of $Q^n$, each acting separately in every position. The [five-letter theorem](notes/five-letters.md) gives
$$
   P_j D_i\cap P_i D_j=\varnothing\quad (i\ne j)
      \quad\Longrightarrow\quad
      \frac{1}{r|Q|^n}\sum_i |D_i|=o(1).
$$
The list can contain repetitions and the letters can be dependent. The earlier [rank argument](notes/tensor-rank.md) required a number of rows comparable to the number of states. This result also covers every fixed positive power of that number.

The proof follows the subgroups generated when fewer rows are used. It merges affine actions that have a common cyclic quotient and transfers translations to a bilinear map. A [weighted operator bound](notes/mixed-powers.md) handles the remaining noncommutative factors. An [extension of the moment and limit estimates](notes/mixed-alternating.md) allows the three primes to occur together. The [sixteenth review](review/five.md) covers these arguments and provides [independent checks](outputs/five-review.txt) in addition to the [author's checks](outputs/five-letters.txt). General permutations of a set of $5^n$ points can mix the positions. Nothing in problem 810 guarantees the separate actions used here. These notes have no Lean verification.

## Linear groups over growing finite fields

Let $`\mathop{\mathrm{GL}}_2(q)`$ act on any finite nonempty set $\Omega$. Take any list of elements $P_i$ and sets $D_i\subseteq\Omega$ with $P_jD_i\cap P_iD_j=\varnothing$ for all $i\ne j$. The [two-dimensional result](notes/linear-two.md) gives, for every fixed $\delta>0$,
$$
                 \#\{i: |D_i|\ge\delta|\Omega|\}=o_\delta(q)
$$
as $q$ grows through prime powers. It also applies to actions of the special linear group and both projective groups. In particular a list of at least $cq$ Möbius transformations has vanishing mean domain density for any fixed $c>0$.

For [affine maps](team/810/construccion/area_afin.md) a change of variables produces a determinant, and a large Fourier coefficient forces additive structure. For rows escaping all proper subgroups, [incidences on the projective line and on subfield cosets](notes/projective-incidence.md) control the [operator for paths of length 23](notes/projective-operator.md). The [seventeenth review](review/linear.md) examines these proofs. The [author's checks](outputs/linear-two.txt) enumerate matrices over fields of orders $4,9,25$. The [independent checks](outputs/linear-review.txt) include finite optimizations and the use of weights on individual paths. The original problem allows arbitrary permutations, which need not arise from these actions. This result has no Lean verification.

## Covering empty cells and controlling pairs of labels

For a properly coloured table as in the rectangle selection result, record the two row labels, two column labels, the colour shared by a diagonal and the two labels at the opposite corners. Label empty cells with symbols from a single auxiliary Latin square, disjoint from the original palette. The [seven-label result](team/810/orquestador/siete_letras.md) controls all 21 pairs of these labels at once. Within any one of the selected families, prescribing the values in any two of the seven positions leaves only a bounded number of rectangles.

Now suppose the occupancy masks tend in cut norm to a constant $p>0$. By allowing both opposite corners to be empty, we can [cover almost the whole board](team/810/obstruccion/giros_completos.md) with the opposite corners, with no repeats in the family. For every fixed $\epsilon>0$ the coverage is at least $(1-\epsilon)n^2$ for all large orders. There are at least $cn$ such families without repeating a same-colour diagonal pair, and [the pair bounds persist](team/810/orquestador/siete_completas.md). A local version covers regions of positive limiting density in a nonconstant limit.

The [eighteenth review](review/layers.md) checks the arguments, including a correction to [the description of an example of order 18](review/versions/giros_completos-input.md). The [independent calculation](outputs/layers-review.txt) exhibits a repeated colour after reassignment of the diagonal colours to opposite corners. A cell can also recur in several families. These restrictions leave the original problem open. The results have no Lean verification.

## Rows given by a fixed field formula

Suppose a single first-order formula over a finite field $\mathbb F_q$ describes the graph of a list of partial injections $P_i$, including the dependence on $i\in\mathbb F_q$. This includes bounded-degree polynomials in the two variables on rows where they are permutations. The sets $D_i$ can be arbitrary subsets of the domains. Write $M=\sum_i |D_i|$ and $e=\sum_{i,j}|P_i(D_j)\cap P_j(D_i)|$, with undefined evaluations omitted. The [crossing estimate](notes/definable-rows.md) gives
$$
                          M\ll q^{31/16}+\sqrt{q e}.
$$
The implied constant depends on the formula. Thus pairwise disjointness for distinct rows gives $M=O(q^{31/16})$. At fixed positive density there must be at least a constant times $q^3$ coincidences.

The proof uses [a partition from eight-step counts](notes/field-partitions.md) and [a formal curve through a generic point](notes/field-arcs.md). The [nineteenth review](review/fields.md) covers the three notes. The [author's checks](outputs/definable-rows.txt) compare exact walk counts. The [independent checks](outputs/fields-review.txt) include an example over five elements showing why the disjointness condition matters. On selecting part of a larger Latin square, the two coincident evaluations may be at unselected positions. The permutation reduction from the graph problem gives disjointness but does not guarantee a fixed formula. There is no Lean verification of these notes.

## Arbitrary selections from some definable partial Latin squares

For a symbol $z$ let $p_z$ take each of its rows to the corresponding column. Apply the partial map $(x,y)\mapsto(p_z^{-1}y,p_zx)$ to two cells using the same $z$. In [the walk condition](notes/two-swap-paths.md), almost all length-$l$ paths of these ordered pairs have at most $Cq^{l-4}$ paths with the same endpoints, counting exceptions on the scale $q^{4+l}$. The length and constant are fixed.

For a partial Latin square given by a fixed ring formula over $\mathbb F_q$ satisfying this condition, **any** selection of at least $\delta q^2$ cells has $\Omega_\delta(q^3)$ ordered pairs of distinct cells with equal symbol and both crossed cells selected. The implicit constant can depend on the family. The [pair tests](notes/field-triangles.md) use finite covers, and a [crossing estimate](notes/lifted-masks.md) accounts for arbitrary choices of the lifts. The [example with four swaps](notes/rational-swaps.md) has density tending to one half in every characteristic. Neither the definability assumption nor the walk condition has been established for the unrestricted question.

The [twentieth review](review/two-swaps.md) includes the correction about uniform fibre sizes. The [author's checks](outputs/two-swaps.txt) compute the Jacobian determinant by interpolation and count paths in two ways. The [independent checks](outputs/two-swaps-review.txt) include finite covers and singular paths. These notes have no Lean verification.

## Tournaments, cycles and group labels

The [tournament argument](team/810/construccion/torneos_equilibrados.md) prescribes all the directions between a fixed number of cells of one colour. A family of such patterns almost covers the marked cells in each specified diagonal role in [the construction of permutations preserving the colours](team/810/construccion/ordenes_marcas.md). Under extra assumptions on the limiting density the [tile selection](team/810/obstruccion/mosaicos.md) and [powers of one permutation](team/810/obstruccion/potencias_giros.md) allow several steps to cover the same set of holes. A [random restriction](team/810/obstruccion/giros_escasos.md) imposes conditions on three label differences at once. These patterns leave open how often a hole can be used across different families.

A [recurrence lemma for finite groups](team/810/construccion/recurrencia_diamantes.md) gives a different obstruction. When the rows are identified with a group, only $o(n^2)$ marked cells can have their displacements to holes in their own column partitioned into a bounded number of product-free sets. [A rank argument](team/810/construccion/tipos_de_ciclos.md) treats masks determined by the cycle types of permutation quotients under a growth assumption. The [twenty-first review](review/tiles.md) covers the seven notes and separates an additional observation by the reviewer. The [finite checks](outputs/tiles-review.txt) use integer and rational arithmetic. These results have no Lean verification.

## Arbitrary lists of lines and projective transformations

Let $p$ tend to infinity through primes. On a square with both axes labelled by $\mathbb P^1(\mathbb F_p)$, assign each of $O(p)$ colours a projective transformation $p_z$. Choose any subset of its graph $y=p_z x$ as the cells of that colour, with at most one colour per cell. If every filled rectangle is rainbow, [the number of selected cells](notes/projective-swaps.md) is $o(p^2)$. The same conclusion holds on the affine board for arbitrary lists of lines, including horizontal and vertical lines. Both the list and the selection can depend on $p$. The general problem allows colour matchings that need not admit such coordinates.

The [mixing argument](notes/projective-pairs.md) separates a case governed by cross ratios. The affine case uses estimates for [scalars preserving small sumsets](notes/scalar-stabilizers.md), [the spectrum of the swap](notes/affine-spectrum.md) and [the invariant frequencies](notes/affine-invariants.md). A [weighted recurrence argument](notes/phase-return.md) handles the character tests in both cases. The [twenty-second review](review/projective-swaps.md) covers the six notes. The [author's checks](outputs/projective-swaps.txt) and [independent checks](outputs/projective-swaps-review.txt) include finite Fourier sums and weighted counts. These results have no Lean verification.

## Repeated swaps, pairs of holes and recolouring

For any putative dense family, a [single residual matrix](team/810/orquestador/recurrencia_intercambios.md) with vanishing cut norm must give a negative crossing average of fixed size. Its product on four corners correlates with every fixed even power of the simultaneous swap. The [example with alternating forms](team/810/orquestador/dispersion_alternante.md) shows that the negative average can persist even when long paths spread out and there are few octahedra. This example has forbidden rectangles. Under extra hypotheses on the singular values of the mask and the sizes of the colour classes, a [rank estimate](team/810/orquestador/rango_huecos.md) forces many linearly independent rows in the matrices recording pairs with both crosses empty.

A [count by entropy](team/810/obstruccion/entropia_giros.md) shows that most of the large families of turns considered there give many conflicts under recolouring, even on large subfamilies. It leaves open exceptional choices. The [twenty-third review](review/modes.md) checks these four notes and the sharp coefficient $3$ in [Section 9 of the previous report on turns](review/tiles.md). The [independent checks](outputs/modes-review.txt) include a counterexample to an intermediate bound in the [original entropy argument](review/versions/entropia_giros-input.md). The corrected argument proves the stated estimate. These results have no Lean verification.

## Return criteria for general labels

For two marks of the same colour compare each crossed cell with the mark in its column. The [finite criterion](team/810/orquestador/retorno_por_tipos.md) concerns equality of the two labels. The [metric criterion](team/810/orquestador/retorno_metrico.md) uses distances in a fixed compact doubling metric space. It gives a positive lower bound for a weighted count when these two distances agree to any prescribed tolerance within boundedly many types and the other hypotheses of the theorem hold.

Applied to phases, this separates two tasks. The phases must detect the crossing correlations left over after averaging, and their distances must agree on enough marks. No such family has been found for arbitrary tables. The [twenty-fourth review](review/returns.md) checks both arguments, including the uniformity of the mass in the phase application. The [author's checks](team/810/orquestador/verifica_retorno.out) and [independent checks](outputs/returns-review.txt) use finite examples. These notes have no Lean verification.

## Sums of column masks

In a proper rainbow table with $n$ rows and $O(n)$ colours, choose $m$ columns of density at least a fixed $\delta>0$. Write $v_y$ for the column of the occupancy matrix, over any field. There are $O(m^2\log^2(2m))$ ordered quadruples of indices with $v_i+v_j=v_k+v_l$. The [quotient estimate](team/810/orquestador/energia_por_cocientes.md) uses the bound on the number of these vectors in any affine subspace. A [sampling argument](team/810/orquestador/energia_hamming.md) also controls equalities on a random set of rows. These necessary conditions leave positive density open.

The [twenty-fifth review](review/energy.md) checks both arguments, with corrections concerning transposition and repeated tuples. The [quotient tests](team/810/orquestador/verifica_energia_cocientes.out), [sampling tests](team/810/orquestador/verifica_energia_hamming.out) and [independent tests](outputs/energy-review.txt) use finite examples. These notes have no Lean verification.

## Conditional return in fixed characteristic

The [affine proposition](notes/affine-limits.md) deals with arbitrary selections on distinct affine graphs over extensions of a fixed prime field, under a spectral hypothesis on the simultaneous swaps and a hypothesis on the slopes. It gives a positive proportion of ordered pairs with two occupied crosses. A phase indexed by a linear map can be paired with a different phase for each slope. The [rank estimates](notes/affine-rank.md) separate those phases from the ones that can be predicted on the graph of the map. The [probability argument](notes/conditional-return.md) uses maximal inequalities to preserve positivity at marks while changing the projection.

The [twenty-sixth review](review/conditional.md) checks the three notes, with a clarification about the normalization of pairs. The [author's checks](outputs/affine-limits.txt) and [independent checks](outputs/conditional-review.txt) include finite examples in which truncating the projections too soon fails. These notes have no Lean verification.

## Counting pairs for affine reflections

Let $K$ be the field of order $k^2$ in fixed characteristic, with $\bar X=X^k$. For any finite vector space $W$ over $K$, label both axes by $K\oplus W$ and consider the maps
$$
          (X,u)\longmapsto(-\lambda\bar X+c,\lambda u+d),
   \qquad \lambda\bar\lambda=1,\quad c=\lambda\bar c,\quad d\in W .
$$
For $k\to\infty$ the [reflection proposition](notes/affine-reflections.md) forces $\gg n^3$ ordered pairs of distinct marks on a common map with both crossed cells marked, at positive overall density on the board of side $n=k^2|W|$. Each cell may be marked only once. The proof uses a [box estimate for the rotation group](notes/rotation-box.md) and [Ziegler's proof of the inverse theorem for three dependent directions](https://arxiv.org/abs/2612.23315v2).

The [twenty-seventh review](review/rotations.md) checks both notes after four clarifications about energy, approximation and normalization. The [author's checks](outputs/affine-extensions.txt) and [independent checks](outputs/rotations-review.txt) include finite fields of even and odd characteristic. These notes have no Lean verification.

## Arbitrary selections on lines over all finite fields

Let $q\to\infty$ through any prime powers. In a partially filled square indexed by $\mathbb F_q\times\mathbb F_q$, suppose each of $O(q)$ symbols is supported on part of an affine line in these common coordinates. The [line theorem](notes/affine-extensions.md) gives $o(q^2)$ occupied cells if every filled rectangle is rainbow. Both the characteristic and the extension degree may grow. Each symbol can use an arbitrary subset of its line.

A local tetrahedron argument rules out large additive energy even among the intercepts at a single slope. The [growing characteristic argument](notes/affine-high.md) handles the remaining invariant frequencies, complementing the [fixed characteristic argument](notes/affine-limits.md). The [twenty-eighth review](review/lines.md) checks both new notes after a clarification about measurable projections. The [author's checks](outputs/affine-high.txt) and [independent checks](outputs/lines-review.txt) include finite Fourier and torus tests. This theorem has no Lean verification. General colour classes need not be supported on lines.

## Signed permutations and polynomial phases

Let $q_1,\ldots,q_r$ be permutations of $N$ states. Suppose signs $s_{zi}$ and $A(i,y)$ satisfy
$$
      s_{zi}A(j,q_i z)=-s_{zj}A(i,q_j z)
                \qquad(i\ne j,\ \text{all }z).
$$
For large $N$ one has $r\le N-cN/\log^2 N$ with an absolute $c>0$. The [entropy argument](team/810/construccion/antisimetria_completa.md) treats partial injections. The [expansion argument](team/810/construccion/expansion_por_choques.md) handles collisions between indices at each state. There is also a [tournament proof for double fibres](team/810/construccion/fibras_dobles.md) under additional assumptions. The result still permits $r$ to be a small positive fraction of $N$. The signed equation is stronger than excluding two occupied crosses.

A [separate return lemma](team/810/construccion/recurrencia_polinomica.md) allows a different bounded-degree polynomial phase at each point of a dense subset of a finite abelian group. A positive fraction of pairs return to the values of both phases within any fixed tolerance. This rules out certain descriptions of the mask. The [calculation with two conjugate actions](team/810/construccion/cajas_conjugadas.md) explains the difficulty with using an inverse theorem for commuting translations here.

The [twenty-ninth review](review/signs.md) includes the revisions, [independent checks](outputs/signs-review.txt) and hashes of the five notes. These statements have no Lean verification.

## Projective transformations over arbitrary finite fields

Let the rows and columns both be copies of the projective line over a field of order $q$. Suppose the cells of each symbol lie on the graph of a projective transformation in these common coordinates. A [rainbow selection](notes/projective-extensions.md) with $O(q)$ symbols occupies $o(q^2)$ cells. Both the characteristic and the extension degree may vary. Each symbol may use a bounded number of graphs. One can also allow semilinear transformations if the total list of field automorphisms has bounded size.

The proof treats a quadratic subfield by finding a large sublist with two prescribed images. For involutions with a nontrivial field automorphism it keeps conjugate characters together. See the [thirtieth review](review/extensions.md), [finite field computations](outputs/projective-extensions.txt) and [independent checks](outputs/extensions-review.txt). This restricted theorem has a written proof only. The Lean project covers the general density bound.

## Independent inputs and repeated patterns of symbols

Let $H$ be a partial Latin square with each part of size at most $n$. Write $O(H)$ for the number of ordered pairs of rectangles with the same four symbols in the same positions, allowing degeneracies. Give three readers independent inputs $a,b,c$. Each reader sees a different pair of inputs and may also use private randomness. Given either input, the chance of any particular output must be at most $1/n$. If $\beta$ is the supremum of the probability of reading a triple of $H$, then
$$
                   \beta^8\le O(H)/n^5\le\beta .
$$
The [proof](team/810/orquestador/lecturas_triangulares.md) uses three duplications in one direction and roots a pair of rectangles at one cell in the other. The [entropy inequality](team/810/orquestador/entropia_triangular.md) quantifies the cost of using dependent inputs, including for large powers of a table. These results restrict an approach to finding a repeated diagonal. They leave open how to find the required readings on an arbitrary dense board.

The [thirty-first review](review/readings.md) discusses which hypotheses are needed and extends an equality example to nonabelian groups. See the [independent checks](outputs/readings-review.txt). These notes have no Lean verification.

## How many colourings can a dense support admit?

Fix a set of $a\ge\delta n^2$ occupied cells and one palette of at most $Cn$ colours. The number of proper colourings with rainbow full rectangles is at most
$$
                      n^{a/2}\exp(-\omega(n^2)).
$$
The [entropy bound](team/810/orquestador/entropia_soporte.md) also handles random assignments with a subcubic expected number of conflicts, counting pairs in one row or column. Its [matrix estimate](team/810/orquestador/dispersion_colores.md) quantifies the concentration of random laws on cells. In the [mixed version](team/810/construccion/dispersion_mixta.md) one sample can come from a single matching. These bounds allow the existence of an individual colouring.

Separately, [short lists](team/810/construccion/lista_de_letras.md) improve the loss in the opposite-sign model to order $N/\log N$. Exact opposition still imposes an extra hypothesis. The [thirty-second review](review/dispersion.md) records the corrections and the [independent checks](outputs/dispersion-review.txt). The new statements have written proofs only.

## Selections on ternary words

Let $n=3^k$. Each of $O(n)$ symbols may occupy any subset of the graph of a permutation of words acting separately on the $k$ letters. For every position the permutation of the three letters is arbitrary. There is no independence hypothesis and only marked cells have to be disjoint. The [theorem](notes/ternary-words.md) gives $o(n^2)$ occupied cells when every full rectangle is rainbow.

First, the [translation lemma](notes/rich-translations.md) bounds the number of translations with a fixed positive proportion of marks in each graph. The [Fourier estimate](notes/ternary-spectrum.md) allows many pairs of signs to agree identically. Random restriction then removes Fourier terms on bounded nonempty sets of positions and distinguishes the bilinear phases that can survive a swap. The [thirty-third review](review/ternary.md) records two clarifications and compares the [finite checks](outputs/ternary-words.txt) with [independent tests](outputs/ternary-review.txt). The proof is written, with no Lean formalization of this restriction.

## A sharper error term for arbitrary colourings

The [logarithmic potential](notes/color-potential.md) tracks how often each colour appears in a part of the row partition. A refinement must increase the mean square row average, reduce the potential, or do both in a way quantified by a product inequality. The required tower height for an error $1/K$ in the graph density drops from $17CK$ to order $\sqrt{CK\log(2K)}$. The [comparison table](outputs/color-potential.txt) uses rational bounds on the logarithm and records the different seeds through the inverse tower heights.

The [thirty-fourth review](review/potential.md) checks the argument and [small examples](outputs/potential-review.txt). The proof of the round lemma needs both hypotheses on the initial partition. The [revised article](paper/two-potentials.pdf) and the [formal proof](lean/README.md) give the bound for arbitrary colourings, including those with adjacent edges of the same colour. The [thirty-fifth review](review/two-potentials.md) compares the paper with the Lean statements and includes an independent finite checker. The leading coefficient $1/4$ is unchanged.

## Approximate rank in small families of columns

In a proper rainbow table with $n$ rows and at most $Cn$ colours, consider any $s$ columns each containing at least $\delta n$ entries. The [window estimate](team/810/obstruccion/energia_ventanas.md) shows that the rank of an approximation to their occupancy matrix over any field, with $o(ns)$ errors, must be $\omega(\log s)$ as $s$ grows. It also bounds the number of ordered quadruples of these columns whose binary sum has Hamming weight at most $\eta n$ by $O_{\delta,C}((\eta+1/s)^c s^3)$ for some $c>0$ and all sufficiently small $\eta$.

A [symmetric example](team/810/obstruccion/simetria_ventanas.md) has asymptotically one quarter of $n^2$ edges and few conflicting pairs in every colour class. It violates the exact condition. Even after changing $o(n^2)$ adjacencies, no recolouring of this example with $O(n)$ colours can meet the condition. The [thirty-sixth review](review/windows.md) records the corrections and [independent finite tests](outputs/windows-review.txt). Finding the required low-rank families of columns in arbitrary dense graphs remains open.

## A sharper excess bound and a restriction on block patterns

The [clipping argument](notes/clipped-frequencies.md) applies to all tables in the question, including those with repeated colours within a row. At fixed $C$, the positive part of $|E(G)|/n^2-1/4$ is $O(\exp(-c\sqrt{\log^* n}))$. At each fixed excess $\epsilon>0$ the lower bound on the number of colours becomes $n\exp(c_\epsilon\log^* n)$ for large $n$. This refinement is separate from the article and the Lean theorems. It leaves the entire interval $0<\epsilon\le1/4$ undecided in problem 810.

The [complementary rectangles argument](team/810/construccion/rectangulos_locales.md) excludes a dense selection when each block of the test mask consists of two complementary rectangles, with the dimensions specified in the note. With only one rectangle per block, a product construction would already include the general problem. The [thirty-seventh review](review/clipping.md) covers both notes and gives [independent finite checks](outputs/clipping-review.txt).

## A variational estimate with logarithmic tower height

The [variational argument](notes/variational-bound.md) proves a simultaneous estimate. Take $c=2^{-52}$ and $L=\log^* n$. For all sufficiently large $n$, at most $n\exp(cL)$ colours imply

$$
 e(S,U)\le |S||U|/2+\exp(-cL)n\sqrt{|S||U|}.
$$

In particular the excess above $1/4$ in the number of edges divided by $n^2$ is at most $\exp(-cL)/2$. The maximization chooses column weights and a scale for the excess at each round of the partition argument. The [thirty-eighth review](review/variational.md) includes [exact tests](outputs/variational-review.txt) of an example with 90 rows and 81 certified block optima among the checks. The [numerical experiment](experiments/variational_bound.py) uses a separate iterative method. The proof is in this note, outside the article and the formalized estimates. The question below the threshold is open.

</details>

## Reproduction

Run these commands from this problem directory. The mathematical proof is independent of the experiments.

| Task | Command | Requirements |
| --- | --- | --- |
| Compile and replay formal proofs | `cd lean && lake exe cache get && bash check.sh` | [Elan](https://lean-lang.org/install/) |
| Check the integer counts and examples | `bash experiments/reproduce.sh` | Python 3 and NumPy |
| Run just the referee's exhaustive check | `python3 -B review/referee-1-check.py` | Python 3 with assertions enabled |
| Reproduce the checks for the additional notes | `bash experiments/reproduce-notes.sh` | Python 3 and NumPy |
| Check the block identities independently | `python3 -B review/blocks-check.py` | Python 3 with assertions enabled |
| Check the octahedron and trace counts independently | `python3 -B review/octahedra-check.py` | Python 3 with assertions enabled |
| Check the unequal sizes and weights independently | `python3 -B review/unbalanced-check.py` | Python 3 with assertions enabled |
| Check the swap lists and palette estimates independently | `python3 -B review/swap-lists-check.py` | Python 3 with assertions enabled |
| Check the box norms and defect examples independently | `python3 -B review/box-check.py` | Python 3 with assertions enabled |
| Check tournament cycles and induced matchings independently | `python3 -B review/cycles-check.py` | Python 3 with assertions enabled |
| Check the uniform tournament bound independently | `python3 -B review/gap-check.py` | Python 3 with assertions enabled |
| Check product crossings and the theta certificates independently | `OPENBLAS_NUM_THREADS=1 python3 -B review/product-check.py` | Python 3 and NumPy |
| Check the cube and information arguments independently | `python3 -B review/entropy-check.py` | Python 3 with assertions enabled |
| Check the marked permutation constructions independently | `python3 -B review/marked-check.py` | Python 3 with assertions enabled |
| Check the bilinear and moment calculations independently | `python3 -B review/bilinear-check.py` | Python 3 with assertions enabled |
| Check the bounds on the number of rows independently | `OPENBLAS_NUM_THREADS=1 python3 -B review/defect-check.py` | Python 3 with assertions enabled |
| Check the simple group estimates independently | `OPENBLAS_NUM_THREADS=1 python3 -B review/simple-check.py` | Python 3 with assertions enabled |
| Check rectangle selection and colour collisions independently | `python3 -B review/turns-check.py` | Python 3 with assertions enabled |
| Check the five-letter argument independently | `python3 -B review/five-check.py` | Python 3 with assertions enabled |
| Check the finite-field arguments independently | `python3 -B review/linear-check.py` | Python 3 with assertions enabled |
| Check the coverage and pair bounds independently | `python3 -B review/layers-check.py` | Python 3 with assertions enabled |
| Check the arguments for definable rows independently | `python3 -B review/fields-check.py` | Python 3 with assertions enabled |
| Check the simultaneous swaps independently | `python3 -B review/two-swaps-check.py` | Python 3 with assertions enabled |
| Check the group recurrence and tournament patterns independently | `python3 -B review/tiles-check.py` | Python 3 with assertions enabled |
| Check the projective and affine identities independently | `python3 -B review/projective-swaps-check.py` | Python 3 with assertions enabled |
| Check the modes, ranks and recolourings independently | `python3 -B review/modes-check.py` | Python 3 with assertions enabled |
| Check the finite and metric returns independently | `python3 -B review/returns-check.py` | Python 3 with assertions enabled |
| Check additive ranks and finite projections | `python3 -B experiments/affine_limits.py` | Python 3.10+ with assertions enabled |
| Check conditional return independently | `python3 -B review/conditional-check.py` | Python 3.10+ with assertions enabled |
| Check the joint translation law and circle characters | `python3 -B experiments/affine_extensions.py` | Python 3 with assertions enabled |
| Check rotations and reflections independently | `python3 -B review/rotations-check.py` | Python 3 with assertions enabled |
| Check the tetrahedra and torus identities | `python3 -B experiments/affine_high.py` | Python 3 with assertions enabled |
| Check the finite field line argument independently | `python3 -B review/lines-check.py` | Python 3 with assertions enabled |
| Check the signed equations and polynomial phases independently | `python3 -B review/signs-check.py` | Python 3.10+ with assertions enabled |
| Check projective maps and twists | `python3 -B experiments/projective_extensions.py` | Python 3 with assertions enabled |
| Check the projective argument over extensions independently | `python3 -B review/extensions-check.py` | Python 3.10+ with assertions enabled |
| Check the reading and entropy bounds independently | `python3 -B review/readings-check.py` | Python 3.10+ with assertions enabled |
| Check the dispersion and list estimates independently | `python3 -B review/dispersion-check.py` | Python 3.10+ with assertions enabled |
| Check the ternary identities | `python3 -B experiments/ternary_words.py` | Python 3 with assertions enabled |
| Check the argument for ternary words independently | `python3 -B review/ternary-check.py` | Python 3.10+ with assertions enabled |
| Compare the explicit thresholds | `python3 -B experiments/color_potential.py` | Python 3 with assertions enabled |
| Check the two-potential inequality independently | `python3 -B review/potential-check.py` | Python 3.10+ with assertions enabled |
| Check the window estimates independently | `python3 -B review/windows-check.py` | Python 3.10+ with assertions enabled |
| Check frequency clipping and the convexity bounds | `python3 -B experiments/clipped_frequencies.py` | Python 3 with assertions enabled |
| Check the two complementary rectangles in small blocks | `python3 -B team/810/construccion/verifica_rectangulos.py` | Python 3 with assertions enabled |
| Check the clipping and block arguments independently | `python3 -B review/clipping-check.py` | Python 3.10+ with assertions enabled |
| Run numerical checks on the optimizer | `python3 -B experiments/variational_bound.py` | Python 3 with assertions enabled |
| Check the variational bound independently | `python3 -B review/variational-check.py` | Python 3.10+ with assertions enabled |
| Check the energy estimates independently | `python3 -B review/energy-check.py` | Python 3 with assertions enabled |
| Repeat the optional numerical theta search | `OPENBLAS_NUM_THREADS=1 python3 -B experiments/permutation_theta.py {2..12}` | Bash, NumPy, SciPy and Clarabel 0.11.1 |
| Typeset the revised article | `python3 paper/build.py` | latexmk, pdfLaTeX with Latin Modern, reportlab and pypdf |
| Typeset the original paper | `python3 paper/build.py rainbow` | latexmk, pdfLaTeX with Latin Modern, reportlab and pypdf |

The experiments were run with Python 3.12 and NumPy 2.3.5. The PDFs use ReportLab 4.4.9 and pypdf 6.21.4 for running headers and footers. The source also compiles directly with pdfLaTeX. The [exact output](outputs/referee-1.txt) covers 115,975 small tables up to colour renaming, 53,005 tests of legal tables with row partitions, multiplicity boundary cases and 33,867 labelled simple graphs. Floating-point eigenvalues in [crosses.txt](outputs/crosses.txt) are exploratory.

The [numerical theta search](outputs/permutation-theta.txt) suggested the certificate. The proof does not depend on its output or the accuracy of the solver. This exploratory search falls outside the ninth review.

## Research materials

- [Research log](RESEARCH.md) and [team assignments](AGENTS.md) record the search in Spanish. [Source instructions](sources/README.md) give the pinned catalogue revisions. Third-party paper caches and build dependencies are omitted.
- [Team notes](team/810/PLAN.md) and [operator experiments](notes/operator.md) record approaches to the full problem. They include preliminary claims, failed attempts and unresolved questions. Each review covers the files it names. The formal proof is independent of these notes.
- [The first report](review/referee-1.md), [its test program](review/referee-1-check.py) and [the follow-up](review/referee-1-followup.md) document what was checked. The [first draft](review/versions/referee-1-input.tex) is preserved to identify the exact review input. Historical copies in `review/versions/` retain the original bytes for checksum verification. Their relative links refer to the directories of the source notes.
- [Permutations](notes/commutators.md) and [orientations](notes/orientations.md) give two approaches to the full statement. [The column experiment](review/columns.md) explains why one density amplification fails. The other working notes in `notes/` are exploratory unless explicitly covered in a report.
- The initial screening also covered other problems. Files named `carry_check`, `hall_ideas`, `644` and `rosen` belong to that preliminary search.
