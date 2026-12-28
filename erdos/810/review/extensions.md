# Independent review of projective transformations over arbitrary finite fields

28 December 2026. Internal AI reviewer `/root/review_extensions`. I received the manuscript without the research conversation or a suggested verdict.

**Verdict.** I accept the theorem in [projective-extensions](../notes/projective-extensions.md) at the hash below. I compared the revised text with the [input](versions/projective-extensions-input.md) and checked both clarifications. I have no outstanding objections.

The [formal statement of Erdős 810](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean) asks for one $\epsilon>0$ and examples at **every sufficiently large** $n$, with at least $\epsilon n^2$ edges and at most $n$ colors. It covers arbitrary simple graphs and all four-cycles, including those with chords. Here the two vertex classes are copies of one projective line. In common coordinates each symbol is supported on part of the graph of a projective transformation. With $O(q)$ symbols the theorem gives $o(q^2)$ occupied cells, allowing both characteristic and extension degree to vary. No reduction of general colorings to these coordinates has been established. This is a restricted result. I make no finding on priority or formal verification.

Splitting a symbol among a bounded number of graphs preserves every rainbow rectangle and keeps the palette linear. If the total number of distinct field automorphisms in semilinear maps is bounded, separate the lists by automorphism and change the row coordinate on each list. This reasoning does not cover a growing number of automorphisms.

## Mixing over extensions

I checked the changes needed in [the one- and two-factor argument](../notes/projective-pairs.md). Write $S=\operatorname{PSL}_2(E)$ and $s=|E|$. The deletion step needs power bounds on intersections of distinct subgroups within each family, a proper normalizer for each member and only $o(1)$ for the original law on arbitrary proper cosets. A bounded number of additional families still gives a bounded convolution length and a fixed positive exponent. In the product use preimages in one factor at a time.

