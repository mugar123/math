# Arbitrary lists of permutations acting letter by letter on five symbols

28 December 2026. A restricted result for Erdős problem 810.

## The theorem

Let $1\le |Q|\le 5$ and let $\Omega=Q^n$. For each of $r$ rows let $P_i$ be a permutation acting separately on the $n$ letters by arbitrary permutations of $Q$. The list may have repetitions and arbitrary dependencies. Choose $D_i\subseteq\Omega$ with
$$
                       P_jD_i\cap P_iD_j=\varnothing\quad(i\ne j).             \tag{1}
$$

**Theorem.** For every fixed $\alpha>0$, if $r\ge\exp(\alpha n)$ then
$$
                  \frac1r\sum_i\frac{|D_i|}{|\Omega|}=o(1)
                  \qquad(n\to\infty)
$$
uniformly in all the data.

We prove the following version. For each of $n$ coordinates give every row a label in an alphabet of size at most $b$, for a fixed integer $b\ge2$. Each coordinate has a finite nonempty state set with an action of a subgroup of $A_5$. States in the product have the uniform law. For each pair of labels at that coordinate specify a transition in that subgroup, the identity on the diagonal and inverted on reversing the pair. Let $R(i,j)$ be the resulting product transition. For functions $0\le f_i\le1$ require
$$
               f_i(x) f_j(R(i,j)x)=0\qquad (i\ne j).                        \tag{2}
$$
Under the same row count hypothesis the average of $f_i$ over rows and states tends to zero. This version also allows a different action in each coordinate.

Indeed in (1) use the local permutations themselves as labels, $R(i,j)=P_i^{-1}P_j$ and $f_i=1_{D_i}$. For any row $o$ the change of state $x=R(o,i)y$ in row $i$ replaces $f_i$ by $f_i(R(o,i)y)$ and the transitions by
$$
             R(o,j)^{-1} R(i,j) R(o,i).                                    \tag{3}
$$
Each new component is even since the signs cancel. View the even permutations on $Q$ as a subgroup of $A_5$ by fixing any extra symbols. We use the action of this subgroup on $Q$ itself. The label bound is at most $120$, and the use of (3) preserves label dependence.

The proof uses the [estimates for products of groups](mixed-powers.md) and [the two estimates for alternating forms](mixed-alternating.md). The first gives a bound for many nonconstant factors after certain restrictions on the row labels. The second handles all translations, even when they are dependent on those labels. We must choose restrictions that allow the two estimates to hold at once.

## Groups and changes of state

We first describe the operations on states. They may replace a product of state spaces by a different product. Every replacement preserves (2) and preserves mean density in expectation. Choices of an orbit always use probabilities proportional to orbit size. If a group acts on an orbit, pulling functions back by $g\mapsto g x_0$ gives the uniform measure on that orbit and intertwines left multiplication with the given action.

Every proper subgroup of $A_5$ is either elementary abelian or one of
$$
   (\mathbb F_3,+)\rtimes C_2,\qquad
   (\mathbb F_5,+)\rtimes C_2,\qquad
   (\mathbb F_4,+)\rtimes C_3 .                                           \tag{4}
$$
The actions are as in the group estimate. To see the list, an intransitive subgroup fixes a letter or preserves a partition of sizes two and three. The corresponding ambient subgroups are $A_4$ and $S_3$. In $A_4$ the normal four-group is the additive group of $\mathbb F_4$ and an element of order three cycles its nonzero elements, so no nonzero proper part of that plane is invariant. For a transitive subgroup its order is divisible by five. By the simplicity of $A_5$ a proper subgroup has index at least five, using the coset action. Thus this order is five or ten. Its Sylow group of order five is normal, and its normalizer in $A_5$ is dihedral of order ten, since there are six such Sylow groups and an involution inverts a five-cycle. These descriptions give (4) and all their subgroups.

There will be three kinds of state factors.

* A **base** $U=\prod_p U_p$ for $p=2,3,5$, with $U_p$ vector spaces over the prime fields. Transitions are translations by $B(z_i,z_j)$ with $z_i\in V=\prod_p V_p$ row features. Each $B_p:V_p^2\to U_p$ is alternating bilinear, and the values on the entire input span the output.
* A **simple factor** with state $A_5$ and transitions by left multiplication generating $A_5$. Its label is one of the original labels.
* An **affine factor** with state a nonzero space $X$, either $\mathbb F_3^{d_3}\times\mathbb F_5^{d_5}$ with $\ell=2$ or $\mathbb F_4^{d_4}$ with $\ell=3$. The actions
$$
                        x\longmapsto v+\omega^j x                    \tag{5}
