# Coincidences of projective transformations with row-dependent targets

28 December 2026. A lemma for the [crossing operator on two-dimensional linear groups](projective-operator.md). The points or subgroups tested at one row may be chosen as a function of that row. This freedom matters when products of row operators are split into shorter paths.

Let $q\to\infty$ through prime powers, $G=\operatorname{PGL}_2(q)$ and $S=\operatorname{PSL}_2(q)$. Let $\mu$ be a law on $S$ satisfying, for fixed $C$,
$$
          \max_g\mu(g)\le C/q,\qquad
          \max_{J<S,\ g\in S}\mu(gJ)=o(1),                       \tag{1}
$$
where $J$ is proper. We can index samples by a finite space of rows $i$ with $P_i\in S$ of image law $\mu$. Attach arbitrary labels to the rows, including extra randomness, independently in two samples. Left and right samples may use different rules for these labels.

**Lemma.** Let $X$ be either the projective line over an algebraic closure of $\mathbb F_q$ with its natural action or $G/H$ with its left action, where $H=\operatorname{PGL}_2(s)$ for any proper subfield $\mathbb F_s\subset\mathbb F_q$. Uniformly for $x_j,y_i\in X$,
$$
                    \Pr_{i,j}(P_i x_j=P_j y_i)=o(1).             \tag{2}
$$
Randomized labels can be treated by conditioning on independent tables of choices, one for each side. The assertion also holds on unordered pairs of distinct points of the line, by the union bound on the possible image of one point.

## Extracting a rectangle

We first note an elementary fact about relations on two finite probability spaces. Suppose a row $i$ accepts the columns $j$ for which a feature $v_j$ in a vector space of fixed dimension belongs to a subspace $L_i$. If the probability of acceptance is at least $\delta>0$, there is an all-accepted rectangle of both marginal masses at least $c(\delta,d)>0$, where $d$ is the dimension. To see this, work in the span of the features and induct on its dimension. If the rows accepting every column have mass at least $\delta/4$, we are done. Otherwise the remaining rows contribute at least $3\delta/4$. Retain columns with acceptance mass at least $\delta/4$ among the remaining rows, measured in the original law. Some remaining row accepts a subset of those columns of mass at least $\delta/2$, by averaging. Restrict to that subset. Its span has smaller dimension and the conditional density, keeping the original rows, is at least $\delta/4$. This proves the fact, with the zero-dimensional case immediate.

The equality in (2) has this form. On the line use homogeneous coordinates. For the second action, let $F$ denote entrywise raising to the power $s$. The map
$$
          gH\longmapsto g F(g)^{-1}
$$
is injective into the projective space of $2$ by $2$ matrices, because the fixed group of $F$ in $G$ is $H$. Indeed one can normalize a nonzero matrix entry to one. The action becomes $Z\mapsto P Z F(P)^{-1}$. In either case write $T(P)$ for a matrix inducing the projective action in dimension $d=2$ or $4$. Equality of the two projective vectors means that all two-row minors of $(T(P_i)x_j,T(P_j)y_i)$ vanish. These are linear equations in the entries of $x_j\otimes T(P_j)$ for fixed $i$, with arbitrary representatives. Thus a failure of (2) gives an all-accepted rectangle of fixed positive marginal masses.

Choose $i_0,j_0$ in the rectangle, and put $z=P_{i_0}x_{j_0}=P_{j_0}y_{i_0}$. For the two sides set
$$
             U=\{P_i P_{i_0}^{-1}\},\qquad V=\{P_j P_{j_0}^{-1}\}.
$$
Both contain the identity. Substituting the equalities in the row and column of the base pair gives
$$
                    g h z = h g z\qquad(g\in U,\ h\in V).         \tag{3}
$$
We use on $U,V$ the laws induced by conditioning on the two sides and translating. They still satisfy (1), with a changed constant. In particular any subset of positive limiting mass contains $\gg q$ distinct points. All uses of positive mass can be read on a subsequence where a common positive lower bound holds.


## The line

A point stabilizer in $G$ intersects $S$ in a proper subgroup since $S$ has no common fixed point. Thus for any specified point $w$ the image of $w$ under either of the two laws has maximum atom $o(1)$, uniformly in $w$. Choose $g_0=1$ and $g_1\in U$ moving $z$. Let $w$ be a fixed point of $g_1$ over the algebraic closure. We can choose $g_2,g_3\in U$ so the four $g_t z$ are distinct and $w,g_2w,g_3w$ are distinct, by avoiding a bounded number of image values. On homogeneous vectors define
$$
        R(v)=\frac{[g_0v,g_1v][g_2v,g_3v]}{[g_0v,g_2v][g_1v,g_3v]},
        \qquad [u,v]=\det(u,v).
$$
It is zero at $w$ and nonzero at $z$. By (3) and invariance of this ratio under $h$, $R(hz)=R(z)$ for every $h\in V$, with nonzero denominators. A nonzero homogeneous polynomial of degree four on a projective line has at most four zeros. This contradicts the small atom bound.

## Subfield cosets

Conjugate both sets by the same element of $G$ to make $z=H$ in (3). The group $S$ is normal in $G$, so (1) is preserved. Use matrix representatives over $\mathbb F_q$ throughout. For each fixed $g\in U\setminus H$, consider the **actual matrix**
$$
                     D(h)=g^{-1}h^{-1}g h \qquad(h\in V).
$$
Its determinant is one and its projective class is in $H$ by (3). We prove two facts.

* There are at most $4s$ possible matrices $D(h)$.
* They lie in the union of at most two affine spaces of dimension at most two over $\mathbb F_q$, each inside the affine hyperplane $\operatorname{tr}(gD)=\operatorname{tr}(g)$.