I checked [Giudici, Theorems 2.1 and 2.2 and Lemma 2.3](https://arxiv.org/abs/math/0703685v1), including the two classes for an odd square field. The [subfield embedding argument](../notes/projective-operator.md) justifies conjugating inside the full projective group. For fixed $k$ the proper subfield of index $k$, when it exists, is unique. Its projective group is the fixed subgroup of Frobenius, as seen by normalizing the first nonzero matrix entry to one. For two distinct conjugates the associated $z_g$ differ. An element fixed by both twisted Frobenius maps commutes projectively with $z_{g'}z_g^{-1}$. A lift of this relation allows only multipliers whose square is one by determinants. The linear centralizer is the algebra spanned by the identity and the nonscalar lift, using a cyclic vector. Each nonempty coset intersection with $S$ remains one coset of the intersected subgroup. Thus the first family controls the new intersections up to a factor two. Nontrivial proper subgroups have proper normalizers by simplicity. For $k>6$ the projected atom estimate gives $O(s^{3/k-1})=O(s^{-4/7})$ on each relevant coset, also after convolution and restriction. No union bound over the subfields is needed.

For the representation bound, a nontrivial irreducible of $S$ contains a nontrivial character of the translations on restriction, by simplicity. Its orbit under the square dilations has size at least $(s-1)/2$ since $x\mapsto(a-1)x$ is onto for $a\ne1$. This argument works for noncyclic additive groups. [Breuillard, Green and Tao, Theorem 2.3](https://arxiv.org/abs/1005.1881v1) applies to the full preimage of a generating approximate group in $\operatorname{SL}_2(E)$ with constants independent of $E$. The kernel argument in the product still gives $\gg s^2$ conjugates of a nonidentity element by the same centralizer bound. The level-set argument uses [Tao, Theorem 5.4, (ii) to (iv)](https://arxiv.org/abs/math/0601431v3) on $D^{-1},D$, with polynomial losses. I found no remaining use of primality.

## The two alternatives

From positive density and a linear palette one obtains $\asymp q$ symbols with $\gg q$ marks each. Repeated supporting maps have bounded multiplicity among them by disjointness. Retaining one per map and then restricting to any positive fraction keeps the necessary density. Choosing the more frequent determinant class and translating on the left preserves the coset hypothesis. The square of the swap average uses $(p_j^{-1}p_i,p_jp_i^{-1})$. Conditioning on $i$ gives the marginal bounds. The joint law is symmetric by exchange of indices.

A heavy proper coset must project onto both factors, so simplicity forces its subgroup to be an automorphism graph. Fixing an index can conjugate the graph, which remains a graph. Dividing the selected pairs on the left by $(p_0^{-1},p_0)$ gives $p_0^{-1}p_z=\alpha(p_0p_z^{-1})$. Hence $\beta=\operatorname{Ad}(p_0)\circ\alpha$ takes $h_z=p_zp_0^{-1}$ to $h_z^{-1}$. These elements generate $S$ since a positive fraction cannot be trapped in a proper coset. Thus $\beta^2=1$. The permutation of Sylow subgroups implements $\beta$ and has square one. After normalizing three points it preserves the translations and the square dilations. Additivity extends the multiplicative identity from squares to all elements using $a=((a+1)/2)^2-((a-1)/2)^2$ in odd characteristic. In even characteristic squaring is bijective. This proves semilinearity with field component of order dividing two.

For independent mixing, the [two Cauchy inequalities](../notes/two-swap-paths.md) only require the bijections and bounded weights here. Self-adjointness converts the squared norm into a pairing with $T^2$. Transitivity suffices for the row projection. On writing $c=\mathbb E c+c_0$, the mixed term in the squared correlation averages to zero and the remaining centered term is bounded by $2\|c_0\|_2^4/(s-1)$ by Schur orthogonality. Fixing one row and one column bounds the average of $|\mathbb E c|^2$ by the cut norm. The [constant-phase criterion](../notes/phase-return.md) applies because $r\asymp n$, the marks are disjoint and the estimate is uniform on subsequences. For distinct marked rows a repeated diagonal with both crosses occupied is forbidden, leaving at most $1/n$.

**Clarification checked.** The [linked pair calculation](../team/810/obstruccion/mezcla.md) defines a cut norm using sets. That convention can require a factor four at the fixing step. I asked the author to specify the convention here. The revised definition uses separate complex multipliers of modulus at most one, as in the phase criterion, so the stated factor one holds.

## Concentration on a subfield

A proper subfield of size $s$ supporting $\gg q$ distinct projectivities requires $q=s^2$ or $s^3$ eventually by the order $s^3-s$. Removing the small line costs at most $O(s)$ marks per map.

In degree three the fixed point equation makes the action on the complement free, and the orders coincide. Choose the unique group element sending a base point to each point of the orbit. Then the graph symbol at $(x,y)$ is determined by $yx^{-1}$. Inverting rows and interchanging the two sides gives the correct product order for [Solymosi, Theorem 5](https://arxiv.org/abs/1309.0133v1). That theorem supplies four selected cells with equal diagonal products in an arbitrary finite group. The same application in the full-field torus cases is valid on the regular orbits of size $q-1$ and $q+1$.

In degree two the affine subgroup over $E$ acts regularly on the complement by the basis description. The two conjugate eigenlines in a point stabilizer give a matrix over $E$ with determinant $u^{s+1}$ for every $u\in F^\times$. The norm is onto. In particular both square classes **in $E$** occur in odd characteristic, so $S$ remains transitive. All proper subgroups outside the point-stabilizer case have order $O(s^{3/2})$ by the classification. Any heavy prescribed point image instead gives the [affine theorem](../notes/affine-extensions.md) on $F$ after sending the two points to infinity. Empty rows and columns may be restored.

In the automorphism case, after fixing $a$ only $o(r)$ maps have $h_z(a)=w(a)$. Some other value $b$ occurs $\gg s$ times by averaging. From $h_z^{-1}(b)=a$ one gets $h_z(wb)=wa$, with distinct inputs and distinct outputs. Sending those pairs to $0,\infty$ separately makes the maps dilations by distinct elements of $E^\times$. The retained maps still have $\gg q$ marks each. Their multipliers $B$ satisfy $|BB|\le s-1=O(|B|)$ and $|B|\to\infty$. The [local translation lemma](../notes/affine-extensions.md) in $F^\times$ gives $o(|B|(q-1))$ marks, a contradiction even though $|B|/q\to0$. This step needs only the action of $w$ on the small line.

## Diagonal mixing and return

Over the full field, $p_z=wh_z$ has square one and $p_jp_i=h_j^{-1}h_i$. Conditioning again gives the required bounds for this symmetric law on $S$. I checked the [cross ratio calculation](../notes/projective-swaps.md) for variable characteristic. Sharp triple transitivity of the full group gives each cross ratio equally often on distinct quadruples. In odd characteristic the determinant sign splits each orbit in two. The signed Fourier coefficient uses the quadratic twist in just one inner sum and is bounded by $\sqrt{a_\chi a_{\chi\chi_2}}+O(1/q)$. In characteristic two there is only the ordinary coefficient. In both cases $\sum_\chi a_\chi\le2$ by orthogonality with the zero extension used in the formula. Thus the maximum tending to zero suffices after squaring and summing. The $O(1/q)$ error per coefficient for exceptional coordinates and normalization also has squared sum $O(1/q)$.

If $M\overline M=kI$, then $\lambda=k/\det M$ and $\overline M=\lambda\operatorname{adj}M$. Direct substitution gives (3), including its minus sign. Deleting a possible identity, then the poles, infinite rows and fixed points, costs $O(q^{3/2})$ marks in total. The unchanged mask still contains all retained marks. For the [metric phase criterion](../team/810/orquestador/retorno_metrico.md), each marked cell has probability at most $1/r=O(1/n)$ by disjointness. The retained mass is bounded below independently of every phase list and precision.

Record each witnessing phase together with its companion under $\sigma$, counting repetitions in pairs. A failed cut test gives the same lower bound on the energy increment under that refinement and the sum of the boundary allowances stays bounded by indexing every added coordinate. Trivial characters pad the list to fixed dimension. The isometry that permutes companions and multiplies by $g(-1/\lambda)$ fixes the diagonal labels and exchanges the two numerators. The reverse triangle inequality gives the required comparison on pairs of the same type. Each marked row has at most one partner with zero numerator, giving exceptional mass $O(1/q)$. This justifies using closed lists in the criterion. It gives a positive lower bound for the crossed count, contrary to the rainbow upper bound.

## Reproduction and attempts at falsification

I inspected the [author's script](../experiments/projective_extensions.py) and wrote [separate tests](extensions-check.py) using Python 3.12.14 and the standard library. The tests construct finite fields by searching for primitive companion matrices and enumerate projectivities by their poles. Both commands reproduced their outputs byte for byte.

```sh
python3 -B experiments/projective_extensions.py | cmp - outputs/projective-extensions.txt
python3 -B review/extensions-check.py | cmp - outputs/extensions-review.txt
```

**Clarification checked.** The author's program checks constancy of the multiplier on retained pairs with nonzero numerator. It does not derive its value from $M$. I requested that distinction, which now appears in the final paragraph. My [independent run](../outputs/extensions-review.txt) also computes $\lambda$ and checks (3) on all finite inputs, including zeros and poles.

* For subfields of indices two through six the tests intersect the base subgroup with stabilizers of 50,948 other sublines over nine field pairs. Both linear signs occur in 34 intersections. In cubic actions reversing the product order fails in 18 of 36 and 456 of 576 cells. In quadratic actions the Schur projection identity and estimate passed 4,375 sign tests.
* Over fields of orders $4,8,9,16$ the tests include all pairs $w,p$ of semilinear permutations with square one, the same field component and $h=wp\in S$. They check 1,168,304 second images with $h(a)\ne w(a)$ and the resulting distinct dilations. Omitting the output conjugation in the graph equation fails in 77,928 cases for the chosen translation $p_0$.
* For $q=4,8,9,16,25,27$ the tests classify 915,504 ordered quadruples of distinct projective points. Integral group-ring computations compare direct cross ratio coefficients with row autocorrelations on 24 finite boards, including the signed terms in odd characteristic.
* All 1,099,427 instances of (3) and 20,067,468 closed distance comparisons passed. Without the companion character the comparison fails 179,712 times, including 160,512 cases of equal center labels. For instance, take $\mathbb F_9=\mathbb F_3[\alpha]$ with $\alpha^2=\alpha+1$, $p(x)=x^3$, $x=\alpha$, $u=\alpha^2$ and $\chi(\alpha)=\exp(2\pi i/8)$. Both centers equal $\alpha^6$ before applying the character. The distances are $1/8$ and $3/8$ of a turn. Closing the list makes both $3/8$.

These finite checks do not prove the asymptotic mixing or return arguments. I also compared the hashes of the seven project files used for the previous lemmas against the [linear](linear.md), [projective](projective-swaps.md), [two-swap](two-swaps.md), [line](lines.md) and [return](returns.md) reviews.

## SHA-256

```text
7a62b1b5323aabc8e60b8fcdd41d82fff7720300f44eb09200bd00f59814f4df  review/versions/projective-extensions-input.md
eba3e7a5543ebe0bd2b16ac9e6e0dd543761e486acbf250d073d93e7089fd122  notes/projective-extensions.md
be28d12b4cbe1d01137f912b9e9d7011d5c1f1209e52d24e1615f81028bf49be  experiments/projective_extensions.py
3a46b7860851663b10d018bb706627ae13e818501debb8c77d35a482e7914244  outputs/projective-extensions.txt
7c6bc89b2c95afd05cec3b03e89080d36999498d2a59675391fce0c97d4a1038  review/extensions-check.py
2441d08b71428fbd2e9628fad6f5e0322085128c42a8049b1779a6fece91db54  outputs/extensions-review.txt
```