$$
generate $X\rtimes C_\ell$. Here $\omega$ denotes negation for $\ell=2$ and a fixed generator of $\mathbb F_4^\times$ for $\ell=3$. We call $j$ the quotient label of the transition. A factor uses a set of $t$ original coordinates for its row label, taking their tuple of original labels. Its prime dimension $d=\log_3|\mathbb F_3^{d_3}|+\log_5|\mathbb F_5^{d_5}|$ in the first case, or $2d_4$ in the second, satisfies $d\le 2t$. Its quotient table is a function of one original label per row, chosen among its $t$ coordinates.

The last two kinds will be called active. The sets of original coordinates used by active factors are disjoint. They may also occur in the features of the base. We fix a large integer $M\ge2$ below and keep $t\le M$. Set $B_0=b^M$.


### The base

Whenever an elementary abelian group occurs with left translations depending on a row label of size $B_0$ or less, add it to the base. This works also for a product of elementary abelian groups of different primes. Use fresh input coordinates, one unit vector for each possible label at each prime needed. The table extends to an alternating bilinear map by assigning its values on pairs of basis vectors. The zero diagonal and inverse symmetry are exactly what is needed. Take a direct sum with the existing input and output and introduce no cross terms. Thus the rank contributed by any character of one such addition is at most $3B_0$. These new features can depend arbitrarily on the old ones.

Restrict to the span of the values of the base form as output whenever necessary. All its cosets are preserved by transitions, so keep a common random coset, translating back. Similarly if the current features lie in $a+F$ we can use $F$ as the input by translating these features back and changing states. For old feature $a+i$ write the old state as the new state plus $B(a,i)$. The identity
$$
                 B(a+i,a+j)=B(i,j)+B(a,j)-B(a,i)
$$
then leaves $B(i,j)$ as the new transition, and we restrict the output span again. These changes apply just to the base.

### The active factors

Initially apply (3), take the subgroup of values generated in each coordinate, choose an orbit of this subgroup and lift to its regular action. For an elementary abelian group introduce a base factor. For a group in (4), its regular action on $(x,k)$ is $(v+\omega^j x,j+k)$. Place $k$ in the base and use $x$ as an affine factor with $t=1$. The remaining case gives a simple factor. These steps form the initial system before any energy is measured.

Initially and whenever we pass to a subset of rows, choose a base row $o$ among them and apply (3) on the active factors alone. This makes all transitions to and from $o$ trivial. The new tables still depend just on their respective labels. Before testing the six rules below, restore generation and remove links as follows. Both conditions always refer to pairs of rows present at the current stage.

1. For a simple factor whose generated subgroup is now proper, choose a coset orbit and identify it with the regular action of that subgroup. Make the same conversion as at initialization. For two remaining simple tables linked by an automorphism, restrict to an orbit of the associated diagonal action on the product. This is free, so its orbit is a single regular copy of $A_5$ using just one of the two labels. The other original coordinate ceases to be active.
2. In (5) if all quotient labels vanish, put the translations on the entire space into the base. If the quotients still generate $C_\ell$, let $X'$ be the translation subgroup of the generated group. An element projecting to $1$ has a fixed point since $1-\omega$ is invertible. Translate the origin to it. Now the group is $X'\rtimes C_\ell$. The subgroup $X'$ is a product of subspaces over the stated fields. In the first case this follows by separation of the primes. In the second it follows from invariance under multiplication by $\omega$. Choose an invariant complement using the same fields. On the complement choose a random orbit for the scalar action. A singleton can be dropped, and any other orbit is a regular $C_\ell$ with shift $j$ and goes to the base. Keep $X'$ as the active factor if nonzero. Its original label set is unchanged. When $X'=X$ nothing needs to be changed.
3. Group the remaining affine factors with the same $\ell$ whose quotient tables agree up to an automorphism of $C_\ell$. Leave singleton classes unchanged. If a class has at least two members and their combined number of original coordinates is at most $M$, merge the class. Use the same quotient table throughout, applying the Frobenius map $x\mapsto x^2$ to the factors with the inverse quotient in the case $\ell=3$. The result acts by (5) on the direct product. Apply step 2 there. The quotient table still uses just the one original label of a representative. If the combined size exceeds $M$, first split the rows by the original label determining the quotient of one member. On each part all quotient tables in the class are zero, since the representative sees identical labels. Convert the members separately to the base. This uses at most $\log b$ of row entropy and retires more than $M$ original coordinates at once. Normalize the other active factors again on the selected rows.

