# Arbitrary actions of two-dimensional linear groups

28 December 2026. A restricted result for the [permutation form of problem 810](commutators.md). The state space may vary with the field.

**Theorem.** Let $q\to\infty$ through prime powers. Let $\operatorname{GL}_2(q)$ act on any finite nonempty set $\Omega$. Let $P_i$ be a list of group elements and let $D_i\subseteq\Omega$ satisfy
$$
                 P_j D_i\cap P_i D_j=\varnothing\quad(i\ne j).      \tag{1}
$$
For each fixed $\delta>0$ the number of indices with $|D_i|\ge\delta|\Omega|$ is $o_\delta(q)$, uniformly in the action and the list. The conclusion also holds for any action of $\operatorname{SL}_2(q)$, $\operatorname{PGL}_2(q)$ or $\operatorname{PSL}_2(q)$ with the rows in that group.

For example, a list of at least $c q$ Möbius transformations of the projective line, for fixed $c>0$, has mean domain density tending to zero under (1). The theorem also applies to left translations of the special linear group itself, with about $q^3$ states, as soon as the number of rows is at least $c q$. There is no assumption of uniform distribution of the matrices in the group. The result gives no reduction of arbitrary permutations to this class.

We use three lemmas.

* [Affine maps over finite fields](../team/810/construccion/area_afin.md) by the construction branch. For $r\ge c q$ and $z_i\in\mathbb F_q^\times\times\mathbb F_q$ one cannot have all $E_i\subseteq\mathbb F_q$ of fixed positive density with $(E_i+\det(z_i,z_j))\cap E_j=\varnothing$ for $i\ne j$ and unbounded $q$. Repetitions are allowed. This is the coordinate change in that note, with $z_i=(1/a_i,b_i/a_i)$ and original affine domains $a_i E_i$.
* [Incidence with projective targets](projective-incidence.md) supplies a bound on coincidences under a nonconcentration hypothesis.
* [The crossing operator](projective-operator.md) uses that incidence bound, the subgroup classification and a product theorem to bound a matrix of group operators.

## Normalization

Suppose there are $r\ge c q$ rows of density at least $\delta$ for a fixed $c>0$ on a sequence of fields. Drop all other rows. A common left translation of the matrices preserves (1). For actions of the general linear group, take a single square class of determinants, keeping at least half the rows. A common left translation makes their determinants squares. Write $P_i=c_i A_i$ with $c_i$ scalar and $A_i\in\operatorname{SL}_2(q)$. Put $D_i=c_i D'_i$. Both sets in (1) now have a common factor $c_ic_j$ on the left. We can replace $P_i,D_i$ by $A_i,D'_i$ and use the restricted action of the special linear group. For either projective group simply lift all the rows and pull back the action along the relevant quotient.

It remains to consider special linear actions. If the projective images of several rows coincide, their lifts differ by central signs. We can absorb these signs in the domains as just described and make the rows identical. Then their domains are disjoint, allowing at most $1/\delta$ such rows. Select one per projective image. We still have $r\ge c' q$ rows after renaming, with $c'>0$ fixed. From here on write $A_i$ for the matrices, $P_i$ for their projective images and $D_i$ for the current domains, so (1) holds with $A_i$ in place of $P_i$.

## Rows in a point stabilizer

We give a reduction valid for any representation by permutations of the upper triangular subgroup of $\operatorname{SL}_2(q)$. Write
$$
       A_i=n_{b_i}d_i,\qquad
       n_b=\begin{pmatrix}1&b\\0&1\end{pmatrix},\qquad
       d_i n_x d_i^{-1}=n_{a_i x},
$$
where $d_i$ is diagonal. Put $D_i=d_i E_i$ and $z_i=(1/a_i,b_i/a_i)$. Then
$$
          d_j^{-1} A_i^{-1} A_j d_i
               = n_{(b_j-b_i)/(a_i a_j)}
               = n_{\det(z_i,z_j)}.
$$
It follows that $n_{\det(z_i,z_j)}E_i$ is disjoint from $E_j$ for $i\ne j$.

On some orbit of the subgroup of the $n_b$ the average relative density of the $E_i$ is at least $\delta$, by averaging orbits in proportion to size. Pick a point $\omega$ in the orbit and pull the sets on it back to $\mathbb F_q$ by $x\mapsto n_x\omega$. All fibres have the same size, so the resulting densities have mean at least $\delta$. At least $\delta/2$ of the rows have density at least $\delta/2$. This contradicts the affine lemma. The argument includes singleton orbits. It also covers conjugates of the point stabilizer since one can precompose the action with the conjugating automorphism.

## Escape or concentration

Let $S=\operatorname{PSL}_2(q)$. The uniform law on the current rows projects to a law on $S$ of largest atom at most $1/(c'q)$. If every coset of every proper subgroup of $S$ has mass $o(1)$ uniformly, the crossing operator theorem applies. Let $\rho$ be the action on complex functions on $\Omega$ with uniform measure, $\rho(g)f(x)=f(g^{-1}x)$, and put $f_i=1_{D_i}$. We have
$$
       \mathbb E_{i,j,x} f_i(x) f_j(A_i^{-1}A_j x)
          =\mathbb E_{i,j}\langle f_i,\rho(A_j^{-1}A_i) f_j\rangle
          \le 1/r
$$
by (1). On the invariant functions this pairing gives the squared norm of the mean of the projections, at least $\delta^2$ by the constant function. On the orthogonal complement the operator norm is $o(1)$ by decomposing into irreducibles and using the uniform estimate with weights one. The total squared norm of $f$ is at most one. This is a contradiction.

Otherwise, after passing to a subsequence and keeping a fixed positive fraction of the rows, we can arrange by a common left translation that all $P_i$ lie in a proper subgroup. By [Dickson's list as recorded by Giudici](https://arxiv.org/abs/math/0703685v1), with the details in the operator note, there are four possibilities for an overgroup.

1. A rational point stabilizer. This is the upper triangular case above.
2. A dihedral group normalizing a torus. Pass to one coset of the torus, losing at most half the rows, and translate again. All the lifts now belong to the commutative algebra spanned by the identity and a matrix for a generator of the torus. For commuting rows the sets $A_i^{-1}D_i$ are disjoint, by applying $(A_i A_j)^{-1}$ in (1), which is impossible for more than $1/\delta$ rows.
3. A group of order at most $60$. Distinctness of the projective images excludes this.
4. A conjugate by a projective linear map of $\operatorname{PGL}_2(s)$, where $q=s^k$, $k\ge2$. The group has order less than $s^3$, so the number of distinct rows forces $k\le3$ for all large $q$. In particular $s\to\infty$.

In the last case precompose the action by conjugation by a lift of the projective linear map, thus reducing the matrices to the standard subfield copy projectively. Retain one coset of $\operatorname{PSL}_2(s)$, of index at most two in the subfield group, and translate on the left by the inverse of one retained row. All resulting lifts in $\operatorname{SL}_2(q)$ lie in $\operatorname{SL}_2(s)$ since lifts of the same element differ only by a sign. Restrict the action to this group. There are now at least $c''s^2$ distinct projective images for fixed $c''>0$. Repeat the escape or concentration argument over $\mathbb F_s$. The escaping case is impossible as before, and the point stabilizer case is covered by the same affine lemma. The other three overgroups have sizes $O(s)$, $O(1)$ and $O(s^{3/2})$, respectively. None can contain a fixed positive fraction of these rows. This finishes the proof.

