# Arbitrary selections on lines over all finite fields

28 December 2026. A restricted result for Erdős problem 810.

**Theorem.** Let $F$ range over finite fields of orders $q\to\infty$. In a partially filled square indexed by $F\times F$ suppose every symbol is supported on part of an affine line. If there are $O(q)$ symbols and every completely filled rectangle has four distinct symbols, then there are $o(q^2)$ filled cells.

There is no definability requirement on the lines or on the selection. Both the characteristic and the extension degree can vary. The [prime field theorem](projective-swaps.md) permits projective transformations as well over prime fields. The line hypothesis here restricts the support of each symbol. We do not know a reduction of arbitrary tables to such supports.

## A local obstruction for translations

We first give an argument over any abelian group, using the tetrahedron method of [Solymosi, Theorems 3 and 5](https://arxiv.org/abs/1309.0133).

**Lemma.** Let $G$ be a finite abelian group and $B\subseteq G$ with $m=|B|\to\infty$ and $|B+B|\le C m$ for a fixed $C$. Mark cells of $G\times G$ with $y-x\in B$, giving each marked cell symbol $y-x$. If every filled rectangle is rainbow, the number of marks is $o(m|G|)$, uniformly in $G$.

Suppose there are at least $\delta m|G|$ marks along a sequence. On some translate of $B$ as row set there are at least $\delta m^2$ marks, by averaging. Translate the two coordinates back by the same element. Use the resulting marks in $B\times(B+B)$.

Take a four-partite three-uniform hypergraph with parts, in order,
$$
                     4B,\qquad -3B,\qquad -2B,\qquad B
$$
using separate copies, where $jB$ denotes a sumset of $j$ copies. They have size $O_C(m)$ by the Plünnecke–Ruzsa inequalities. For $s_i$ in their respective parts write
$$
           x=-s_3-s_4,\qquad y=-s_2-s_4,\qquad t=s_1+s_2+s_3+s_4.
$$
The four cells
$$
          (x,y),\quad (x+t,y),\quad (x,y+t),\quad (x+t,y+t)
$$
respectively omit $s_1,s_3,s_2,s_4$ from their defining expressions. In each of these four triples of parts put a hyperedge just when the associated cell is marked. For instance $x+t=s_1+s_2$ and $y+t=s_1+s_3$.

Each mark $(x,y)$ and each $s_4\in B$ give a tetrahedron at $t=0$ by taking $s_3=-x-s_4$, $s_2=-y-s_4$ and $s_1=x+y+s_4$. There are at least $\delta m^3$ of these and they are edge-disjoint since any three entries determine the fourth when $t=0$. By the tetrahedron removal theorem there are $\gg_{\delta,C}m^4$ tetrahedra in total. Only $O_C(m^3)$ have $t=0$. Any other one gives a filled rectangle with a repeated diagonal, as $y-x=(y+t)-(x+t)$. This proves the lemma.

## Reductions on a hypothetical dense selection

Suppose now that the theorem fails. As in the [prime field argument](projective-swaps.md), horizontal and vertical symbols together contribute $O(q^{3/2})$ cells. For horizontal symbols no column pair occurs twice in the corresponding monochromatic row sets and the bound follows by Cauchy–Schwarz. Transpose for vertical ones. By averaging, keep $r\asymp q$ symbols supported on graphs of distinct maps $p_z x=ax+b$, $a\ne0$, each with at least $\delta q$ marks for a fixed $\delta>0$. At most a bounded number of such dense symbols use the same line, by disjointness. Retain one per line.

We may restrict to any positive fraction of this list and keep just their marks. Uniformly every line in the parameter plane contains $o(q)$ pairs $(a,b)$. Otherwise a positive fraction becomes a family of translations or dilations under common changes of coordinates. Use the regular action of the additive group, or of the multiplicative group after dropping the zero row and column. The translation lemma with $B$ the whole group gives a contradiction in either notation.

Moreover, on **any** sequence of sublists at a single slope $a$ with intercept sets $B_a$ of size tending to infinity, we have
$$
              E_+(B_a)=o(|B_a|^3),\qquad
       E_+(B)=\#\{(x,y,u,v)\in B^4:x+y=u+v\}.                     \tag{1}
$$
Otherwise Balog–Szemerédi–Gowers gives a subset of size $\gg |B_a|$ and bounded doubling. Replace $x$ by $ax$ and retain only the maps in this subset, each with at least $\delta q$ marks. They give exactly the contradiction of the translation lemma. The fact that this subset may be negligible compared with $q$ is why the local version is useful.

## Mixing away from the zero translation frequency

Write $T$ for the mean pullback by the simultaneous swap on pairs of cells and $\Pi$ for the simultaneous translation average as in [conditional return](affine-limits.md). We claim
$$
                         \|T(1-\Pi)\|_{\rm op}=o(1)                \tag{2}
$$
on every sublist of positive proportion. Apply the following argument on the sublist, using $r$ for its size.

Use the notation of [the spectral calculation](affine-spectrum.md) with $p$ there replaced by $q$ in sizes, and additive character
$$
                  \psi(t)=\exp(2\pi i\operatorname{Tr}_{F/\mathbb F_p}(t)/p).
$$
Here $p$ is the characteristic. Write $B_a$ for all retained intercepts at slope $a$ and $f_a(t)=r^{-1}\sum_{b\in B_a}\psi(tb)$. The norm in (2) is the maximum of the norms of the matrices indexed by $w,v\in F^\times$
$$
           f_{v/w}(-w),\qquad f_{h/(wv)}(v-w)\quad(h\ne0).       \tag{3}
$$
This part uses only the reciprocal action on differences and the orbits of translation characters. For bounded slope multiplicities the fourth moment proof gives $o(1)$ under the parameter plane condition over every finite field. Indeed the commutator and fixed point argument, the bound on representations of a nonzero sum of two hyperbola points, and the symmetry by scalar multiplication all hold unchanged. For the latter bound, a sum $(u,v)$ of two points $(t,1/t)$ is either zero or has both entries nonzero and determines the two parameters' product $u/v$.

If (2) fails, the multiplicity split in that calculation now gives a positive sublist still having large norm along a subsequence and on which the minimum nonzero multiplicity tends to infinity. Put $w_a=|B_a|/r$. The superlevel argument there for the absolute values of (3) gives a set $V\subset F^\times$ of size $N$ on which the sum of the $N^2$ entries in absolute value is $\gg N$. We recall the ensuing estimates to identify the obstruction.

There are at most $N$ entries of a given slope on $V\times V$, each of modulus at most $w_a$. Their sum of squares is at most $2q|B_a|/r^2\ll w_a$ by Parseval. This holds since the arguments are at most two-to-one at fixed slope, using $wv=h/a$ in the second matrix. Thus $N\to\infty$ by $\max w_a=o(1)$. The contribution from $w_a<\eta/N$ is at most $\eta N$, and that from $w_a>K/N$ is at most
$$
                 \sum_{w_a>K/N} O(\sqrt{Nw_a})\ll N/\sqrt K.
$$
With $\eta$ small and $K$ large this leaves $\gg N$ in total from $O(N)$ slopes with $w_a\asymp 1/N$. Some such slope has a contribution $\gg1$, so there are $\gg N$ distinct arguments $t$ with $|f_a(t)|\gg w_a$.

For this single slope, by orthogonality,
$$
          E_+(B_a)=\frac{1}{q}\sum_{t\in F}|r f_a(t)|^4
              \gg \frac{N}{q}|B_a|^4\gg |B_a|^3.
$$
This contradicts (1). In particular there is no need to classify subfields on which the large frequencies could lie. This proves (2).

## Finishing the proof

Pass to a further sequence with characteristic fixed or tending to infinity. In fixed characteristic apply the sublist assertion of [conditional return](affine-limits.md). For growing characteristic use [its extension](affine-high.md). The slope, distinctness, density and spectral hypotheses all hold, including (2) after positive restrictions. Both conclusions force a repeated diagonal in a completely filled rectangle of distinct rows and columns. This contradicts the assumed rainbow property and proves the theorem.

