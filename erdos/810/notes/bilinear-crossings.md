# Arbitrary binary row sets of positive rate under bilinear translations

28 December 2026. A restricted result for Erdős problem 810. The rows need not be sampled independently. The limitation is the dimension of a bilinear description of the crossings.

## Result

Let $V=\mathbb F_2^n$ and $U=\mathbb F_2^k$, with $k\le Cn$. Let $B:V\times V\to U$ be alternating bilinear, so in particular it is symmetric. Let $A\subseteq V$ have at least $2^{\alpha n}$ elements for a fixed $\alpha>0$. For each $i\in A$ take a set $D_i\subseteq U$, subject to
$$
                  D_i\cap (D_j+B(i,j))=\varnothing
                                 \qquad(i\ne j).                    \tag{1}
$$

**Theorem.** Uniformly over these choices, as $n\to\infty$,
$$
                     \mathbb E_{i\in A}|D_i|/|U|\longrightarrow0 .
$$
Here and below the rows are uniform on the indicated set. We may assume $\alpha\le1$ and $C\ge1$.

Two lemmas used below have separate proofs. The [moment lemma](alternating-moments.md) describes the additive relations of nonnegligible weight in a sparse space of alternating forms. The [limit lemma](alternating-limits.md) shows that the resulting low rank Fourier series, under exponential decay and a condition that no small subspace meets many of the supports, cannot develop an atom at zero if their means stay away from zero.

We use the exact disjointness in (1). Conditioning on row subspaces can reduce the number of rows by an exponential factor. A hypothesis of $o(1)$ average crossing density would not justify that step.

## A phase estimate

Fix $\eta>0$. Let $\mu$ be a law on a binary vector space $V$ satisfying
$$
             \mu(v+F)\le 2^{-\eta\operatorname{codim} F}             \tag{2}
$$
for every affine subspace. For a scalar alternating form $a$ of rank $r$ on $V$ set
$$
              K_a g(i)=\mathbb E_{j\sim\mu}(-1)^{a(i,j)}g(j).
$$
There are constants $c>0,C_1$ depending only on $\eta$ such that
$$
                         \|K_a\|_{L^2(\mu)\to L^2(\mu)}
                             \le C_1 e^{-cr}.                      \tag{3}
$$

