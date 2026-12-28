# Low rank Fourier series in a sparse space of alternating forms

28 December 2026. A lemma for [binary crossings](bilinear-crossings.md). We give the structural part of the proof here. A [second note](alternating-limits.md) derives the limiting distributions. Logarithms in entropy calculations are to base two.

## Setting and statement

All linear spaces of forms are over $\mathbb F_2$. The size parameter is $n\to\infty$. Let $W$ have dimension at most $n$, and let $L\le\bigwedge^2 W$ satisfy the following condition for a fixed $C$. For every subspace $E\le W$, write $\pi_E$ for the map to $\bigwedge^2(W/E)$. We require
$$
                 \dim(L\cap\ker\pi_E)\le C\dim E .                 \tag{1}
$$
In particular $\dim L\le Cn$. In a basis of $W$, a tensor $a\in\bigwedge^2 W$ is a symmetric matrix with zero diagonal, with $u\wedge v$ represented by $uv^\top+vu^\top$. Its support $U(a)$ is its column space, or equivalently the smallest $U$ such that $a\in\bigwedge^2 U$. Its rank is $\dim U(a)$.

A real array $b(a)$ has bounded complexity here if it is supported in bounded rank and in a bounded number of cosets of $L$, with $\sum_a b(a)^2\le O(1)$. The bounds are independent of $n$. We call the array diffuse if for every sequence of subspaces $E\le W$ of dimension $o(n)$,
$$
            \sum_{a:U(a)\cap E\ne0} b(a)^2=o(1).                   \tag{2}
$$

**Moment lemma.** Fix $m$ and diffuse arrays $b_1,\ldots,b_m$ of bounded complexity. In
$$
                  \sum_{a_1+\cdots+a_m=0} \prod_i |b_i(a_i)|       \tag{3}
$$
all but $o(1)$ of the mass comes from the following tuples. The spaces $D_{ij}=U(a_i)\cap U(a_j)$, for unordered pairs $i\ne j$, are in direct sum. There are forms $a_{ij}=a_{ji}$ with support $D_{ij}$ such that
$$
                      a_i=\sum_{j\ne i} a_{ij}.                   \tag{4}
$$
Zero spaces and zero forms are allowed. The $a_{ij}$ need not belong to $L$. This distinction matters even when all $a_i$ belong to $L$.

## Bounded moments and the number of frequencies

Write $P_b(x)=\sum_a b(a)(-1)^{x(a)}$ for uniform $x$ in the dual of $\bigwedge^2 W$. We first show that (3) is bounded by $O(1)\prod_i\|b_i\|_2$ even without (2), where norms of coefficient arrays use counting measure.

For $m=4$, use induction on the sum of the four rank bounds. In terms where all pairs have disjoint supports (intersection zero), the common sum $a_1+a_2=a_3+a_4$ determines a bounded number of possibilities for either pair. Indeed the support of a sum of two forms on independent subspaces is the direct sum of their supports. The dimension is bounded. Cauchy–Schwarz on the two pairs now gives the bound, including the case of rank zero.

For a pair of overlapping supports, say the first two, sum over all nonzero $u$ in their intersection. First restrict those two arrays to forms with support containing $u$. Project all four arrays by $\pi_{\langle u\rangle}$, summing absolute values over each fibre. This can only increase the sum of products in question. Each fibre on the relevant cosets has bounded size by (1), so the projected norms are at most a constant times the restricted norms. The first two rank bounds drop by two, since quotienting a nondegenerate alternating block by a line in its support removes one symplectic pair. No rank increases. The projected $L$ satisfies (1) with $2C$, by lifting each nonzero test subspace to one of dimension larger by one. Induction applies with these new bounds. In the sum over $u$, Cauchy–Schwarz on the first two factors suffices, since any one form is charged at most $2^{\dim U(a)}$ times in the sum of the squared restricted norms. Summing over the six pairs finishes the induction.

