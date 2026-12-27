# Independent referee report 1

**A local density bound for graphs with rainbow four-cycles**<br>
27 December 2026

**Recommendation — minor revision.** I found no fatal or major mathematical objection to Theorem 1 or Corollary 2. The proof gives an upper bound of $(1/4+o(1))n^2$ edges for each fixed linear colour budget and a uniform bound on ordered pairs in every rectangle. **Erdős problem 810 remains undecided by this argument.** In particular, a construction with some fixed $0<\varepsilon\le 1/4$ would be consistent with these estimates. I recommend correcting the references, specifying the hypotheses of the bipartite clause, and adding a comparison with earlier work before circulating the manuscript.

I reviewed all 332 lines of the source, all five rendered PDF pages and the supplied problem statement independently. The following SHA-256 digests identify the versions reviewed.

| File | SHA-256 |
| --- | --- |
| `paper/rainbow.tex` | `1f23de048ecbfb4c1a5bc8c210ed62040bf414438e12dce487d419dfa022270f` |
| `outputs/scratch/tex/rainbow.pdf` | `cf47a46769fb7b209e89c52419c4166fcc0f2fa1437738c182dd0e78e1b055e7` |
| `sources/ErdosProblems/810.lean` | `68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f` |

## Objections and requested changes

| Severity | Location | Finding and remedy |
| --- | --- | --- |
| Minor, definite | Lines 132, 137, 150–151, 191–193, 242–246 | Equation numbers (1) and (2) each occur twice on page 2. The proof on page 4 reads “(2) and (2)”. Use automatic equation numbers and labels for the two projection identities and the witness definition, and update all references. The argument requires the projection identity together with the aggregate norm estimate. |
| Minor, statement | Lines 56–62, 85–87, 90–97 | Say “monochromatic perfect matching”. Restate that the balanced bipartite graph has at most $Cn$ colours, where each side has size $n$, and every four-cycle is rainbow. Restate the graph hypotheses in Corollary 2. A complete bipartite graph with a different colour on each edge violates the bipartite conclusion if the budget is omitted. |
| Minor, citation | Lines 46–54, 317–325 | In [BEGS] the specific $C_4$ discussion is on p. 273. The general bipartite question is on p. 278. Page 277 begins the open questions section. Change the page pair to 273 and 278. Specify a fixed positive edge density when describing [SS]. Include volume 349, issue 6 for [GSW]. |
| Important for assessing novelty | Introduction | Cite Gyárfás and Sárközy (2023), Question 1.3 and Theorem 2.2. Their result concerns equal-sized monochromatic matchings and permits a numerical comparison. See below. |
| Optional clarification | Lines 298–303 | Restrict the comment about needing to control both crosses to extensions of this proof strategy. The manuscript establishes no necessity theorem about every possible solution. |

## Mathematical audit

### Problem and reductions

The Lean declaration asks for one positive constant and examples for every sufficiently large order. Its colour function has codomain $\mathrm{Fin}\,n$ with symmetry required on edges. For $n\ge1$ any symmetric edge colouring with at most $n$ colours extends to such a function by assigning arbitrary values elsewhere. Its four vertices must be pairwise distinct and chords are allowed. The file states the question with a proof placeholder.

The adjacency table of a simple graph is symmetric with zero diagonal. If the rows $x,u$ and columns $y,v$ form a full rectangle, none of $x,u$ can be $y$ or $v$. The ordered vertices $x,y,u,v$ form the required cycle. Each of its four cells represents a different undirected edge. Restricting to $S\times U$ only removes cells. This works even for overlapping sets and for $S=U$. At $S=U=V$ the count equals $2|E|$. A bipartite graph with sides of size $n$ has a direct $n$-by-$n$ table counting each edge once.

For a monochromatic matching of size $m$, the $m$ matched cells and at most one occupied cross per unordered pair give at most $m+\binom{m}{2}$ occupied cells in its endpoint rectangle. A perfect matching covers the whole table. A partial matching controls only its rectangle.

### Projection and deletion estimates

The residual $A-A_{\mathcal P}$ sums to zero over each part in every column. It is orthogonal to every matrix constant on those row classes. Consequently $\langle A,A_{\mathcal P}\rangle=\|A_{\mathcal P}\|^2$, and $\|A\|^2=dn^2$ gives $\mathcal E_{\mathcal P}\le d$. Nested projections give the stated difference of squared norms. In particular $h_{\mathcal P}\le d/2\le1/2$, which is stronger than the bound used later.

I specifically checked whether discarding cells could lose more than the claimed correlation. A group of $r\ge2$ same-coloured cells in one row of $I$ contributes at most
$$
  \frac{r+|I|-1}{|I|}-\frac r2
  =\frac{r-1}{|I|}+1-\frac r2
  \le \frac r{|I|}
$$
to the unnormalised excess. Other rows meet those columns in at most one cell. The groups are disjoint as sets of cells, so the upper bound per part is $n$, including singleton parts. Negative contributions from discarded groups only help.