In every row split, including those below, choose a part with probability given by its fraction of the rows. The expected change in the logarithm of the row count is minus the entropy of the split. No restriction costs row entropy unless rows are split. All choices of state orbits are independent of the row being evaluated. In particular (2) continues to hold even if some label occurs in nearly every remaining row.


## Cost of a Fourier component

At any stage decompose each row function orthogonally into components $f_{i,\chi,S}$. Here $\chi$ is a character of the base and $S$ is a set of active factors. Use mean-zero functions on the factors in $S$ and constants off $S$. Use the uniform probability norm on states. Write $a_\chi=(\chi_p B_p)_p$ where the linear functional for each character is taken before applying $e_p$, and put $r_\chi=\sum_p\operatorname{rank}(\chi_p B_p)$. The image of the dual at $p$ is a space $L_p$ of alternating forms on $V_p$. The parametrization is injective by the span condition.

Assign an integer $h_D$ to each active factor $D$ as follows, with $J=3B_0+1$.
$$
 \begin{split}
 h_{\rm simple}&=J((2M+1)M+1),\\
 h_{\rm affine}(t,d)&=J((2M+1)(M-t)+d+1).
 \end{split}
$$
In particular all these integers are bounded independently of $n$. Define
$$
      c(\chi,S)=r_\chi+\sum_{D\in S} h_D,\qquad
      \mathcal E=\mathbb E_i\sum_{\chi,S}2^{-c(\chi,S)}
                                \|f_{i,\chi,S}\|_2^2\le1.                     \tag{6}
$$

The expected energy is nondecreasing under the changes above. We give the details, as a restriction on the active state can introduce a new base frequency even if a component stays nonconstant on the new active state.

* A change of coordinates by (3) is a permutation on each factor in each row. Changes of base origin multiply Fourier coefficients by phases. These preserve the decomposition up to unitary transformations within each component. For an input restriction $F_p=E^\perp$, the new forms are exterior projections modulo $E\le V_p^*$, and restriction to a coset of the output span restricts each character to that span. Ranks cannot increase, and the rank drops by at least one whenever the old support at $p$ meets $E$ nontrivially. Indeed the new support lies inside the projected old support.
* Any replacement of active factors acts only on its own inputs and creates at most one new active factor. If none of these inputs belongs to $S$, the component remains constant in all the new variables of this operation. Otherwise any new base character introduced has rank at most $3B_0$ in the fresh inputs. A simple factor changing to an affine factor decreases $h$ by at least $J$. A shrinkage of positive affine dimension with the same labels decreases $h$ by at least $J$. In an affine merger the new $t$ is strictly larger than each old one and $d\le2M$, so the new $h$ is smaller than each old one by at least $J$. If a factor disappears its entire cost is available. For a large class converted separately, count this argument once per member. Finally merging simple factors introduces no base variable. It uses a single simple cost if the result is nonconstant, covered by any one old nonconstant input. Therefore each old component produces only components of cost at most its own. Retirement of a nonconstant active factor by fixing its entire label gives a **strict** drop, since its table is then trivial and its states can be evaluated at a random common point.
* To justify the squared norms in this comparison, at a fixed row the map to the direct sum over random choices of states, with the branch probabilities in the norm, is an isometry. This follows by the orbit weights and the equal fibres of each lift. For every integer $l$ the old subspace of costs $\le l$ maps into the new subspaces of costs $\le l$ in that direct sum. Consequently the expected squared norm of the new projection at that threshold is at least the squared norm of the old projection. Indeed the projection onto the image of the old subspace already has the latter squared norm. The same holds for any larger list of old components whose images have cost at most $l$. Sum with weights $2^{-l-1}$ for $l\ge0$. This gives the claim, with an additional gain of at least the old weighted mass of any components known to decrease in cost by one or more. At a row split take the weighted average of this comparison over its parts.

