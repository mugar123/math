# Bounded components and the local group

27 December 2026. Working argument for problem 810. The obstruction investigator suggested testing a prospective kernel in all short left and right contexts and supplied the [sampling lemma](../team/810/obstruccion/sanders.md). The group structure input below is the theorem of Breuillard, Green and Tao (BGT). The [earlier approximate energy note](../team/810/obstruccion/energia.md) used a gap in the possible distances when the relative error tends to zero. Here the relative error is a small **fixed** constant.

## Statement

Set $h=1024$, $m=8h$ and $0<\epsilon\le10^{-10}$. Suppose that $A$ is a finite symmetric set containing $1$ in a group with bi-invariant metric and that

* $A$ contains a $1$-separated set $S$ of size at least $cn$,
* $A^{200h}$ can be covered by at most $Cn$ balls of radius $\epsilon$.

Take a sequence with $n\to\infty$ and fixed $c,C>0$. Then for every fixed $b$ we have at arbitrarily large orders in the sequence shifts $g_s\in A^{48h}$ indexed by the binary strings of length $b$. They have pairwise distances greater than $1/20$ and obey
$$
     d(g_s g_t^{-1},g_{s'}g_{t'}^{-1})\le4\epsilon                    \tag{1}
$$
whenever the differing coordinates of $s,t$ and of $s',t'$ are the same, with identical values in those coordinates.

## A single ambient relation

Let $R$ be connectivity in the graph on $A^{48h}$ joining points at distance at most $1/20$. If the graph diameters of the components are unbounded, apply [the path argument](metric-paths.md) and [the Ramsey observation](metric-ramsey.md) with $A^{48h}$ in place of $A$. The proof there needs the cover only for the third power, which is within $A^{200h}$. This gives (1).

Suppose therefore the diameters in steps are at most $d_0$. Every $R$-component is covered by at most $J$ balls of radius $2\epsilon$ with $J$ independent of $n$. Indeed the packing argument in the path proof covers the part of $A^{48h}$ in any ball of radius $1/4$ by at most $L$ such balls. Start at one point, enlarge the current covering balls by $1/20$ and cover again at radius $2\epsilon$ for each of $d_0$ steps. Take $J=L^{d_0}$.

We need to test equivalence after multiplication, since translating a path within $A^{48h}$ could take it outside that set. To get room for all short products, take $D_0=SS^{-1}$ and produce $D_i\subset A^2$, symmetric containing $1$, each containing a $1$-separated set of size $\Omega(n)$, with
$$
       D_{i+1}^{m}\subseteq (D_i^4)_{\rho},\qquad \rho=6m\epsilon,      \tag{2}
$$
where a subscript denotes a closed metric neighbourhood. We only need $J+1$ transitions. For each transition take a separated subset $U$ of linear size in $D_i$ and take $X=S$ anew in the [sampling lemma](../team/810/obstruccion/sanders.md). Take $D_{i+1}=YY^{-1}$ for its output $Y\subseteq S$. The two covers required are available in $A^{2m+2}$. The separated subset at each stage can be a translate of $Y$. The lower bound constants may decrease at each step. There are finitely many steps independent of $n$, so every bound remains positive and $\rho$ is unchanged.

## Stabilisation in finitely many steps

On the fixed set $A^{12h}$ put
$$
       K_i=\{z:\ uv\ R\ uzv\ \text{for all }u,v\in D_i^4\}.
$$
Each $K_i$ is contained in the component of $1$. Two elements of $A^{12h}$ at distance at most $1/20$ are simultaneously in or out of each $K_i$, by bi-invariance. In particular these tests are constant on the portions of the component covered by each of the $J$ balls.

If $z\in K_i$ then
$$
       uv\ R\ uzv \qquad(u,v\in D_{i+1}^{8h}).                        \tag{3}
$$
In fact the two displayed products belong to $A^{48h}$ since $16h+12h+16h<48h$. Replace $u,v$ by elements of $D_i^4$ using (2). The products change by at most $2\rho<1/20$, so their components are unchanged. This also proves $K_i\subseteq K_{i+1}$. Strict enlargement can happen at most $J$ times, as every new point uses a previously untouched ball in the cover of the component of $1$. Choose $i$ with $K_i=K_{i+1}$ and put $D=D_{i+1}$.

For $x,y\in D^{3h}$ set
$$
       x\equiv y\quad\Longleftrightarrow\quad
           u x v\ R\ u y v\quad\text{for every }u,v\in D^{4h}.
$$
This is an equivalence relation. Points at distance at most $1/20$ are equivalent, and equivalent points belong to the same $R$-component. Inversion preserves equivalence since $R$ is invariant under inversion and $D$ is symmetric.

Suppose $x\equiv y$. Putting $u x^{-1}$ and $v$ into these tests for arbitrary $u,v\in D^4$ gives $x^{-1}y\in K_{i+1}=K_i$ because $3h+4\le4h$ and $x^{-1}y\in A^{12h}$. Apply (3) with $u x$ and $v$. This gives
$$
                     u x v\ R\ u y v \qquad(u,v\in D^{5h}).           \tag{4}
$$
In particular $a x b\equiv a y b$ for all $a,b\in D^h$ for which the new words are in $D^{3h}$.