Write $b_z(y)$ for the original column multiplicities. A pair of rows matching in colour within two distinct columns would give a forbidden rectangle even if the two columns use different colours. Thus
$$
  \sum_{z,y} b_z(y)^2
  \le |{\rm supp}(A)|+2\binom n2 \le 2n^2.
$$
At most $n^2/(2K)$ cells can belong to groups of size strictly greater than $4K$. Removing just the remaining such cells loses at most $n^2/(4K)$ in excess. Keeping the original $A$ and the original averages throughout these deletions is essential and is explicit in the text.

### The two norms and the correlation

For one nonempty part-colour block, the retained row labels are distinct and the column labels can repeat. Put $B=\sum_y b(y)^2$. The witness has squared norm $B/m\le4K$ on this block. Its pairing with the averaged matrix is exactly the sum of the retained column averages. The ordered pairs of retained cells with coincident columns number $B$, including the diagonal. Their contribution to the cross numerator is $B$. The remaining $m^2-B$ ordered pairs split into opposite pairs with contribution at most one per pair. Division by $m$ gives at most $m/2+B/(2m)$. This also handles $m=1$ and the case in which all retained cells share a column. Empty blocks have zero weight.

There are at most $kCn$ nonempty blocks. Under $n\ge16CkK^2$, the total loss satisfies
$$
   kn+\frac{n^2}{4K}+2KkCn
   \le \left(\frac1{16}+\frac14+\frac18\right)\frac{n^2}{K}
   \le \frac7{16}hn^2 .
$$
This leaves more than the claimed $hn^2/2$.

The most delicate potential loss is overlap of witnesses of different colours. On $I\times Y$, apply weighted Cauchy–Schwarz with weights $b_z^I(y)$ to the numbers $\mathbf 1_{R_z}(x)/m_z$, omitting zero blocks. The sum of the weights is at most $|I|$. For each active colour, summing $\mathbf 1_{R_z}(x)b_z^I(y)/m_z^2$ over that block gives exactly one. This proves $\|W\|^2\le\sum_I |I| Cn=Cn^2$ without disjointness of witness supports. Summing $B/m$ over at most $k$ parts gives $\|W_z\|^2\le 4kK$.

### Refinement, tower and strict inequalities