Thus $\|P_{|b|}\|_4\ll\|b\|_2$. The coefficients of a product are still supported in bounded rank and a bounded number of cosets. Applying the fourth moment bound to successive squares proves the bounds in every fixed $L^p$ by orthogonality and monotonicity of norms. Hölder now gives the claim for (3).

Two consequences will be used repeatedly.

* In any fixed bounded number of cosets there are only $2^{o(n)}$ forms of any bounded rank. Indeed, for $M>0$ such forms use coefficient $1/\sqrt M$ on them. On the annihilator of their span the sum equals $\sqrt M$. This event has probability at least $2^{-Cn-O(1)}$. Thus for every fixed integer $s>0$ we have $M^s\le O_s(1)2^{Cn+O(1)}$. Let $s$ grow after taking the limit in $n$.
* For **any** random tuple on the allowed supports with $\sum_i a_i=0$,
$$
             2H(a_1,\ldots,a_m)\le\sum_i H(a_i)+O(1).               \tag{5}
$$
Apply (3) with the square roots of its marginal probability masses, then use Jensen's inequality for the logarithm of the product of those square roots divided by the joint probability. All constants are uniform, so (5) holds also for conditional entropies given any further variable.


## A small space for shifts

We record an elementary version of the argument behind Chang's lemma. Suppose $Y,V$ take values in $W$, each in a set of size $2^{o(n)}$, $J=Y+V$ and
$$
                      I(J;Y\mid T)+I(J;V\mid T)=O(1).
$$
For each fixed $\epsilon>0$ there are subspaces $F_t$ of dimension $o(n)$ uniformly in $t$, with $\Pr[J\in F_T]\ge 1-\epsilon$. Here and below a variable used for conditioning can be constant.

Indeed the chance that the ratio $p(Y\mid J,T)/p(Y\mid T)$ exceeds $K$ is $O(1)/\log K$, since the negative part of its logarithm has bounded expectation by $\log s\le s\log_2 e$ for $s\ge1$ applied to the inverse ratio. The same holds for $V$. Fix $K$ large enough that with probability at least $1-\epsilon$ in $(j,t)$ the two bounds by $K$ hold jointly on at least half the conditional mass. With $p,q$ the two marginal laws given $t$, we get
$$
             \sum_y\sqrt{p(y)q(y+j)}\ \ge\ 1/(2K)
$$
on these pairs. This follows by comparing both factors to the conditional law of $Y$ given $(j,t)$, since $V=Y+j$. Put $w=\sqrt{(p+q)/2}$. Then $\sum_y w(y)w(y+j)\ge 1/(4K)$.

Choose a maximal independent list of such $j$ for this $t$, and use it as part of a basis of $W$. For $Z$ of law $w^2$ the correlation for a basis vector is the average of $2\sqrt{p_0p_1}$ for its bit given all other bits, with $p_0,p_1$ the conditional probabilities. Its square is at most twice the conditional entropy, by Jensen and the binary entropy bound $h_2(p)\ge2\min(p,1-p)$. Those conditional entropies sum to at most $H(Z)$ by the chain rule. The list therefore has length at most $32K^2 H(Z)=o(n)$. Take its span.

We also use the elementary fact that events of probability tending to zero under one law have probability tending to zero under any other law at bounded relative entropy from it. Indeed if the two probabilities are $p,q$ respectively, binary relative entropy is at least $q\log(1/p)-1$. In particular, if $I(J;T)=O(1)$ and $J$ gives mass $o(1)$ to all subspaces of dimension $o(n)$, it cannot have positive limiting probability of lying in any such subspace chosen from $T$. The uniform version follows by selecting a worst subspace at each size.

## The pattern at positive mass

Suppose along a subsequence that the exceptional terms of (3) have mass bounded below. There are only boundedly many isomorphism types of the tuple in the span of its supports. Pass to one fixed type of positive mass, represented by forms $A_i$ on a fixed space $B$ spanned by $U_i=U(A_i)$. Thus $a_i=(\bigwedge^2\phi)A_i$ for a linear injection $\phi:B\to W$. Give each tuple probability proportional to its contribution, choosing one injection for each. Set $X_i=\phi|_{U_i}$. It specifies $a_i$ and given $a_i$ there are only boundedly many choices for $X_i$. Each $X_i$, and hence $\phi$, has a range of size $2^{o(n)}$ by the counting result.