Indeed any such $D$ has the form $\lambda B$ with $B$ over $\mathbb F_s$ and $\lambda^2\in\mathbb F_s^\times$. Modulo $\mathbb F_s^\times$ there are at most two choices of $\lambda$ by cyclicity. For a fixed representative, $B$ satisfies
$$
        \operatorname{tr}(g B)=\lambda^{-1}\operatorname{tr}(g),
                 \qquad \det B=\lambda^{-2}.
$$
The first equation has rank at least two over $\mathbb F_s$, since the entries of $g$ span a space of dimension at least two over that field by $g\notin H$. Its solutions therefore lie in an affine space of dimension at most two. Extending its directions to $\mathbb F_q$ and multiplying by $\lambda$ gives the second assertion.

An affine space of dimension at most one contributes at most $s$ matrices. On a two-dimensional one the determinant cannot be identically equal, as a polynomial, to a nonzero constant. Otherwise multiply on the left by the inverse of one of its matrices. This gives a plane $1+L$ with every element of $L$ of trace and determinant zero, by comparing the coefficients of $\det(1+tX)$. A nonzero element of $L$ can be put in the form $E_{12}$ by conjugation. A second member $Y$ must have $Y_{21}=0$ by $\det(Y+tE_{12})=0$, then both diagonal entries zero by trace and determinant. This precludes dimension two in every characteristic. The nonzero polynomial of degree at most two on the plane vanishes at most $2s$ times, by the usual polynomial zero bound on a grid. This proves both facts.

Regard the invertible projective matrices as part of $\mathbb P^3$. A fibre of $D(h)$ through $h$ lies on the projective line
$$
                     \mathbb P(\langle 1,g\rangle h),              \tag{4}
$$
where the span is over $\mathbb F_q$. Indeed $D(h')=D(h)$ as matrices implies that $h'h^{-1}$ commutes with $g$. The linear centralizer of a nonscalar two by two matrix is its span with the identity, as seen in a cyclic basis. Conversely every invertible point of this line has the same value of $D$.

Every projective line has mass $o(1)$ for either law. If it has two invertible points, right translate to put the identity on the line. The invertible part is now a subgroup, from the algebra spanned by the identity and one nonscalar matrix. Its intersection with $S$ is proper by size. The same small mass statement holds for lines defined over the algebraic closure, since two rational points determine a rational line.


### Lines through points of a quadric

Choose one $g_*\in U\setminus H$, possible since $H\cap S$ is proper for large $q$. By the affine-space assertion, on a subset $V'\subseteq V$ of mass at least $1/2$ the conjugate $h^{-1}g_*h$ satisfies a linear equation
$$
                       L(h^{-1}g_*h)=c
$$
independent of the trace equation. In particular
$$
                 Q(h)=L(\operatorname{adj}(h)g_*h)-c\det h=0
$$
there, for a nonzero homogeneous quadratic polynomial $Q$. To check it is nonzero, over the algebraic closure the affine span of the conjugates of a nonscalar two by two matrix is its trace hyperplane. With distinct eigenvalues, upper and lower triangular conjugations of a diagonal form give the two off-diagonal directions, and interchanging eigenvalues gives the third. For a single eigenvalue subtract its scalar matrix. The conjugates of the nonzero nilpotent include all nonzero multiples of $E_{12}$ and $E_{21}$ as well as a nilpotent with nonzero diagonal, for example the matrix with rows $(1,1)$ and $(-1,-1)$. Their affine span contains zero and gives all trace-zero matrices.

Suppose first $Q$ is irreducible over the algebraic closure. At a nonsingular point of this projective quadric there are at most two lines contained in it through that point. All such lines must lie in the tangent plane, whose restriction of $Q$ is a nonzero quadratic by irreducibility. The singular points lie in a projective subspace of dimension at most one. Indeed the matrix of the polar form has rank at least two. In characteristic two it is alternating and nonzero since otherwise $Q$ is a square over the algebraic closure. In odd characteristic rank at most one would likewise imply reducibility.

Now sample $g,h$ from the independent laws on $U,V'$ using the conditional law on $V'$. Except with probability $o(1)$ we have $g\notin H$ and the fibre through $h$ on $V'$ has at least three members. This follows since the small fibres together have at most $8s$ points, $s\le\sqrt q$, and each point has mass $O(1/q)$. Hence the line (4) is contained in $Q=0$ with probability $1-o(1)$. Yet $h$ is nonsingular with probability $1-o(1)$ and then $g$ would have to belong to one of at most two projective lines after right translation by $h^{-1}$. This contradicts the small mass of lines.

If $Q$ splits, some projective plane $\Pi$ contains a subset $V''\subseteq V'$ of mass at least $1/2$ relative to $V'$. Repeat the fibre argument on $V''$ to obtain $gh\in\Pi$ with probability $1-o(1)$. Choose the plane rational over $\mathbb F_q$. This is automatic since its positive mass yields three noncollinear rational points. Thus for almost all $h$ in this conditional law we have $g\in\Pi h^{-1}$ with probability $1-o(1)$, by Markov's inequality.

The right stabilizer of $\Pi$ in $S$ is proper. A linear functional defining a stable plane would span an invariant line in the dual matrix space. Right multiplication acts on its two row blocks by copies of the natural two-dimensional representation or its dual. A nonzero component of the functional would give an invariant line for $\operatorname{SL}_2(q)$, impossible by the upper and lower unipotents. Consequently two independent such $h,h'$ give distinct planes $\Pi h^{-1},\Pi h'^{-1}$ with probability $1-o(1)$ by (1). Their intersection is a line and cannot contain almost all of $U$. This last contradiction proves the lemma.