Freeze the witnesses at $\mathcal P$. While the energy gain is below $h^2/(16C)$, the change of pairing with the sum has magnitude at most $hn^2/4$. The remaining pairing is at least $hn^2/4$, so a colour has pairing at least $hn/(4C)$. Every current part lies inside one original part. Splitting it by membership in the retained row set makes the witness constant on the new parts. Orthogonality then replaces $A$ by $A_{\mathcal Q'}$ in the pairing. Squaring the resulting estimate gives a gain of at least $h^2/(64C^2kK)$. Here $k$ counts the original parts throughout the inner loop. An already resolved colour would have zero residual pairing. There is no hidden assumption of a supply of fresh colours. At most $4CkK$ binary splits give the required gain and at most $k2^{4CkK}$ parts.

For $v_j=16Ck_jK^2\ge16$,
$$
   \log_2 v_{j+1}\le\log_2 v_j + v_j/(4K)\le3v_j/4.
$$
Hence $v_j\le T_j(32CK^2)$ starting from at most two parts. The stated threshold covers every required input size for the $17CK$ applications. The gain implies
$$
  \frac1{h_j}-\frac1{h_{j+1}}
  \ge \frac1{16C+h_j}\ge\frac1{17C}.
$$
After $17CK$ steps the reciprocal would be at most zero, contradicting positivity. This proves the strict upper bound $h_{\mathcal P}<1/K$.

On the restricted table put $\alpha=|S||U|/n^2$. With the partition by $S$ the averages stay supported in that rectangle. Cauchy–Schwarz gives $\mathcal E_{\mathcal P}\ge d^2/\alpha$ for $\alpha>0$. At $d\ge\alpha/2+2/K$, the bound $h_{\mathcal P}\ge(d/\alpha)(d-\alpha/2)\ge1/K$ contradicts the preceding strict inequality. Empty rectangles are immediate.

For the unrestricted one-part test, the lower bound $d^2-d/2$ can be an equality when every column has the same degree. It gives no positive lower bound for $0\le d\le1/2$. This confirms the limitation discussed in the last section. The argument neither constructs an admissible positive-density family nor rules all such families out.

### Uniform form of the corollary

An explicit check gives $b=21$. For integers $m=CK\ge1$ one has $32CK^2\le32m^2\le T_{m+3}(1)$. The second inequality follows by induction from $T_4(1)=65536$ and $2^{32m^2}\ge32(m+1)^2$. Thus $\log^* N(C,K)\le17m+m+3\le21m$.

For real $C\ge1$, set $C'=\lceil C\rceil\le2C$ and $L=\log^* n$. When $L\ge4bC'$, the prescribed floor gives $K\ge L/(4bC')$ and $\log^*N(C',K)\le L/2<L$. Monotonicity suffices even though $\log^*$ has plateaux. The error is at most $336Cn^2/L$. The trivial bound covers the smaller $L$ with the same constant. In particular, if $q$ colours support $(1/4+\varepsilon)n^2$ edges, then $\max(1,q/n)\ge\varepsilon L/168$. Once $L>168/\varepsilon$ this gives the claimed lower bound on $q$.

## Literature and extent of the contribution

- I checked the [1989 original](https://users.renyi.hu/~p_erdos/1989-10.pdf#page=11) and [the general question on p. 278](https://users.renyi.hu/~p_erdos/1989-10.pdf#page=16). In [Sárközy and Selkow, Theorem 4, p. 150](https://web.cs.wpi.edu/~gsarkozy/Cikkek/24.pdf#page=4), the ratio to $n$ tends to infinity for a fixed connected bipartite target outside the complete bipartite family and fixed positive edge density. The authors explicitly mention $C_4$ among the remaining cases.
- The closest comparison I found is [Gyárfás and Sárközy, *“Less” Strong Chromatic Indices and the (7, 4)-Conjecture*](https://doi.org/10.1556/012.2023.01539), [pp. 112–114](https://real.mtak.hu/191892/1/012-article-p109.pdf#page=4). Question 1.3 treats proper colourings of balanced bipartite graphs. For $t$ colour classes of size $cn$, Theorem 2.2 implies $\limsup t/n\le1/c-1/2$ for fixed $2/3<c\le1$, by letting their $\delta$ approach $9(c-2/3)/(6(c-2/3)+4)$ from below. In the present manuscript $t\le n/c$ follows from the count of available cells, so one may take $C=\lceil1/c\rceil$. The bipartite bound gives
  $$
       \frac tn\le\frac{1}{2c}+O_c(1/\log^* n).
  $$
  The limiting coefficient improves that comparison by $(1-c)/(2c)$ for $2/3<c<1$. It also gives a coefficient below one for $1/2<c\le2/3$. At $c=1$ the elementary perfect-matching bound already gives $t\le(n+1)/2$.
- I verified [GSW](https://doi.org/10.1016/j.disc.2026.115005) via [the authors' publication list, item 103](https://web.cs.wpi.edu/~gsarkozy/papers/paper.html), Crossref and the [indexed abstract](https://api.openalex.org/works/W7124431607). The abstract covers perfect proper colourings and particular symmetric constructions. The publisher PDF was unavailable to this review. The linked secondary catalogue for problem 810 returned HTTP 403. The supplied Lean declaration and the 1989 source support the formulation independently.
- I inspected the OpenAlex citing records for the three journal articles and the 2023 paper, checked the Semantic Scholar citing list for [GSW], and searched arXiv for maximal anti-Ramsey, rainbow four-cycle, B-colouring and related matching terminology. The recent results I found on [degeneracy](https://arxiv.org/abs/2609.02845), [bipartite exclusions](https://arxiv.org/abs/2609.39716), [paths](https://arxiv.org/abs/2606.30505), and [odd cycles](https://arxiv.org/abs/2612.32958) have different hypotheses or targets. I found no earlier proof of the full bound or resolution of problem 810 in this search. Index coverage, unpublished work and inaccessible sources limit any priority claim.

## Reproducible attempts to falsify the argument

[The accompanying Python check](referee-1-check.py) uses scaled integers. Run `python3 -B review/referee-1-check.py` from the project root with assertions enabled.

- I enumerated all 115,975 three-by-three tables up to colour renaming, allowing blanks and arbitrary repeated colours. Exactly 10,601 met the rectangle condition. Testing each against all five row partitions gave 53,005 cases. The checks include projection identities under refinement, discarded mass, ordered cross counts, both witness norms, correlation before applying size thresholds and projection after a binary split.
- A nine-by-nine test placed five equal colours in one column, one of them also repeated in its row, and four equal colours in another column. With $K=1$, the two discarded sets had sizes two and four. With $K=2$, they had sizes two and zero. This exercises the strict cutoff and the use of original multiplicities.
- For all 33,867 labelled simple graphs on one through six vertices, ordered full adjacency rectangles coincided with cyclically ordered four-vertex tuples, and the sum of the adjacency matrix was twice the edge count.
- A useful adverse example is the three-by-three table with red cells $(i,i)$ and blue cells $(i,i+1\bmod 3)$. It has no full rectangle and density $2/3$. The one-part excess is $1/9$, yet both witnesses are constant and the residual pairing vanishes. At $C=k=1,\ K=9$ the size hypothesis requires $n\ge1296$, so this challenges an unrestricted increment claim and leaves Lemma 3 intact.

The finite checks exercise individual arguments below the tower threshold. The general conclusion rests on the inequalities above. This report is an independent AI review and carries no human peer-review or formal proof certification.