For every nonzero $v\in U_i$, the vector $\phi(v)$ gives $o(1)$ probability to any subspace of dimension $o(n)$. Indeed restrict $b_i$ to the event of an intersection with this subspace and use the moment bound and (2). Call this property escape. Escape holds uniformly also for translates of these subspaces, by increasing the dimension by at most one.

Taking logarithms of the probabilities and using
$\mathbb E\log b_i(a_i)^2\le\log\|b_i\|_2^2-H(a_i)$
gives
$$
                  2H(\phi)\ge\sum_i H(X_i)-O(1).
$$
The opposite inequality, also conditionally, follows from (5). In particular for every function $T$ of $\phi$,
$$
                     \sum_i I(X_i;T)\le2H(T)+O(1).                 \tag{6}
$$

## The intersections between pairs

Now write $D_e=U_i\cap U_j$ for $e=\{i,j\}$ in the fixed space $B$. Set $Z_e=\phi|_{D_e}$, $Z=(Z_e)_e$, and let $Z_i$ denote the list incident with $i$ (using a vertex subscript in place of a pair). Let $Z_{-e}$ omit just $e$. Then
$$
            2H(Z)\le\sum_i H(Z_i)\le\sum_i I(X_i;Z)\le2H(Z)+O(1).
$$
The first bound is the entropy chain rule in any edge order, counting each term twice with possibly less conditioning. Thus
$$
 \sum_e H(Z_e)-H(Z)=O(1),\qquad I(X_i;Z\mid Z_i)=O(1).              \tag{7}
$$
For the first assertion, the loss from less conditioning in each individual term is bounded in **every** order. For $e=ij$, put $e$ last and read the term at $i$, to bound $I(Z_e;Z_{-e}\mid Z_i\setminus\{Z_e\})$. Then put only the other edges at $i$ before $e$ and read the term at $j$, to bound $I(Z_e;Z_i\setminus\{Z_e\})$. This gives $I(Z_e;Z_{-e})=O(1)$ for every edge.

The pair spaces are in direct sum. Otherwise some fixed nontrivial sum of vectors from them maps to zero. Under independent copies of the $Z_e$ the sum escapes by conditioning on all but one nonzero term. By the first bound of (7), the relative entropy from that product law is bounded. This proves directness and shows that every nonzero vector in $D=\bigoplus_e D_e$ has an escaping image. Further, $U_i\cap D=\bigoplus_{e\ni i}D_e$. In fact, after subtracting the incident terms any remaining vector would have image determined by $X_i$ and by the nonincident variables. Their mutual information is bounded by (7), whereas escape implies entropy tending to infinity.

Finally the images of $U_i,U_j$ in $B/D$ have zero intersection for $i\ne j$. If $u_i+u_j\in D$, subtract its terms incident with either endpoint from the respective $u_i,u_j$, assigning the common edge just once. Any remaining sum $w$ involves neither endpoint. Both new images have bounded mutual information with $\phi(w)$ by (7). The small space argument applied to their sum contradicts escape if $w\ne0$. Thus the adjusted lifts agree, so lie in $D_{ij}$. This proves the assertion.


## Ruling out a residual relation

Let $T_i$ be the support of the image of $A_i$ in $\bigwedge^2(B/D)$ and $T=\sum_i T_i$. We show $T=0$. Since the projected forms sum to zero,
$$
                          \sum_i\dim T_i\ge2\dim T.
$$
Indeed, the sum map from $\bigoplus_i T_i$ onto $T$ composed with the block diagonal alternating matrix and the transpose sum map is zero. The middle matrix is invertible there, so the kernel of the sum map has dimension at least $\dim T$. Each $T_i$ lies in the image of $U_i$ and hence the $T_i$ have pairwise zero intersection.