This is an approximate duality estimate. The spectrum argument is related to [Ben-Sasson, Lovett and Zewi, §2](https://arxiv.org/abs/1111.5884). We include it to explain the use of (2) for arbitrary weights.

Quotient by the radical and choose separate bases on the two sides. The phase becomes $(-1)^{x\cdot y}$ with two laws $\mu_1,\mu_2$ on $\mathbb F_2^r$, each satisfying (2) by lifting affine subspaces. If the norm is $\lambda$, then
$$
 \lambda^4\le \operatorname{tr}((K_a K_a^*)^2)
          =\mathbb E_{x,x'\sim\mu_1}|\widehat\mu_2(x+x')|^2 ,
 \qquad
 \widehat\mu_2(u)=\mathbb E_{y\sim\mu_2}(-1)^{u\cdot y}.
$$
Suppose along a sequence $r\to\infty$ we have $\lambda=2^{-o(r)}$. Put $\gamma_0=\lambda^2/2$, $\gamma_{j+1}=\gamma_j^2/2$, and $S_j=\{u:|\widehat\mu_2(u)|\ge\gamma_j\}$. Every atom of $x+x'$ has mass at most $2^{-\eta r}$. Thus $|S_0|\ge2^{\eta r-o(r)}$. For independent uniform $u,v$ in $S_j$ we have
$$
                     \Pr[u+v\in S_{j+1}]\ge\gamma_j^2/2 .
$$
Indeed square the expectation over $u$ of $(-1)^{u\cdot y}$ times the sign of $\widehat\mu_2(u)$ and average in $y$. Jensen gives a lower bound $\gamma_j^2$ and the expansion is bounded above by $\mathbb E_{u,v}|\widehat\mu_2(u+v)|$.

Take $l\to\infty$ sufficiently slowly that $\gamma_l=2^{-o(r)}$. Since $|S_l|\le2^r$, some $j<l$ has $|S_{j+1}|\le2^{r/l}|S_j|$. The polynomial Balog–Szemerédi–Gowers theorem in the form of [Theorem 2.2 here](https://arxiv.org/abs/1111.5884) now gives a subset of $S_j$ of size at least $2^{-o(r)}|S_j|$ with doubling at most $2^{o(r)}$. By the [polynomial Freiman–Ruzsa theorem of Gowers, Green, Manners and Tao, Theorem 1.2](https://arxiv.org/abs/2311.05762), this subset is covered by $2^{o(r)}$ cosets of one subspace $H$ of size at most the size of the subset. Some coset $v+H$ thus contains a fraction at least $2^{-o(r)}$ of its own size in $S_j$, with $\dim H\ge\eta r-o(r)$. Orthogonality gives
$$
 2^{-o(r)}\le\mathbb E_{u\in v+H}|\widehat\mu_2(u)|^2
       \le\Pr_{y,y'\sim\mu_2}[y+y'\in H^\perp]
       \le 2^{-\eta\dim H}.
$$
This is impossible. The sequential contradiction gives (3), enlarging the constant to include bounded ranks.

## Preparing the rows and the output space

Suppose the mean density is at least $\delta>0$ along a sequence. We will retain a smaller instance with at least $2^{\alpha n/2}$ rows and mean density at least $\delta/2$. Here $n$ always denotes the **initial** input dimension. In a current instance write $V',U'$ for the spaces, $A'$ for the rows, $f_i=1_{D_i}$, and $B'$ for the form. We first pass to the span of the values of $B$ as output space by restricting all domains to one common uniform coset of that span and translating back. The expected density is unchanged. At all further steps the values of the form span the output space. Its dual embeds by
$$
                \chi\mapsto a_\chi=\chi B'\in\bigwedge^2 (V')^* .
$$
Denote the image by $L$ and the support of $a_\chi$ by $S_\chi$. With probability-normalized Fourier coefficients on $U'$, use the energy
$$
   \mathcal E=\mathbb E_{i\in A'}\sum_\chi
             2^{-\operatorname{rank}a_\chi}|\widehat f_i(\chi)|^2
           \ \le\ 1 .                                                \tag{4}
$$


Here are the operations. In a split of rows, choose the part with probability given by its fraction of rows. We always restrict the domains to that part. If the rows retained lie in an affine space $a+F$, we can translate them to $F$ and use the restricted form there. In doing so we translate each domain in row $a+i$ by $B'(a,i)$, since
$$
          B'(a+i,a+j)=B'(i,j)+B'(a,i)+B'(a,j).
$$
This preserves (1) and the Fourier magnitudes. Now take as output the span $U''$ of $B'(F,F)$. Again restrict all translated sets to one common uniform coset of $U''$ in $U'$ and translate to $U''$. These operations preserve the mean density in expectation. For each new frequency the expected squared Fourier coefficient equals the sum of the old squared coefficients over its extensions. In fact restricting to a random translate adds the coefficients with the translation phases and distinct phases are orthogonal. One can sample the translating element uniformly in all of $U'$.

When $F=E^\perp$ for $E\le (V')^*$, the new forms are the projections $\pi_E a_\chi$ in the notation of the moment lemma, since $F^*=(V')^*/E$. The loss in output dimension is $\dim(L\cap\ker\pi_E)$. Ranks can only decrease. If $S_\chi\cap E\ne0$, the projected support is contained in the image of $S_\chi$ in the quotient and the rank drops by at least one. Thus $\mathcal E$ cannot decrease in expectation. On splitting into all cosets of $F$, the expected increment is at least
$$
          J(E)=\mathbb E_{i\in A'}\sum_{\chi:S_\chi\cap E\ne0}
               2^{-\operatorname{rank}a_\chi}|\widehat f_i(\chi)|^2 .
$$

Choose a small $b>0$ with $6b/\alpha<\delta/2$, and large fixed $M$ with $C/M\le b$. At each stage do the first available operation below. Ties can be broken arbitrarily.

1. If $\dim(L\cap\ker\pi_E)>M\dim E$ for some $E$, split into all cosets of $E^\perp$ and restrict as above. The expected loss of $\log_2 |A'|$ at this step is the entropy of the coset index, at most $\dim E$. The total of these charges along each path is at most $Cn/M$ by the loss in output dimension.
2. If $J(E)>\dim E/(bn)$ for some $E$, split into all cosets of $E^\perp$ and restrict. The expected loss of $\log_2|A'|$ is at most $bn$ times the expected energy increment. Since all steps have nonnegative expected increment and $\mathcal E\le1$, these steps together cost at most $bn$ in expectation.
3. If (2) fails for the uniform law on $A'$, take a violating coset of codimension $s>0$ and mass $p>2^{-\eta s}$. Split into that coset and its complement in $A'$. In the first branch restrict the ambient input and output as above. In the complementary branch keep the spaces and the form as they are. The expected loss in the log of the number of rows is the binary entropy $h_2(p)$ and the expected input dimension loss is $ps$. Choose $\eta$ so small that $h_2(p)\le bps$ throughout this range. Indeed $h_2(p)/p$ decreases with $p$, and $h_2(2^{-t})/(2^{-t}t)=O(1+\log_2^+(1/t))$ for $t>0$. Use $t=\eta s\ge\eta$. The total expected cost of this operation is at most $bn$.

The process terminates with a finite tree for each $n$. Either the input dimension decreases or the row set strictly shrinks. The sum of the three expected losses is at most $3bn$. The probability of ending with fewer than $2^{\alpha n/2}$ rows is at most $6b/\alpha<\delta/2$. Since expected final density is at least $\delta$, some remaining branch has density at least $\delta/2$ and the stated number of rows.

On this branch the law satisfies (2) with the fixed $\eta$, the form space satisfies (1) of the moment lemma with constant $M$, and $J(E)\le\dim E/(bn)$. In particular the averaged squared coefficients at each bounded rank place negligible mass on supports meeting any given subspace of dimension $o(n)$.

## The average at a row

For this final instance put
$$
             h_i(x)=\mathbb E_{j\in A'} f_j(x+B'(i,j)).
$$
The mean in $x$ is the final density for every $i$. For a fixed frequency $\chi$ the list of coefficients $\widehat h_i(\chi)$ is obtained by applying $K_{a_\chi}$ to the list $\widehat f_j(\chi)$. By (3) and Parseval,
$$
       \mathbb E_i\sum_\chi e^{c\,\operatorname{rank}a_\chi}
                              |\widehat h_i(\chi)|^2\le C_1^2.         \tag{5}
$$
For each individual $i$, Jensen also gives
$$
       |\widehat h_i(\chi)|^2\le \mathbb E_j|\widehat f_j(\chi)|^2.
$$
Thus the coefficient arrays of every row are diffuse at each fixed rank, uniformly in the choice of row, by the bound on $J(E)$. Select one row of density at least $\delta/4$ in which the sum in (5) is bounded by $8C_1^2/\delta$. Such a row exists by Markov's inequality and the mean density lower bound.

Along a further subsequence the final density converges to a positive number and the law of $h_i$ on the selected row has a weak limit, since its values lie in $[0,1]$. Index the coefficients by $a_\chi$, putting zeros elsewhere. Uniform evaluation on the dual of the whole exterior square has the same law as uniform evaluation on $U'$, because the restriction to $L$ is uniform. The [limit lemma](alternating-limits.md) therefore says the limiting law has no atom at zero.

But for every $x\in D_i$ condition (1) gives $h_i(x)=1/|A'|$. These values tend to zero on a fraction at least $\delta/4$ of the input words, forcing an atom of mass at least $\delta/4$ at zero. This proves the theorem.


## Application to permutations

Here is a consequence for the [permutation formulation](commutators.md). Suppose $r$ permutations $P_i$ on $\Omega$ satisfy
$$
                  P_i D_j\cap P_j D_i=\varnothing\quad(i\ne j).
$$
Suppose $r\to\infty$ and $|\Omega|\le r^C$ for some fixed $C$. Let $G$ be the group generated by these permutations and $Z$ its centre. Suppose $G/Z$ is elementary abelian of exponent dividing two and $|G/Z|\le r^C$.

Then the average density of the domains tends to zero. To prove this, set $E_i=P_i^{-1}D_i$. The condition becomes
$$
                   E_i\cap [P_i,P_j] E_j=\varnothing,\qquad
                   [P_i,P_j]=P_i^{-1}P_j^{-1}P_iP_j .
$$
Commutators are central, so are multiplicative in each variable and depend only on the two cosets. Since squares are central too, the commutator subgroup is elementary abelian, and the commutator is an alternating bilinear map from $G/Z$ in both variables.

If the mean density were bounded below, keep a positive fraction of the rows of density bounded below. Within any one coset their $E_i$ are disjoint, so retaining one per coset still gives $\Omega(r)$ rows. Choose one orbit of the commutator subgroup on which the average density in these rows is at least the overall average on them, by weighting orbits by their sizes. On this orbit the subgroup acts by translations of its quotient by a point stabilizer. The quotient has dimension at most $C\log_2 r$, and the dimension of $G/Z$ lies between $\log_2 r-O(1)$ and $C\log_2 r$. We have an instance of the theorem, which contradicts this density.

In particular, take any fixed finite permutation group whose quotient by its centre is elementary abelian of exponent dividing two. Let the rows act on words of length $l$ letter by letter by elements of this group. If $r\ge 2^{\beta l}$ for a fixed $\beta>0$, both size conditions above hold, even when the words of permutations are chosen in an arbitrary dependent way. A subgroup of the direct power still has central squares and commutators. This includes the symmetries of a square. The [bounded-level argument](commutators.md) for class two groups treated $r$ comparable to the size of the state space with no upper bound on the size of the group. Here $r$ can be a small power of that size, with a restriction on the central quotient.

Another application is a finite alphabet of row types, with a vector of binary translation bits assigned to each unordered pair of types and zero on equal types. Concatenate these shifts coordinatewise for row words of length $l$. Encode a type as a coordinate vector on its alphabet. The shift rule extends bilinearly in these vectors, and the diagonal and symmetry conditions make the extension alternating. Thus the theorem applies to any exponentially large set of distinct words, with no law imposed on the letters.

These conclusions do not give a bilinear description of the general permutations in problem 810. Nor can one discard the output dimension restriction in this proof. In the formal model $B(i,j)=i\wedge j$ on $n$ bits, the output dimension is $\binom n2$. Translating the domains by $Q(i)=(i_a i_b)_{a<b}$ turns (1) into avoidance of differences $(v,Q(v))$ for every $v\ne0$ in the set of pairs of row and word, since $Q(i+j)=Q(i)+Q(j)+i\wedge j$. These are the differences given by cliques with all loops in the graph-code language (Definition 1.1(i)) of [de Rancourt, Dodos and Tyros](https://arxiv.org/abs/2602.03298). The sparsity hypothesis of the moment lemma fails in the full exterior square.


## Finite checks

The [exact experiment](../experiments/bilinear_crossings.py) compares the operator formula and the Fourier restriction identity in 84 small examples with varying input and output dimensions. It checks all four-bit exterior square ranks and the number of ordered splittings into two independent planes, and illustrates the fourth and sixth moments for distinct coordinate planes. Finally it checks the change from domains to commutators for all pairs of symmetries of a square and all subsets of the four vertices. The [archived output](../outputs/bilinear-crossings.txt) is obtained by running `python3 -B experiments/bilinear_crossings.py`. These checks use integers and fractions. They do not test the asymptotic extraction or prove convergence to a Gaussian law.