## An exact local quotient

Use the equivalence classes represented in $D^h$, with discrete topology. Define inverse by taking inverses. Define $[x][y]=[z]$ for representatives $x,y,z\in D^h$ if $xy\equiv z$. If no such $z$ exists leave the product undefined. By (4) and transitivity, changing representatives preserves existence and value. The two associations of any triple, when defined, have representatives equivalent to the original triple product in $D^{3h}$, again by (4). The identity and inverse laws are immediate. For cancellation, $xy\equiv xz$ implies $y\equiv z$ by (4) with left multiplication by $x^{-1}$. Right cancellation follows in the same way. Thus this is a symmetric local group as in [BGT, Definition B.1](https://arxiv.org/abs/1110.5008). If $V$ is the image of $D$, every product of up to $h$ elements of $V$ is defined with every association and equals the class of the original product.

We have $|V|=\Omega(n)$, since each component contains at most $J$ points of a $1$-separated set. Also $|V^h|=O(n)$ by the cover, as points in the same covering ball are equivalent. Hence $V^2$ is an approximate group with bounded constant in the sense of BGT, Definitions 1.1 and 1.2. Indeed $2\cdot200\le h$. Choose a maximal disjoint family of translates $wV$ with $w\in V^4$. They are contained in $V^5$ and have size $|V|$ by cancellation for short products, giving boundedly many. By maximality $V^4\subseteq\bigcup_w w V^2$. Include the inverses of the translating elements to make the set symmetric within $(V^2)^3$.

## Commuting choices and their representatives

By BGT, Theorem 2.10, $V^8$ contains a coset nilprogression $P$ of size $\Omega(n)$ and bounded rank in bounded normal form. By Definitions 2.6 and 2.9 it is the full preimage of a nilprogression $Q$ in $W/H$ with $H$ a finite genuine subgroup, $WH=HW=W$, and
$$
     |P|=|H||Q|,\qquad |Q|\le C_0\prod_{j=1}^r (2\lfloor N_j\rfloor+1).
$$
Here $r,C_0$ are bounded and the $N_j$ are the side lengths of $Q$. On a subsequence either $|H|$ is unbounded or some $N_j$ is unbounded.

In the first case $H\subseteq V^8$ contains arbitrarily large abelian subgroups. For completeness, if the prime divisors are unbounded use Cauchy's theorem. Otherwise for some prime $p$ there are Sylow $p$-subgroups of unbounded order. A finite $p$-group $F$ has a maximal abelian normal subgroup $B$ with $C_F(B)=B$. Indeed a nontrivial normal subgroup $C_F(B)/B$ of $F/B$ would meet its centre nontrivially by the class equation, and lifting a central subgroup of order $p$ there would give a larger abelian normal subgroup containing $B$. Conjugation thus embeds $F/B$ in $\operatorname{Aut}(B)$, forcing $|B|$ unbounded.

In the second case $V^8$ contains a sequence of distinct powers $1,g,\ldots,g^q$ with $q$ unbounded and with
$$
           g^a(g^b)^{-1}=g^{a-b} \qquad(0\le b\le a\le q).
$$
Here $g$ lifts the corresponding generator and we may take $q=\lfloor N_j/C_0\rfloor$, enlarging $C_0$ to include the normal form constant. To check this in a local group, use the construction of BGT, Lemma B.12. A product defined in $W/H$ has representatives in $W$ whose product is in $W$. Every choice of representatives works, since the finite group is normalised in the specified neighbourhood, $WH=HW=W$, and $W^6$ is defined there. Thus the positive powers lift by induction on length. Every cut into two shorter powers gives a defined product. Local associativity (BGT, Definition B.1(iii)) compares a cut before the final factor with any earlier cut by splitting the right part into its initial segment and its last factor. Local injectivity in $Q$ gives distinctness. Cancellation for an individual difference uses only the elements of $V^8$ in $g^a=g^{a-b}g^b$. Negative differences use inverses.

Fix $b$ and then a number $M$ of choices per coordinate, to be specified by Ramsey. Index $bM$ elements of the abelian subgroup so that all subset products are distinct. When $j$ have been chosen there are at most $4^j$ forbidden next elements, by taking quotients of subset products. Alternatively take powers with exponents $1,2,\ldots,2^{bM-1}$ in geometric progression with ratio two, using $q\ge2^{bM}-1$.

Split the indices into $b$ successive sets of size $M$. For each tuple $a$ choosing one index in each set let $p_a\in V^8$ be the corresponding subset product, or the power with the corresponding sum of exponents. The elements are distinct and $p_a p_c^{-1}$ depends only on the difference data of $a,c$ in the [Ramsey observation](metric-ramsey.md). All these assertions use the genuine subgroup operation or the displayed identity for powers.

Choose any representatives $g_a\in D^8$ of $p_a$. They are separated by distances greater than $1/20$. For given difference data the actual products $g_a g_c^{-1}\in D^{16}$ represent the same class, so all are in one $R$-component. That component is covered by at most $J$ balls of radius $2\epsilon$ independently of $M$. The finite observation in [the Ramsey note](metric-ramsey.md) therefore gives (1) on two choices in each set for $M$ sufficiently large. This proves the statement.