If $T\ne0$, choose a nonzero subspace $P\le T$ of least dimension $d$ with
$$
     \sum_i\dim P_i\ge 2d,\qquad P_i=P\cap T_i.                       \tag{8}
$$
In particular $d\ge2$. The $P_i$ span $P$ even if any two are omitted. Otherwise take the span $Q$ after the omission. For $0<\dim Q<d$ we have $\sum_i\dim(Q\cap P_i)<2\dim Q$ by minimality, and the missing two spaces can add at most $2(d-\dim Q)$ to this sum. If $Q=0$, (8) would require both omitted spaces to equal $P$.

Choose a linear lift $s:P\to B$ and linear lifts $s_i:P_i\to U_i$. Write $Y=\phi s$. Given $Z$, each $Y|_{P_i}$ is determined by $X_i$, since the lifts differ by known elements of $D$. Apply (6) to $(Y,Z)$, subtracting $\sum I(X_i;Z)\ge 2H(Z)$. For the submodular function
$$
                      h(Q)=H(Y|_Q\mid Z),\qquad Q\le P,
$$
we obtain $\sum h(P_i)\le2h(P)+O(1)$. Submodularity follows since two restrictions determine the restriction on the sum and have the restriction on the intersection in common.

Put $\rho=\min_{0<Q\le P} h(Q)/\dim Q$. Call a space tight if $h(Q)=\rho\dim Q+O(1)$ along the sequence. Then $P$ and all $P_i$ are tight. To check this, start at $Q_0=0$ and choose $Q_j$ strictly larger than $Q_{j-1}$ minimizing
$$
         \rho_j=\frac{h(Q_j)-h(Q_{j-1})}{\dim Q_j-\dim Q_{j-1}} .
$$
Continue up to $Q_l=P$. These slopes are nondecreasing by minimality, and $\rho_1=\rho$. By submodularity, the increment of $h(P_i\cap Q_j)$ from the preceding step is at least $\rho_j$ times the increment of the dimension. Indeed, first condition on all of $Q_{j-1}$ and apply minimality to $Q_{j-1}+(P_i\cap Q_j)$. Summing, put $b_j=\sum_i\dim(P_i\cap Q_j)-2\dim Q_j$. This gives
$$
       O(1)\ge \sum_i h(P_i)-2h(P)
              \ \ge\ \rho_l b_l+\sum_{j<l}(\rho_{j+1}-\rho_j)(-b_j).
$$
Here $b_l\ge0$ and $b_j\le-1$ for $0<j<l$. Hence $\rho_l-\rho=O(1)$ and $P$ is tight. Each $P_i$ is tight by (8) and the upper bound on the sum of entropies. Sums and intersections of tight spaces are tight by submodularity. For any two tight spaces $Q,R$, we therefore have
$$
 I(Y|_Q;Y|_R\mid Z)=h(Q\cap R)+O(1).                                \tag{9}
$$

Pick $i$ with $P_i\ne0$ and a minimal collection of the other $P_j$ whose sum meets $P_i$ nontrivially. It has at least two members. Partition this collection into two nonempty parts with sums $Q,R$. Take a nonzero $v\in P_i\cap(Q+R)$, and write $v=u+w$ with $u\in Q,w\in R$. By (9), $Y(v)$ has bounded conditional mutual information given $Z$ with each of $Y(u),Y(w)$, since $Q,R$ each have zero intersection with $P_i$. The small space argument puts $Y(v)$ with probability at least $3/4$ in a space of dimension $o(n)$ depending on $Z$. We need to control this dependence, since escape was only proved for fixed subspaces.

### Removing one edge from the conditioning

Fix any edge $e=ab$. For $j\notin e$, the lift $R_j=\phi s_j$ on $P_j$ satisfies
$$
                        I(R_j;Z_e\mid Z_{-e})=O(1)                  \tag{10}
$$
by (7), since $Z_j$ is among the variables retained. We claim one can glue these lifts to a linear lift on their span, keeping (10) and agreeing with each lift modulo $\bigoplus_{f\ne e}D_f$ before applying $\phi$.

