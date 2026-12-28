# Crossings with a finite simple group on each letter

28 December 2026. A restricted result for Erdős problem 810. The rows may be chosen deterministically. We will work with a condition on simultaneous restrictions on individual letters and on pairs of letters.

## The setting

Let $G$ be a fixed nonabelian finite simple group acting transitively on a fixed finite set $Q$. Take a finite probability space of rows $i$ and maps $\sigma_t:i\mapsto B_t$ for $1\le t\le k$, where $B_t$ is the image of the map and $|B_t|\le b$ for some fixed $b$. Discard zero-mass rows. In coordinate $t$ let
$$
          R_t:B_t^2\longrightarrow G,\qquad
          R_t(a,a)=1,\qquad R_t(b',a)=R_t(a,b')^{-1}.
$$
Write $R_t(i,j)$ for $R_t(\sigma_t(i),\sigma_t(j))$ when the arguments are rows. The context distinguishes the two notations.

Choose one base row $o$. A change of coordinates in each row by the element $R_t(o,i)$ replaces $R_t(i,j)$ by
$$
                R_t(o,j)^{-1} R_t(i,j) R_t(o,i).                  \tag{1}
$$
This means that an old state in row $i$ is $R_t(o,i)$ times its new state. We will use the new maps, so $R_t(i,o)=R_t(o,i)=1$. Suppose the values of **each** new map generate $G$. No transitivity is required of any single value.

Use the following tests on the row labels.

1. In one coordinate require membership of a specified subset of $B_t$.
2. In two different coordinates require $f(\sigma_t(i))=g(\sigma_u(i))$, for arbitrary functions to a common finite set.

A test is proper if it fails for at least one row. Assume for some fixed $\eta>0$ that
$$
 \Pr_i(\text{all tests pass})\le e^{-\eta m}
     \quad\text{for every list of }m
       \text{ proper tests on disjoint coordinates}.                \tag{2}
$$
In particular this does not impose independence. The tests do not include arbitrary relations on two letters.

For a word $x$ use $R(i,j)x$ to denote application in each coordinate of the indicated group element. Let $0\le f_i\le1$ on $Q^k$.

**Theorem.** Under these assumptions, for every $\delta>0$ there is $a>0$, depending only on the fixed data and $\delta$, such that
$$
       \mathbb E_{i,x}f_i(x)\ge\delta
       \quad\Longrightarrow\quad
       \mathbb E_{i,j,x} f_i(x) f_j(R(i,j)x)\ge a.                  \tag{3}
$$
Here $i,j$ are independent with the stated law and $x$ is independent and uniform. In particular with vanishing maximum row mass we cannot have exact disjointness between all distinct rows at positive density.

One example is a family of words of permutations from $G$ satisfying (2) with every letter of $G$ used in every coordinate. Before the coordinate change take $R_t(i,j)=\sigma_t(i)^{-1}\sigma_t(j)$. Normalize the letters by left multiplying by $\sigma_t(o)^{-1}$, which does not change $R_t$. Then (1) is the commutator $\sigma_t(j)^{-1}\sigma_t(i)^{-1}\sigma_t(j)\sigma_t(i)$. Its values generate $G$, since $G$ is perfect. Take domains $D_i$ in the original coordinates and use the indicator of $R(o,i)^{-1}D_i$ in the new coordinates. Then the expression in (3) is the mean of $|P_jD_i\cap P_iD_j|/|Q|^k$ where $P_i$ acts by the word of permutations. Thus this is a case of the [permutation question](commutators.md). For example $G$ can be the alternating group on any fixed number of letters at least five.

As a dependent example, fix $G$ and an integer $l\ge3$, and let $k$ run through the multiples of $l$. Give each block of $l$ letters the uniform distribution on words with product $1$ in the given order, independently across the blocks. Any two letters are independent uniform, since fixing all but one letter specifies the remaining one uniquely. Each proper test has failure probability at least $|G|^{-2}$. From $m$ tests on disjoint coordinates one can choose at least $m/(2l)$ using disjoint blocks, proving (2). There are $|G|^{k-k/l}$ distinct words, an exponentially small fraction of the full space.

## The operator on one tensor of representations

First suppose no two of the maps after (1) are linked, in the sense that
$$
                R_t(i,j)=\phi(R_u(i,j))\quad\text{for every }i,j       \tag{4}
$$
for an automorphism $\phi$ of $G$ and $t\ne u$. We will remove this assumption below.

Choose a set of $s$ coordinates. For each of them choose a nontrivial irreducible unitary representation $\rho_t$ of $G$ and put $\rho=\bigotimes_t\rho_t$. In this section $R(i,j)$ denotes the vector in $G^s$ using only these coordinates. For scalars $|w(i,j)|\le1$ with $w(j,i)=\overline{w(i,j)}$ let
$$
               K v(i)=\mathbb E_j w(i,j)\rho(R(i,j))v(j)
$$
on the Hilbert space of functions of the row with values in the representation space, with the $L^2$ norm of the row law.

**Operator estimate.** Uniformly in the choices,
$$
                               \|K\|\le Ce^{-cs}                     \tag{5}