There is a constant $K=K(b,M)$ independent of all later parameters such that along every branch the sum of all initial and newly introduced input and output dimensions is at most $Kn$, and the total number of initial and newly created active labels is at most $Kn$. Indeed simple factors leave that class only once, and mergers decrease the active count. The sum of prime dimensions of affine factors increases only at the introduction of a new one from a single letter, by at most two per original coordinate. It can therefore drop at most $2n$ times by a positive amount. Each introduction, removal, merger and dimension drop uses at most a bounded number of new variables of bounded dimension. Keeping the same label after changing a table requires no new label. At most $2^{B_0}$ Boolean functions factor through one such label. Enlarge $K$ so that even the total number of their incidences introduced, counting each label separately, is at most $Kn$.


## Selecting the rows

Suppose the mean density is at least $\delta>0$ along a sequence. Choose $\beta>0$ so small that $14\beta/\alpha<\delta/2$, and then $M$ so large that $(\log b)/M\le\beta$. The oversized mergers in step 3 above cost at most $\beta n$ combined, since their retired coordinates never return. Having fixed $K$, we will spend at most $\beta n$ in expectation on each of six further rules. After each rule restore the active conditions as above and ensure the span condition on the base.

Write $w_{\chi,S}=2^{-c(\chi,S)}\mathbb E_i\|f_{i,\chi,S}\|_2^2$. For a prime $p$ and a subspace $E\le V_p^*$ let $J_p(E)$ be the sum of these weights where the support at $p$ meets $E$ nontrivially. Write $J_D$ for their sum where $D\in S$. In the first two rules a split by $E$ means splitting the features into all cosets of $E^\perp$ at $p$ and carrying out the input and output restrictions. It costs at most $(\log 5)\dim E$ and gains at least $J_p(E)$ in expected energy.

1. Choose $C_0$ with $K\log 5/C_0\le\beta$. If (2) of [the mixed limit estimate](mixed-alternating.md) fails for any $p,E$, split by $E$. The number of output dimensions lost at this prime is $\dim(L_p\cap\ker\pi_E)> C_0\dim E$. The budget follows from the dimension count.
2. If $J_p(E)>(\log 5)\dim E/(\beta n)$, split by $E$. The expected cost is at most $\beta n$ times the expected energy gain. Since all steps have nonnegative expected gain and (6) is bounded by one, this suffices.
3. If $J_D>(\log B_0)/(\beta n)$, split by the entire label of $D$ and retire it at once by evaluating its state at a common uniform point. The expected gain is at least $J_D$ by the strict drop in cost for terms containing $D$. This gives the same budget.
4. Choose $N$ with $K\log 2/N\le\beta$. If a nonconstant Boolean function on the row set factors through the labels of at least $N$ distinct active factors, split by its two values. In either part this destroys at least $N$ incidences of nonconstant functions with labels. Restricting a label cannot increase its incidence count, so the total budget follows from the bound on new incidences.
5. For a small fixed $\nu>0$ impose (9) of [the operator estimate](mixed-powers.md) on the current active labels. If it fails, choose a violating list of $m$ proper tests with disjoint label coordinates, and split into simultaneous success, of mass $q>\exp(-\nu m)$, and its complement. Apply this rule only in the absence of the preceding violation.
6. For a small fixed $\eta_0>0$ impose (1) of [the phase estimate](mixed-alternating.md) on the joint feature law. For a violating coset of codimension $m>0$ and mass $q>\exp(-\eta_0 m)$, split into that coset and its complement. In the first part restrict to that input, leaving the input unchanged on the complement.

Here are the budgets for the last two rules. The entropy $h(q)$ of a binary split in natural units satisfies, for every $\gamma>0$ and sufficiently small fixed $\theta>0$,
$$
            h(q)\le\gamma m q\qquad (m\ge1,\ q>\exp(-\theta m)).
$$
Indeed $h(q)/q$ is decreasing and $h(e^{-t})/(te^{-t})=O(1+\log^+(1/t))$ for $t>0$. Use $t=\theta m$. For rule 6 take $\theta=\eta_0$ small enough to use $\gamma=\beta/K$. Its expected input dimension loss is at least $mq$.

For rule 5 count the **distinct** nonconstant Boolean functions of the current rows that factor through some active label. Apart from introductions of new labels this count cannot increase. On success it drops by at least $m/(2N)$ before new labels are introduced. To see this, each unary test makes a nonconstant bit constant. For an equality test take the indicator of an output value that distinguishes the two functions on a failing row. The two bits are distinct and become equal. At least one was nonconstant since there is also a success row. Mark one nonconstant bit per test. Since their label coordinates are disjoint and rule 4 does not apply, at least $m/N$ distinct bits were marked. A marked bit either becomes constant or is in a class of at least two previously distinct nonconstant bits which merge. Such a class of size $u$ loses $u-1\ge u/2$ functions. This proves the claimed drop. Take $\theta=\nu$ to allow $\gamma=\beta/(2NK)$. Summing the expected drops and using the incidence budget gives the desired bound for rule 5.