To see this, suppose we have glued some of them on a sum $Q$, with lift $s_Q$, and add $P_j$. On any fixed vector in $Q\cap P_j$, the two lifts differ by an element of $D$. Remove the part in $\bigoplus_{f\ne e}D_f$ from the difference by adjusting one of the values. Its image is known given $Z_{-e}$. The sum of the two adjusted images is now $\phi(z)$ for $z\in D_e$. By (10) for both restrictions, this sum has bounded mutual information with each summand given $Z_{-e}$. If $z\ne0$, the small space argument places $\phi(z)$ with probability at least $3/4$ in an $o(n)$ dimensional space determined by $Z_{-e}$. This contradicts escape and $I(Z_e;Z_{-e})=O(1)$. Thus the lifts agree modulo the other pair spaces. We can modify the lift on $P_j$ by a linear map into these spaces so the restrictions agree, and glue them on $Q+P_j$.

Here is why (10) persists. Denote the two agreeing random restrictions by $A,B'$ and their common restriction on the intersection by $J$. Then
$$
 I(A;B'\mid Z_{-e})\ge H(J\mid Z_{-e})\ge H(J\mid Z),
 \qquad
 I(A;B'\mid Z)=H(J\mid Z)+O(1)
$$
by (9), since all changes of lift are known given $Z$. The chain rule gives
$$
 I(A,B';Z_e\mid Z_{-e})
 =I(A;Z_e\mid Z_{-e})+I(B';Z_e\mid Z_{-e})
     +I(A;B'\mid Z)-I(A;B'\mid Z_{-e})=O(1).
$$
This proves the claim by induction. Since the spaces left after omitting $a,b$ span $P$, we get a lift $s^{(e)}$ on all of $P$ with (10).


### Removing all the conditioning

Return to $v\in P_i$. In $s_i(v)$ adjust each $D_e$ component for $e$ incident with $i$ so that the difference from $s^{(e)}(v)$ has zero $D_e$ component. This is possible simultaneously since the sum is direct, and the adjusted vector $v_*\in U_i$ still lifts $v$. For edges not incident with $i$ the required agreement already holds by the choice of the glued lift. Consequently
$$
                     I(\phi(v_*);Z_e\mid Z_{-e})=O(1)
$$
for every $e$, as $\phi(v_*)$ differs from $\phi s^{(e)}(v)$ by a function of $Z_{-e}$. It follows that $I(\phi(v_*);Z)=O(1)$. Indeed in the chain rule in any order each term is at most the corresponding displayed bound plus $I(Z_e;Z_{-e})$.

But $\phi(v_*)$ differs from $Y(v)$ by a known function of $Z$. Enlarging the small space found after (9) by this one vector puts $\phi(v_*)$ in it with probability at least $3/4$. The relative entropy comparison now contradicts escape for the nonzero vector $v_*$ of $U_i$. This proves $T=0$.

## Finishing the decomposition

Each $A_i$ now projects to zero modulo $D$. It lies in $(D\cap U_i)\wedge U_i$, as is seen by extending a basis of $D\cap U_i$ inside $U_i$. Use the natural identification
$$
       (D\wedge B)/\bigwedge^2 D \ \cong\ D\otimes(B/D).
$$
The component in $D_{ij}\otimes(B/D)$ of the sum of all the $A_i$ can only come from $A_i,A_j$. Their components agree, and the two images of $U_i,U_j$ in $B/D$ have zero intersection. The components therefore vanish. This puts each $A_i$ in $\bigwedge^2 D$, so $U_i=\bigoplus_{j\ne i} D_{ij}$. A mixed term involving two different incident pair spaces can occur only in this $A_i$, hence has coefficient zero in it. The terms supported on $D_{ij}$ must agree at the two ends and have full support there, since otherwise $U_i$ would be smaller. We have obtained (4) on the fixed pattern, a contradiction to its choice. This proves the moment lemma.