$$
for $C,c>0$ depending only on $G,b,\eta$. In particular the scalar weights need not be products over the letters.

Take a positive integer $L$ to be fixed shortly. Let $a_0,\ldots,a_L$ be independent rows called anchors. Given these anchors let $j_1,\ldots,j_L$ be further independent rows and form
$$
       r_h(j)=R(a_{h-1},j)R(a_h,j)^{-1},\qquad
       g=r_1(j_1)\cdots r_L(j_L).                                    \tag{6}
$$
Call a coordinate good if its anchors visit every letter in that coordinate. With $\epsilon=1/(4\log_2|G|)$, the probability of missing at least $\epsilon s$ coordinates is at most
$$
                        2^s b^s e^{-\eta\epsilon s(L+1)}.
$$
Indeed, for each such coordinate choose an omitted letter and apply (2) to each independent anchor. Fix $L$ large enough that this bound decays exponentially in $s$.

For any anchors with at least $(1-\epsilon)s$ good coordinates we claim that the law of $g$ satisfies the hypothesis of the [simple group Fourier estimate](simple-powers.md) on the good coordinates with rate $\eta/L$. A test there is a left coset of a proper subgroup $H$ on one coordinate, or a left coset of the graph of an automorphism on two coordinates. Work temporarily on just those coordinates, writing $H$ also for the graph subgroup in the latter case.

First there is a step $h$ such that the projected $r_h(j)$ do not all belong to $H$ as the row $j$ varies. For one coordinate, otherwise every ratio of two successive anchor entries in the column indexed by $j$ is in $H$. Multiplying along the path and using the occurrence of the base letter shows that all entries are in $H$, contrary to generation.

For two coordinates, write $t,u$ for them and suppose instead that every step has
$$
    R_t(a_{h-1},j)R_t(a_h,j)^{-1}
           =\phi\big(R_u(a_{h-1},j)R_u(a_h,j)^{-1}\big)
                                \qquad\text{for all }j.              \tag{7}
$$
For each $j$ this implies $R_t(a_h,j)=\phi(R_u(a_h,j))c(j)$ with a common right factor for all $h$. The factors need not vanish for an arbitrary column at this point. For an anchor column $j=a_l$, use $h=l$ to get $c(a_l)=1$. By taking inverses we therefore have $R_t(i,a_l)=\phi(R_u(i,a_l))$ for every **anchor** $i$.

We justify the extension to general columns carefully. For any row $j$ take an anchor $a_l$ having its $t$-letter and an anchor $a_m$ having its $u$-letter. On a column $j$ evaluated at each anchor $a_h$, the two vectors in (7) before taking successive ratios are respectively the $t$-column of $a_l$ and the transformed $u$-column of $a_m$. Thus the $t$-columns of $a_l$ and $a_m$ on the anchors differ by the fixed right factor $c(j)$. Evaluate at an anchor with the base $t$-letter. Both entries there are $1$, so $c(j)=1$. This gives the equality on all anchor rows and all columns. By inversion it holds for all rows on anchor columns. For arbitrary $i,j$, replace $i$ by $a_l$ with the same $t$-letter. The $u$-rows of $i,a_l$ coincide on anchor columns by this last equality, hence on every column since the $u$-letters were all visited. Now the two-coordinate equality holds everywhere, contradicting the exclusion of (4). This proves the claim about a step outside $H$.

Choose the **last** such step for each test in a list of $m$ disjoint tests. These choices depend only on the anchors and subgroups. At least $m/L$ tests have the same chosen step $h$. Fix all the other rows in (6). The later factors project into $H$, and the earlier ones change the prescribed left coset. Thus each of the chosen tests is a requirement that $r_h(j_h)$ lie in a specified left coset of its $H$. This is a proper test on the row $j_h$, because the projected values include the identity at $j_h=o$ and some value outside $H$. It has the required form in (2), a unary membership or equality of two functions. Applying (2) and then averaging over the other rows proves the Fourier hypothesis.


Expand $K^{2L}$, taking anchors at the even times. Between any two unit vectors of functions its matrix element is
$$
     \mathbb E_{a_0,\ldots,a_L}
       \left\langle u(a_0),\,\mathbb E_{j_1,\ldots,j_L}
           W\rho(g)\ v(a_L)\right\rangle,
 \qquad W=\prod_{h=1}^L w(a_{h-1},j_h) w(j_h,a_h).
$$
For the good choices of anchors the inner operator norm is exponentially small by the Fourier estimate, using the conditional expectation of $W$ given $g$ as weight. For the other choices use the trivial bound one. The second moment of $\|u(a_0)\|\|v(a_L)\|$ equals one by independence. Cauchy–Schwarz bounds the contribution from the exceptional choices by the square root of their probability. This proves an exponential bound for $\|K^{2L}\|$. Since $K$ is self-adjoint and $L$ is fixed, (5) follows.

## Applying the estimate to words

