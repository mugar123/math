# An obstruction from two neighbourhoods

27 December 2026. Working note on problem 810.

The triangle removal lemma gives a useful test on the attempted construction by rotations. It also gives a necessary condition on [the completed permutations](reflections.md).

## A counting lemma

Let $X,Y,W$ have size at most $N$ each. Let $B\subset X\times Y$ and $C\subset X\times W$. For $y\in Y,w\in W$ let
$$
     F(y,w)=\{x:B(x,y)=C(x,w)=1\}.
$$
Suppose $\mathcal T$ is a list of triples $(x,y,w)$ with $x\in F(y,w)$ and that each pair in each projection occurs at most $b$ times, for $b$ fixed. Then
$$
   \#\{(x,y,w)\in\mathcal T: |F(y,w)|=o(N)\}=o(N^2).
$$
Here the little-oh on the left means any prescribed uniform sublinear bound.

Indeed, retain these triples and use $B,C$ and the remaining $YW$ projection as the three bipartite edge sets of a graph. It has $o(N^3)$ triangles by summing $|F(y,w)|$ over the last projection. By the triangle removal lemma one can hit every triangle with $o(N^2)$ edges. Each hits at most $b$ listed triples.

The bounded multiplicity on $YW$ cannot just be omitted. For $N=2^k$ take $Y=W=\{0,1\}^k$ and split $X$ into $k$ nearly equal groups $X_i$. For $x\in X_i$ use $B(x,y)=1[y_i=0]$ and $C(x,w)=1[w_i=1]$. List all $(x,y,y+e_i)$ with $x\in X_i$ and $y_i=0$, so $|\mathcal T|=N^2/2$. The two projections involving $X$ have multiplicity one, while $F(y,y+e_i)=X_i$ has size $o(N)$ and the pair $(y,y+e_i)$ occurs exactly $|X_i|$ times.

## Permutations and a second representation

Take a table with all matchings extended to disjoint permutations $p_i$ as in [the completion](reflections.md), with extra rows and columns unoccupied. Write $A$ for its occupancy matrix. For each occupied $(x,y)$ of colour $i$ define
$$
              E_{ix}=\{u : A(x,p_i u)=1\}.
$$
Then the exact identity
$$
              N_A(y)\cap E_{ix}=\{x\}
$$
holds. In fact, for any other $u$ in the intersection the two cells $(u,y)$ and $(x,p_i u)$ are occupied. Their two mates on the graph of $p_i$ would then be in the real rectangle and have the same colour. This contradicts the hypothesis.

If there is a second family $C_w$ of $O(N)$ subsets of the row set and one can give each cell under consideration a label $w$ with
$$
     x\in C_w,\qquad |C_w\setminus E_{ix}|=o(N),
$$
with bounded multiplicity both at $(x,w)$ and at $(y,w)$, then there are only $o(N^2)$ such cells. Apply the counting lemma to $B=A$ and to the incidence matrix of the $C_w$. It would suffice that $|C_w\cap N_A(y)|=o(N)$ directly. The number of sets $E_{ix}$ in the construction itself could be quadratic.

## Symmetric geometric constructions

Here is a version that does not require the labels of the permutations to have disjoint graphs in advance. Let $A$ be a symmetric relation on $X$, $|X|=n$. Suppose a list of permutations $p_i$ preserve $A$ and have the following property.

* For every $i$ and every two distinct points $u,x$, the two entries $A(u,p_i x)$ and $A(x,p_i u)$ are not both one.

No assumption is needed that $A(x,p_i x)=1$ everywhere. Suppose for some $c>0$ at least $cn^2$ pairs $(x,y)$ with $A(x,y)=1$ occur on the permutation graphs, with each ordered pair on at most $b$ graphs, $b$ independent of $n$. This cannot hold as $n\to\infty$.

For each such occurrence put $w=p_i^{-1}x$. Because $p_i$ preserves the symmetric relation,
$$
            A(u,w)=A(x,p_i u).
$$
The property gives $N_A(y)\cap N_A(w)=\{x\}$. An $(x,w)$ pair occurs at most $b$ times because $p_i w=x$ and $A(w,x)=1$. A $(y,w)$ pair determines $x$ uniquely, so it too occurs at most $b$ times. The counting lemma gives a contradiction.

The same conclusion holds for a probability distribution on permutations with this property if
$$
       \Pr(A(x,p x)=1 \text{ for uniform }x)\ge c,
       \qquad \Pr(p x=y)\le b/n\quad\text{for all occupied pairs }(x,y).
$$
Use the tripartite graph of the proof with all possible $YW$ pairs of common degree one. Each edge in any of the three projections has probability at most $b/n^2$ when the permutation is drawn and $x$ is chosen independently and uniformly. A cover by $o(n^2)$ edges is therefore impossible. One application is to the conjugates of a permutation by an edge-transitive automorphism group, when the permutation graph meets a positive fraction of its rows in the relation and the relation is dense.

If $X$ is a set of unit vectors, $A(u,v)$ the test $\langle u,v\rangle\ge t>0$, and $p$ an orthogonal transformation permuting $X$ with $p+p^{-1}=2tI$, the hypothesis on the crosses follows from
$$
       \langle u,p x\rangle+\langle x,p u\rangle
                       =2t\langle u,x\rangle < 2t\quad (u\ne x).
$$
The lemma rules out the indicated families without assumptions on the dimension or a common finite list of possible angles. For a finite invariant set there is also a direct restriction on the possible angles from the finite order on its span.

**Limit.** In an arbitrary table, compatibility need hold only for $u,x$ both in a particular colour domain. Even if the extension on the original labels is an automorphism, it need not satisfy the condition on all $u$. The dummy completion removes this problem but generally destroys the automorphism. For rotations between *different* sets of vectors there need be no second neighbourhood in the same family. These gaps are precisely where the above test stops.