For each finite instance the tree terminates. Each genuine row split strictly reduces the row count on every branch. The other changes either decrease a dimension or retire or merge factors, except for single normalizations performed once per restriction. The bounds on all new dimensions and factors exclude an infinite path. The expected loss of $\log r$ is at most $7\beta n$. Markov's inequality bounds the probability of retaining fewer than $\exp(\alpha n/2)$ rows by $14\beta/\alpha$. The mean density is preserved in expectation and never exceeds one. Thus some terminal branch has at least that many rows and density at least $\delta/2$. Fix such branches along the sequence. From now on all norms and averages use the terminal systems.


## Decay in rank and number of active factors

Put $h_i(x)=\mathbb E_j f_j(R(i,j)x)$ for the final transitions and states. These functions have a common mean over $x$, the overall density. In the block $(\chi,S)$ averaging over $j$ applies an operator on row functions with kernel
$$
          \prod_p e_p((\chi_p B_p)(z_{i,p},z_{j,p}))
                  \bigotimes_{D\in S}\lambda_D(R_D(i,j)^{-1}),             \tag{7}
$$
where $\lambda_D(g)F(x)=F(g^{-1}x)$ on the mean-zero state functions. This operator respects every block since all transitions in the product act separately. Write $s=|S|$.

For a simple factor the mean-zero regular action is a direct sum of nontrivial irreducibles. For an affine factor (5), expand in additive characters of $X$. Every nonzero character has orbit of length $\ell$ under the scalar action, since every nonidentity scalar minus one is invertible. The span of these $\ell$ characters is irreducible. Indeed translations separate the characters by orthogonal projections and the scalars permute the characters transitively. This representation factors through one of the affine groups of the [product estimate](mixed-powers.md). For $\ell=2$ take the nonzero prime components of the character and map each input space onto its field by the associated nonzero linear functional. For $\ell=3$ write the character as $x\mapsto(-1)^{\operatorname{Tr}(u\cdot x)}$ for some nonzero $u$ by the nondegenerate field trace, and use $x\mapsto u\cdot x$ onto $\mathbb F_4$. Each map intertwines the scalar action. The transition values therefore generate the indicated quotient, with the original cyclic quotient table.

All the tables are normalized using one base row, and links have been removed. Replacing the entries by inverses preserves these facts. Rule 5 gives the required row tests. Use the operator estimate with the phase as a Hermitian scalar weight in every irreducible summand of (7). Orthogonality gives a common operator norm bound $C_2 e^{-c_2 s}$ for (7), with no factor for the number of summands.

Alternatively split the row functions into parts according to the tuple of labels in $S$. On each ordered pair of parts the matrix factor in (7) is a fixed unitary, and the scalar operator is a compression between the two parts of the phase operator on the **full** row space. Its norm is at most $C_3 e^{-c_3 r_\chi}$ by rule 6. Adding these bounds over the pairs gives $C_3 B_0^{2s}e^{-c_3 r_\chi}$. Taking a geometric mean of the two bounds with a sufficiently small fixed positive exponent on this last one yields
$$
               \|\text{operator in (7)}\|\le C_4 e^{-c_4(r_\chi+s)}
$$
for $C_4,c_4>0$ fixed. Consequently
$$
            \mathbb E_i\sum_{\chi,S} e^{c_4(r_\chi+|S|)}
                          \|h_{i,\chi,S}\|_2^2\le C_4^2.                     \tag{8}
$$
For each individual row, Jensen and the unitary substitutions also give
$$
                  \|h_{i,\chi,S}\|_2^2\le\mathbb E_j\|f_{j,\chi,S}\|_2^2.   \tag{9}
$$
Choose a row $i$ with mean of $f_i$ at least $\delta/4$ and the sum in (8) at most $8C_4^2/\delta$. The mean density bound and Markov's inequality ensure this choice.

## Encoding the active states

To apply the limit estimate we need an additive Fourier series, though a simple state is a group element. At this last stage choose **any** bijection of a simple state with $\mathbb F_2^2\times\mathbb F_3\times\mathbb F_5$, which has size $60$. Use the underlying additive prime spaces for an affine state. The distinction between constant and mean-zero functions is preserved under these identifications. A Fourier frequency of the resulting state is a base character $\chi$ and a tuple $\xi_{D,p}$ of local frequencies. Its set $S$ consists of factors where some $\xi_{D,p}$ is nonzero.

