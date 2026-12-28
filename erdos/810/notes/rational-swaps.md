# A dense example with four simultaneous swaps

28 December 2026. The walk hypothesis in [the selection theorem](two-swap-paths.md) can hold over fields of every characteristic. Here is an explicit family with about half of all cells filled.

For each $z$ start with the rational map
$$
                  p_z(x)=z+\frac{1}{x+z^2}.
$$
Require $a=x+z^2\ne0$. At an input $(x,z)$ retain the entry of symbol $z$ in position $(x,p_z(x))$ only if the equation in $w$
$$
                       aw^2-w+xa-z=0                           \tag{1}
$$
has no solution in the field. This is a fixed first-order test. The map $p_z$ is injective where defined. If $p_z(x)=p_w(x)$ with $z\ne w$, then $a(x+w^2)=w+z$, contrary to (1). Thus the retained triples form a partial Latin square.

## Size

In odd characteristic the discriminant of (1) is
$$
             1-4a(xa-z)=(2az+1)^2-4a^3.
$$
For each fixed $a\ne0$ the expression $2az+1$ runs over the field. For $b\ne0$ there are $q-1$ solutions of $t^2-s^2=b$ by factoring the left side. Hence the sum of the quadratic characters of $t^2-b$ over $t$ is $-1$. There are at most two zeros, so $(q+O(1))/2$ choices of $z$ pass the test for each such $a$. The change between $(x,z)$ and $(a,z)$ is bijective.

In characteristic two, multiplication of (1) by $a$ shows that the test is
$$
              \operatorname{Tr}(a^3)=1
$$
with the absolute trace to $\mathbb F_2$. Indeed $\operatorname{Tr}(xa^2-za)=\operatorname{Tr}(a^3)$ and the image of $t\mapsto t^2-t$ is the kernel of the trace. Write $\psi(t)=(-1)^{\operatorname{Tr}(t)}$. Squaring the sum $\sum_a\psi(a^3)$ gives
$$
           \sum_h\psi(h^3)\sum_a\psi((h^{q/2}+h^2)a)
$$
by expanding $(a+h)^3$ and using invariance of trace under squaring. Only $h^4=h$ can contribute to the outer sum. Thus the original sum has absolute value at most $2\sqrt q$.

In both cases the number of retained cells is $(1/2+o(1))q^2$.

## An integer Jacobian certificate

Use the projective matrices
$$
 M_z=\begin{pmatrix}z&z^3+1\\1&z^2\end{pmatrix},
 \qquad
 N_z=\begin{pmatrix}-z^2&z^3+1\\1&-z\end{pmatrix}.
$$
Both have determinant $-1$. The first acts by $p_z$, the second by its inverse. Ignore the retention test in computing the polynomial formulas for a path.

Take a starting pair $(x,y),(x',y')$ and four symbols $z_1,\ldots,z_4$. Track the four coordinates in order $x,y,x',y'$. For an initial row value $t$ use
$$
                \binom{A}{B}=N_{z_4} M_{z_3} N_{z_2} M_{z_1}\binom{t}{1}.
$$
For a column value use the same expression with $M$ and $N$ interchanged. These tracks give the respective final coordinates after four simultaneous swaps. Form a matrix with a row for each track and entries
$$
              J_{ij}= B_i\partial_{z_j} A_i-A_i\partial_{z_j} B_i.
$$
The determinant is a nonzero polynomial in every characteristic. In fact at the integer inputs
$$
    (x,y,x',y')=(-2,-1,-1,0),\qquad (z_1,z_2,z_3,z_4)=(0,-1,0,1)
$$
one gets
$$
   J=\begin{pmatrix}
    -4&6&-1&1\\
    -1&2&0&-1\\
    -1&1&-1&-1\\
    -1&1&-1&-2
   \end{pmatrix},\qquad \det J=-1.
$$
The input is used only to test a polynomial identity. Some final denominators are zero there. For an easy way to check the matrix, the previous derivative entries on a track change sign under each subsequent matrix of determinant $-1$. Append the derivative for the current matrix by the displayed formula.

At most $O(q^7)$ paths have $\det J=0$ by the polynomial zero bound on the eight inputs. Now fix the starting pair and the four finite final coordinates $e_i$. At each valid path the equations
$$
                     A_i-e_i B_i=0,\qquad 1\le i\le4
$$
have Jacobian rows $J_{ij}/B_i$. Thus every nonsingular path gives an isolated solution of four equations in the four symbols, of degrees at most 12. By the affine Bézout inequality there are at most $12^4$ such solutions, including when there are other positive-dimensional components. One may also see the bound by intersecting the ambient space successively with the four hypersurfaces. At each step retain components already contained in the next hypersurface and apply the degree inequality to each other component. The sum of the degrees grows by a factor at most 12 per step.

At most $O(q^7)$ start and end pairs see any singular path. They account for at most $O(q^7)$ nonsingular paths too, by the last bound. All remaining paths therefore have multiplicity at most $12^4$. This proves the walk hypothesis with $l=4$ and establishes an $o(q^2)$ bound on arbitrary rainbow rectangle selections from this family.