Partition the original coordinates into classes under (4), keeping one representative per class. For each discarded coordinate in a class choose the automorphism witnessing the relation to that representative. On the product of the letters in one class there is a $G$-action, applying the corresponding automorphism to the acting element before each letter action. Each transition acts in this way. It therefore preserves each orbit in the class. Decompose the state space into products of such orbits, with an independent orbit choice per class weighted by size.

For each fixed product choose a base point in each orbit and pull the functions back to the product of copies of $G$ under the maps taking a group element to its translate of the base point. These maps send uniform measure to uniform measure and intertwine left translations. This step keeps the individual letter spaces bounded in size even for classes containing an unbounded number of original coordinates. The representative labels still satisfy (2). The reduced maps have no links.

On the lifted product let
$$
                     h_i(x)=\mathbb E_j f_j(R(i,j)x).
$$
In a coordinate the pullback $f(x)\mapsto f(gx)$ is the unitary left regular representation evaluated at $g^{-1}$. In the operator proof one can therefore use the maps $R(i,j)^{-1}$ in place of $R(i,j)$. They have the same base normalization, inverse symmetry, generation and links. Decompose the mean-zero functions of a coordinate orthogonally into nontrivial irreducible representations. For $S$ a set of coordinates use subscript $S$ for the orthogonal projection to the tensor product of mean-zero spaces in $S$ and constants off $S$. Estimate (5) with weights one and orthogonality give
$$
       \mathbb E_i\sum_{|S|>d}\|(h_i)_S\|_2^2
                 \le C^2 e^{-2cd}\ \mathbb E_i\|f_i\|_2^2 .
$$
The [Gaussian replacement result](gaussian-crossings.md) now gives a positive common lower bound in (3) on every lifted product of mean at least $\delta/2$. Indeed the number of possible local maps is finite up to relabelling. Encode the particular map along with its type, with arbitrary transitions between labels of different maps which never occur in one coordinate. A sequence violating the lower bound with bounded word length can be padded by unused coordinates with identity action and functions independent of them. This puts it under the same Gaussian result. Products of mean at least $\delta/2$ have total weight at least $\delta/2$, and the contribution elsewhere is nonnegative. This proves (3).

## What can be made regular by restriction?

There is an elementary way to enforce (2) at small cost in log cardinality. It illustrates the remaining limitation of the result.

**Restriction lemma.** Start with $r$ rows of equal probability and $k$ maps to alphabets of size at most $b$. For every $\theta>0$ there is some $\eta>0$ depending only on $b,\theta$ and a subset of at least $r e^{-\theta k}$ rows whose uniform law satisfies (2) on its actual alphabets. If every row has domain density at least $\delta$ then this lower bound on each domain persists.

Here are the details. Count unary functions to $\{0,1\}$, regarded as functions on the current rows, that factor through one of the $k$ letters. On restriction these functions can merge or become constant. Let $F$ be the number of **distinct nonconstant** such functions, at most $2^b k$. Also count the incidences of nonconstant functions with the coordinates through which they factor, at most $2^b k$. Both numbers can only decrease. Choose an integer $M$ so large that $(\log 2)2^b/M\le\theta/2$.

If a nonconstant function factors through at least $M$ coordinates, restrict to its more frequent bit value. This costs at most $\log 2$ in the log of the number of rows and destroys at least $M$ incidences. Use this rule whenever available.

Otherwise, if a list of $m$ disjoint proper tests violates (2), restrict to the common success event. This costs at most $\eta m$. Each unary test makes a nonconstant bit constant. Each equality test equates two previously distinct bits, by taking the indicator of one output value on which the functions differ at a failing row. At least one of the two bits was nonconstant since the joint success event is nonempty. Choose one such nonconstant bit per test. Since the tests use disjoint coordinates, at least $m/M$ distinct bits were chosen. After restriction each chosen bit becomes constant or belongs to a class containing at least two previously distinct bits. A merging class of size $l\ge2$ loses $l-1\ge l/2$ from $F$ if it stays nonconstant. Thus $F$ decreases by at least $m/(2M)$. Take $\eta>0$ with $2M2^b\eta\le\theta/2$. The total charge of the second rule is at most $\theta k/2$, and that of the first is at most $\theta k/2$. The process terminates, proving the lemma.

The lemma allows the selection of exponentially many rows from exponentially many original rows, with a smaller exponent. But (1) on the remaining letters need no longer generate $G$. For instance three letters after normalization give at most one element and its inverse, hence only a cyclic group. The theorem does not address these mixed group actions. Also no word decomposition into actions on a fixed alphabet is assumed in the original problem.


## Finite checks

The [integer calculation](../experiments/simple_crossings.py) checks commutator normalization and the product-one example in the alternating group on five letters. It tests the step from successive ratios to full links on 21,602 pairs of letter tables and anchor lists, including examples without a base pair among the anchors. It also checks the rank and Hamming distance inequalities on all invertible binary matrices of order three and the decrease of the number of distinct bits on all 255 nonempty supports on three binary letters. The [archived run](../outputs/simple-crossings.txt) is reproduced by `python3 -B experiments/simple_crossings.py`. These checks do not prove the asymptotic statements.