Use $W_p=V_p^*$ for the old forms. Enlarge it by a separate direct summand $\langle u_{D,p}\rangle\oplus Y_{D,p}$ for each nonzero local dual space $Y_{D,p}$, with $u_{D,p}$ an extra independent vector. Embed the frequencies by the linear map at each prime
$$
              a_p=(\chi_p B_p)+\sum_D u_{D,p}\wedge \xi_{D,p}.               \tag{10}
$$
The new ambient dimension is $O(n)$ and the map is injective. The total rank is between $r_\chi+2|S|$ and $r_\chi+6|S|$. Thus (8) gives exponential decay in the new rank on the chosen row. The real function $h_i$ gives conjugate symmetry of coefficients. Its distribution on the state space is unchanged by evaluating the encoded series on a uniform dual element of the whole exterior space. Indeed the restriction to any subspace is uniform on its dual.

We verify sparsity and diffuseness after (10).

* Let $E$ be any subspace at one prime of the enlarged space. An alternating form projecting to zero modulo $E$ has rank at most $2\dim E$, since in an adapted basis its matrix vanishes off the rows and columns belonging to $E$. Hence for each such form in the image of (10) at most $\dim E$ new blocks are nonzero. The subspace of all such forms uses at most $2\dim E$ new blocks in total. In a uniform element of this subspace each used block has probability at least $1/2$ of being nonzero. Each block has bounded dimension. The kernel of the map to these new blocks consists of old forms vanishing upon projection by $E\cap W_p$, since $W_p/(E\cap W_p)$ embeds into the quotient by $E$. Rule 1 bounds its dimension by $C_0\dim E$. This proves (2) of the mixed limit estimate with a possibly larger constant.
* Fix a total rank bound $r$ and a subspace $E$ of dimension $o(n)$. Project $E$ onto the old space and call its image $E_0$. An intersection of the support with $E$ via a vector of nonzero old component forces the old support to meet $E_0$ nontrivially. Its squared coefficient mass is $o(1)$ by (9) and the absence of rule 2. In fact (6) has bounded cost on the indicated ranks, so the weights can be removed at a fixed factor. For a nonzero intersection vector with zero old component, choose at most $\dim E$ new blocks whose joint projection is injective on the part of $E$ with zero old component. One can choose a block detecting a remaining nonzero vector and continue on the kernel. A support containing such a vector must use at least one of these blocks. The corresponding active factors together have squared mass $o(1)$ by (9) and the absence of rule 3, since there are $o(n)$ of them. This proves (3) of the mixed limit estimate.

Take a subsequence on which the common mean tends to a limit at least $\delta/2$ and $h_i$ has a weak limit in $[0,1]$. By the [mixed limit estimate](mixed-alternating.md) its law gives mass zero to zero. Yet wherever $f_i(x)>0$ we have $h_i(x)\le1/r'$ by (2), where $r'\ge\exp(\alpha n/2)$ is the final row count. This happens on at least a fraction $\delta/4$ of the states, forcing an atom of mass at least $\delta/4$ at zero. This proves the theorem.

The restriction to an action letter by letter is essential to this proof. A general permutation of $Q^n$ need not preserve any product decomposition. In particular the [reduction from problem 810](commutators.md) imposes no such structure. This theorem leaves the general question open.


## Finite checks

The [integer calculation](../experiments/five_letters.py) enumerates all 59 subgroups of $A_5$, checks their derived subgroups and tests the diagonal matrix calculation over fields of orders three, four and five. It also checks the energy gain on all 65,536 subsets of $\mathbb F_4^2$ upon restricting to diagonal translations with a common scalar. For this single operation it gives the initial mean-zero space cost five, the new active space cost two and the new base character cost two when nontrivial. Thus this instance of the strict gain has a margin of just one cost unit available in the interaction space.

The [output](../outputs/five-letters.txt) includes exact moments of orders two through six on one plane at each of the three primes. This last finite example is deliberately non-diffuse. It has 14 zero sums of length three and no decomposition into disjoint pairs at that length. The diffuseness argument is needed to discard such contributions in the limit. The calculation does not test the asymptotic claims. Run it from the problem directory with `python3 -B experiments/five_letters.py`.
