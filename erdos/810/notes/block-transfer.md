# Transferring a fourth block to forbidden crossings

27 December 2026. Working note for problem 810.

## Two sets on the same board

A partial Latin square $D$ has occupied set $A_D$. Give it an auxiliary set $B_D$ disjoint from $A_D$ and put $H_D=A_D\cup B_D$. The rule is that for two distinct entries of the same colour one cannot have one cross in $A_D$ and the other in $H_D$, in either order. The original proper-table problem asks for $A_D$ dense with $B_D=\varnothing$.

Once the entries and colours of $D$ have been fixed and $A_D$ satisfies the rainbow condition, the largest possible $B_D$ is unique. From the complement of $A_D$ delete every position that is a cross of two entries of the same colour with the other cross in $A_D$. All remaining positions may be taken together.

## Exact transfer

Partition the rows and columns of a larger board into groups of $K$ consecutive labels. In a block, use the internal labels $1,\ldots,K$ on each side. Suppose each colour has two parts, a macrocolour attached to the whole block and a microcolour in $[K]$. Write
$$
      \begin{pmatrix} D_1 & U\\ V & D_2\end{pmatrix}
$$
for four blocks in distinct pairs of groups. Assume the two diagonal blocks have equal macrocolour, and have identical occupied entries and microcolours $D$ in their local coordinates. Suppose $A_U\supseteq A_D$.

**Claim.** $H_V$ is an admissible auxiliary set for $D$, without retaining the old auxiliary set in either diagonal block.

Indeed fix $(a,b)\in A_D$. Its two copies in the diagonal blocks have the same colour. The cross in $U$ is occupied, so $(a,b)\notin H_V$. For two entries $(a,b),(c,d)$ of $D$ of the same microcolour, use the first entry in the first block and the second in the second block. Then $(a,d)\in A_D$ implies $(c,b)\notin H_V$. Exchanging the chosen entries proves the other implication. The rule inside the first diagonal block already excludes two crosses in $A_D$.

If the macrocolours form a Latin square of order $m$ and the microtypes lie in a fixed finite set, there is always a rectangle with $D_1,D_2,U$ of one type once $m$ is large enough. A type includes the microcolours on the occupied cells. The auxiliary set can be recorded as well. Choose the most frequent type and retain the triples consisting of row, column and macrocolour for those blocks. Their projections give at least a constant times $m^2$ edge-disjoint triangles. By triangle removal there are at least a constant times $m^3$ triangles, and every triangle not from a retained triple yields two different blocks sharing a macrocolour and a crossed block of the chosen type. The other cross $V$ is unspecified.

## A case of the obstruction

Consider nested block systems with $L$ levels. The sizes are $k_0<k_1<\cdots<k_L$, with $k_{j+1}=m_j k_j$. In every block of order $k_{j+1}$, the $k_j$-blocks have a Latin macrocolour of order $m_j$ and at most $k_j$ microcolours. Equality of colours in this description implies equality in the larger table. Take $m_j$ sufficiently large in terms of $k_j$ only, so the preceding triangle argument always applies.

Suppose **every bottom block** has occupied density at least $p>0$. Then $Lp\le1$. In fact start from the top with no auxiliary positions. Descend one level by the claim, adding $H_V$ as the new auxiliary set. If every bottom block currently has auxiliary density at least $b$, every bottom block in the new auxiliary set has density at least $b+p$, because the positions transferred came from the corresponding bottom block of $V$. At the end the bottom block also has occupied density at least $p$, so in fact $(L+1)p\le1$.

## Limits of the argument

For arbitrary dense tables, even in a binary hierarchy, global density does not supply the minimum density over *all* bottom blocks. If a sequence nearly maximizes an upper bound at large orders, it is possible to control the average shortfall of the blocks, yet the triangle removal constant depends on $K$ through the number of types. This does not guarantee that the opposite block has small shortfall. Merely requiring the three other blocks to be good does not solve this issue. Taking a Cartesian product with a sparse outer table can make all three blocks equal and the fourth empty.

In a general table one has the additional issue that equal macrocolours must align the actual colours in two blocks. Projecting the colours independently into smaller alphabets does not ensure this. Neither a way around this alignment problem nor a general way of excluding sparse opposite blocks has been established.

