# Independent review of conditional return for affine swaps

28 December 2026. Internal AI reviewer `/root/review_conditional`. I received the three manuscripts without the authors' working conversation or a suggested verdict. I wrote [the finite tests](conditional-check.py) independently.

**Verdict.** I accept both lemmas and the auxiliary estimates in [affine-rank](../notes/affine-rank.md), both probability lemmas in the corrected [conditional-return](../notes/conditional-return.md), and the proposition and sublist application in [affine-limits](../notes/affine-limits.md). One objection about the mass of weighted pairs was resolved. The limit arguments require the hypotheses stated in the notes. I found no remaining gap in those claims.

## Scope of the proposition

Take fields of fixed characteristic $p$, with $q\to\infty$, and $r\asymp q$ **distinct** affine bijections. The largest slope mass must tend to zero. The marked cells must be distinct across the list and occupy at least $\delta q^2$ positions. The simultaneous swap operator must satisfy $\|T(1-\Pi)\|_{\rm op}=o(1)$. The list itself must satisfy the regular assertion of the rank dichotomy or the exceptional assertion. Under these assumptions the liminf in (2) is positive along the given sequence.

When $x=u$, the normalized contribution is at most $1/q$. Otherwise $p_zx\ne p_zu$ and the four occupied corners have a repeated diagonal color. Thus the proposition forces $\gg q^3$ ordered violations for all sufficiently large indices of that sequence. For the sublist application, start on any putative violating subsequence. A positive sublist still has $r'\asymp q$ maps and largest slope mass $o(1)$. If every original domain has size at least $\delta q$, its own union of marks has density at least $\delta r'/q$. The hereditary spectral assumption supplies (1) on the retained list. A violation there also violates the original condition.

The [formal problem](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean) asks for one positive constant and examples at every sufficiently large graph order. It permits arbitrary simple graphs, allows at most as many colors as vertices, and requires a rainbow coloring on all four-cycles, including those with chords. These notes supply a restricted obstruction. They do not derive an affine model or the spectral hypothesis for general colorings.

## Rank estimates and attempts to break the dichotomy

**Twisted translations.** The average of $U_dff^*U_d^*$ commutes with each $U_{d'}$ because the scalar in the projective product cancels. Its trace is $\|f\|_2^2\le1$. On a nonzero eigenspace of dimension $h$, the restricted $U_d$ are nonzero and conjugation by $U_{d'}$ multiplies them by the commutator character. There are exactly $|D|/|\operatorname{rad}|=p^t$ distinct such characters. Conjugation is unitary on the $h^2$-dimensional operator space, so $h^2\ge p^t$. Testing the average on $f$ proves (1), including $t=0$. The rank is computed **on $D$**. In the binary refinement, adding two equal binary ones contributes $i^{-2}=-1$ to the quotient. This gives the diagonal part of the symmetric form. Differencing a twisted refinement leaves only shifts in the kernel of the form, of relative size $p^{-\operatorname{rank} S}$.

**Lemma 1.** With $y=ax+b$ the extra exponent in the second moment is
$$
 [Lx,ad]+[Ld,y]+[Ld,ad].
$$
The first term is $[L^*ad,x]$. The change $b\mapsto y$ uses uniform $b$ on the whole field. Restricting the nonnegative square to the intercept list costs $q/|B_a|=(q/r)s_a$. When $t>R/10$, Cauchy–Schwarz and (1) give at most $p^{-R/40}$ before this cost. For the other slopes, a complement of the radical puts the alternating part in a single $t$-dimensional block. A strict triangular correction on that block has rank at most $t$, including in characteristic two.

After removing $m=\lfloor p^{R/4}\rfloor$ basis vectors, Parseval for the remaining twisted function $H$ gives
$$
 \sum_\gamma |\widehat H(\gamma)|^2|\widehat H(\gamma+\xi)|^2\le1/m.
$$
Summing **before** Cauchy–Schwarz over the possible residual frequencies gives $O(p^{-3R/40})$ for (3). Both second moment bounds still decay after multiplication by $O(p^{R/1000})$, so also give decay for the first moments. Two corrected symmetric maps differ by rank at least $R-2R/10$, since multiplication by $a-a'$ is invertible. The cross Gram norm is at most $m p^{-2R/5}$. For fixed $\eta$ take an integer $J>2/\eta^2$. If $J$ projections had norm at least $\eta$, their energy sum would exceed two, whereas the Gram bound tends to one. The total mass of the exceptions is at most $J\max\nu_a$. Letting the field grow before decreasing $\eta$ gives the asserted uniformity.

**Lemma 2.** Subtracting $\Delta_{a_0}(L,M)(a/a_0)$ from $\Delta_a(L,M)$ gives $a_0[M,a/a_0]_{\rm op}$. Sum, product and inverse rules carry the rank bound through any fixed number of field operations. If the ratio set $P$ fails to be a field, its failure of closure gives an element $w\notin P$ of bounded expression length. Equality of two values of $x+wy$ would put $w$ back in $P$ unless the inputs coincide. Each unsuccessful stage therefore squares the cardinality. A fixed number of stages, chosen from the power lower bound, would exceed even $C_jH$ for the resulting fixed expression length $j$. Constant factors such as $\eta$ in the power lower bound can be absorbed by decreasing its exponent.

In the regular extraction, after any fixed number $i$ of positive restrictions one retains at least a constant times $k^c$ slopes in terms of the initial field size $k$. The field at depth $i$ in a chain of proper subfields has size at most $k^{2^{-i}}$. Thus the process stops after boundedly many restrictions, with a possible decrease of $c$ to absorb renormalization. Absence of positive mass in any proper coset is uniform, since failure gives another restriction along a subsequence. For each fixed $\eta$ this prevents the good ratios from lying in a proper subfield. All elements of the resulting field are then generated at bounded cost. Comparison with $a_0$ gives the claimed bound on **every** slope, independently of the chosen maps.

In the other case, a positive failure of (4) gives $\gg p^{\epsilon R}$ slopes. At one of these slopes $\dim U=R+O_B(1)$ for $U=\operatorname{im} M$. For any nonzero generated scalar $\lambda$, quotienting $M\lambda-\lambda M$ by $\lambda U$ shows that $U$ loses bounded dimension on intersection with $\lambda U$. Each such scalar uses $p^{R-O_{B,j}(1)}$ distinct nonzero pairs in $U^2$, and a pair determines its scalar. The available scalars therefore number at most $p^{R+O_{B,j}(1)}$. With $H=p^R$ the field argument gives a field of size $k'\le p^{R+O(1)}$ containing all ratios. The event itself is a positive sublist with largest slope mass at most $\eta^{-1}p^{-\epsilon R}\le(k')^{-\epsilon/2}$ eventually. This contradicts the case assumption.

A stress test illustrates why one must allow extraction. For $F=\mathbb F_{s^2}$ and $L=M$ given by $x\mapsto x^s$, the map is self-adjoint and the defect is $(a^s-a)x^s$. Give equal slope masses to the union of $\mathbb F_s^\times$ and a disjoint multiplicative coset. The largest atom tends to zero, yet precisely half the slopes have zero defect and the others have full rank. Choosing $\lfloor s/2\rfloor$ distinct intercepts at each slope realizes $r\asymp q$. The regular conclusion fails on this whole list. The note permits restricting to a coset.

## Probability lemmas

**Variable projections.** Absolute continuity of the aggregate need not hold conditionally. For example, take $H$ a countable product of binary groups. Fix all even coordinates to a parameter sampled from their product law and redraw the odd coordinates independently. Each conditional law is singular, yet the mixture is Haar. It would be invalid to transfer an arbitrary exceptional null set depending on the parameter.

Fix $\alpha$, set $K=K_\alpha$, $J=J_\alpha$ and use the extension kernels of the note. For fixed row and column, $Z=1_{\{P_JW=0\}}$ is a function of the $J$ labels. Given **any** restriction on $K$, the $J$ labels are Haar since $K\cap J=0$. In the finite expansion of $W_j$, a term of frequency $L\notin K+J$ integrates to zero against $Z$ by averaging over extensions of $K+J$. If $L=k+v$ with $k\in K$, $v\in J$, its projected phase factor is $e(\theta(k))\widehat Z(-v)$. The decomposition is unique. This computation uses no pointwise convergence of the Fourier series of $Z$. Choose $\ell$ containing all resulting $k$ in $\Gamma_\ell$. The same calculation with $K\cap\Gamma_\ell$ now gives the same answer for all restrictions. Enumeration of the countable vector space makes the choices measurable.

The choice $\ell=j$ would be unsafe. Take two independent uniform two-bit strings $s,t$ as phase labels, with $\Gamma_j$ reading $s$, $K$ reading $t$ and $J$ reading $s+t$. Let $W=1_{\{s=0,\ t\ne0\}}$. Then $W_j=(3/4)1_{\{s=0\}}$, $Z=1_{\{s=t\}}$. At $t=0$,
$$
 P_K(W_jZ)=3/16,\qquad P_{K\cap\Gamma_j}|W-W_j|=3/32 .
$$
The proof permits the larger $\ell$ needed here.

For fixed $\alpha$, $WZ=0$ under $\omega$. Projecting $W_jZ\le |W-W_j|$ to the finite intersection therefore gives the inequality at **every** finite phase value for almost every row and column, because each such value has positive Haar mass. Conditional on $\alpha$ the row and column law is $\lambda$, so this step transfers to the sampled endpoints. For the next bound there are just countably many finite intersections. One representative per intersection and Doob's inequality over finite subchains give the $L^2$ factor two by increasing finite maxima. Applying it once more to the $\Gamma_\ell$ projections gives factor four. The projections commute by their Fourier supports. The resulting exceptional set is a single $\omega$-null set, so aggregate absolute continuity suffices. For the aggregate density $\rho$, the two error terms together are at most $5\|\rho\|_2\|W-W_j\|_2\to0$. This proves the claimed implication. The projected conditional law follows directly from independence of the $J$ labels under each extension.

**Resolved objection to Lemma 2.** In [the input version](versions/conditional-return-input.md), the statement that each endpoint still had its original marginal could refer to the unweighted pair marginal. For $m_\sigma=\mu_\sigma(\text{all endpoints})$ this marginal is $m_\sigma\mu_\sigma$. With $m_\sigma=1/2$ its mass is $1/4$. The new weight yields mass $1/2$. I checked the only changed paragraph against the archived input. It now specifies the unnormalized product measure, recovery of the single-sample law $\mu_\sigma$ by integrating $1/\mu_\sigma(B)$ over $B$, and total weighted mass $\int m_\sigma$. Empty parts carry zero mass.

For a fixed level $j$ the additional event on the first crossed phase has conditional probability $p^{-\dim\Gamma_j}$. On equal types the event for the second is equivalent. Thus either individual crossed phase is uniform on the prescribed extensions after weighting, regardless of dependence between the phases. Separate Haar laws alone would be insufficient. With constant row and column, all endpoints at phase zero, $W=1_{\{\theta=0\}}$ and complementary uniform binary crossed phases the product always vanishes. This example violates the type condition.

For a test reading only the first $\ell$ row labels, the first cross uses exactly the second endpoint's row class, column and prescribed phases. Its expectation is $\int P_j F\,d\mu$, and interchanging endpoints handles the other cross. For arbitrary bounded tests, deleting parts of mass below $b\lambda_{\mathcal R}(I)$ costs at most $b$ times the finite number of types. On retained parts the reciprocal factor is at most $1/(b\lambda_{\mathcal R}(I))$. Dropping the phase event and type agreement gives the independent row bound on $I$ from the first endpoint. Averaging the second endpoint on $I$ gives at most $C\lambda_{\mathcal R}(I)$ times column law. The factor cancels before summing over $I$, yielding the density bound $Cp^{\dim\Gamma_j}/b$. This proves convergence by bounded cylinder approximation at fixed $j,b$ followed by $b\downarrow0$. For $F=1_{\{W=0\}}$ the targets tend to zero by martingale convergence and $\mu\le C\omega$. Fix $j$ first, then $\ell$, so the two bad masses together are below $\mu(\Omega)$. Absolute continuity of the weighted pair measure now gives the positive original integral. No uniform bound on the number of types as $j$ grows is required.

## Detection and cited inputs

I checked the cited [two Cauchy–Schwarz steps](../notes/two-swap-paths.md), [translation coordinates](../notes/affine-spectrum.md), [autocorrelation calculation](../notes/affine-invariants.md) and [energy increment](../notes/phase-return.md). The first uses Jensen over the list and the box inequality in $x,u$ at fixed $z$. Changing $u,u'$ to $p_zu,p_zu'$ preserves measure. The resulting product is exactly $F_B\cdot (F_C\circ S_z)$. The action on differences sends $(d,s)$ to $(s/a,ad)$ and preserves the simultaneous invariants. The fixed-characteristic proof uses the action from the prime-field note and assumes the norm bound on the complement.

For fixed $d$, the Fourier coefficients in $s$ of $\Pi F_B$ are the mean squared moduli of the row-product transforms in $y$. This proves the Parseval identity and row sum bound. For fixed $y,y'$ the correlation in $x$ of $B(x,y)B(x,y')$, multiplied by $e(-[k,y-y'])$, is positive definite in $(d,k)$. Averaging gives $c$. The graph sum $\mathbb E_d c(d,Ld)$ is the fourth box moment of $B(x,y)e([Lx,y])$. Freezing one row and one column bounds it by the modulated cut norm. These identities use only the additive pairing.

If $\|\Pi F_B\|_2$ stays positive then $\sum c^2\gg q$. Since $\sum c\le q$, discarding $c<\tau$ loses at most $\tau q$, leaving $|X|\asymp q$. Positive definiteness and $c(0,0)\le1$ give the lower bound $\tau^2|Y|^2$ for the sum over differences in any $Y\subseteq X$. Cauchy–Schwarz gives additive energy at least $\tau^4|X|^4/q$ for $X$.

**Check of the Balog–Szemerédi–Gowers input.** Here is an independent derivation of the exact qualitative version needed. Write $N=|X|$ and suppose the energy is at least $\beta N^3$. Sums with at least $\beta N/2$ representations form a set $S$ of size $O_\beta(N)$ and account for at least $dN^2$ ordered pairs with $d=\beta/2$. Join two copies of $X$ on these sums. For the neighborhood $U$ of a random right vertex, $\mathbb E|U|\ge dN$ and the expected number of ordered pairs in $U$ with fewer than $\rho N$ common neighbors is at most $\rho N^2$. With probability at least $d/2$ one has $|U|\ge dN/2$. Markov gives such a $U$ with at most $4\rho N^2/d$ bad pairs. For $\rho<d^3/256$ remove vertices with more than $|U|/4$ bad partners. At least half of $U$ remains in $V$. Any $x,x'\in V$ admit at least $|U|/2$ intermediate vertices $t\in U$ good for both. Then
$$
 x-x'=(x+y)-(t+y)+(t+y')-(x'+y')
$$
gives $\gg_\beta N^3$ different tuples from $S^4$ per difference, since for fixed $x,x'$ the tuple recovers $y,t,y'$. Thus $|V-V|=O_\beta(N)$. Choose nonempty $Y\subseteq V$ minimizing $K=|Y-V|/|Y|$. For any finite $C$, adjoining the translates $Y+c$ one at a time gives $|Y-V+C|\le K|Y+C|$. Indeed if $Y'+c$ is the part already covered, its expansion $Y'-V+c$ was also covered and has size at least $K|Y'|$. Taking $C=-V$ gives $|V+V|\le|Y-V-V|\le K^2|Y|$. This supplies bounded doubling.

I checked [Green and Ruzsa, Theorem 1.1 and the bounded-torsion discussion on page 2](https://arxiv.org/abs/math/0505198v2). The coset progression has bounded dimension and size $O(q)$. Adding the span of its steps to its subgroup costs at most $p^{O(1)}$, a constant for fixed $p$. The first projection of this enlarged subgroup has size $\gg q$ since there are at most $1/\tau$ large coefficients above any first coordinate. Its kernel is bounded. A linear section gives a bounded union of translates of graphs, and a section map extends to the whole space by completing a basis. For a large intersection $Y$ with one translate, each difference lies on the untranslated graph with multiplicity at most $|Y|$. The lower bound for $Y$ contradicts $\sigma(B)=o(1)$.

Restricting to scalar phases would break this detection argument. In characteristic two take $B(x,y)=e([x^2,y])$. Then $c(d,k)=1_{\{k=d^2\}}$ and $\|\Pi F_B\|_2=1$. Each scalar twist has cut norm at most $\sqrt{2/q}$ because $x\mapsto x^2+tx$ has kernel of size at most two. The allowed additive maps include Frobenius.

## Limit of the affine experiment

**Labels and marks.** At stage $j$ the row and column multipliers can be rounded to precision $1/(10j)$ and the entire phase recorded since $p$ is fixed. Each failed test gains at least $1/(4j^2)$ in projection energy. The resulting nested partitions have bounded complexity for fixed $j$. Padding permits a single countable list. A diagonal subsequence gives limits of the ranks of every formal combination. Subadditivity makes the bounded-rank combinations a subspace, and a linear lift of a quotient basis makes phase addition exact on every board. Each old phase label differs from the corresponding lifted one by a bilinear form of bounded rank, readable from finitely many extra row and column coordinates. The bound may depend on the label.

For nonzero $L\in\Gamma$, orthogonality gives a normalized bilinear operator norm $p^{-\operatorname{rank}L/2}\to0$. Against row and column cylinders, all nontrivial phase characters therefore vanish in the uniform board limit. Product law on rows and columns plus uniqueness of finite-dimensional Fourier coefficients gives $\omega$. The old partition means converge on every positive-mass atom. Testing $A-A_j$ against an arbitrary row cylinder, column cylinder and character of a lifted frequency costs at most $1/j$ even for the extra labels. Taking the board limit first and then $j\to\infty$ identifies $W$ as the conditional mean on **all** recorded board labels.

The full endpoint density $qm/r$ has squared norm at most $q/r+(r-1)/r$ by line intersections. Its limit defines a bounded functional on $L^2(\omega)$ by testing cylinders, hence has an $L^2$ density. The marked submeasure is exactly $(q/r)A$ times uniform board law on each finite board. It has positive limiting mass, is bounded by $CW\,d\omega$, and therefore gives $W>0$ almost everywhere on marks. Distinct marked positions and distinct affine maps play separate roles in the two estimates.

For each crossed cell the uniform board law holds even given $z$. Replacing both copies of $A$ by $A_j$ incurs an error with $\lim_{j\to\infty}\limsup_{q\to\infty}$ equal to zero. Otherwise one could choose increasing board sizes and $j$ with one replacement bounded away from zero despite $\sigma(A-A_j)\le1/j$ and apply (3), swapping the two variables if necessary. At fixed $j$ null limiting atoms have negligible crossed mass. Martingale convergence and the uniform crossed marginals then give (4).

**Dependence and matching.** The countably many compactified ranks, ratios, finite labels and endpoint laws live in compact metrizable spaces. Recording the whole one-endpoint law $\nu_\sigma$ at each $z$ is essential. For continuous tests $f,g,h$ the identity
$$
 \mathbb E\,h(\sigma)f(d_1)g(d_2)
 =\mathbb E\,h(\sigma)\nu_\sigma(f)\nu_\sigma(g)
$$
passes to the limit by continuity of integration against the recorded law. This proves conditional independence, which weak convergence by itself would not imply. The full row law passes in the same manner.

Finite defect bounds are clopen events. Two partners of a fixed $L$ with defects at most $b$ would force their difference to have rank at most $2b$. Distinct representatives have differences of diverging rank, so countably many choices of maps and bounds yield uniqueness almost surely. Symmetry follows by taking the negative adjoint and linearity by summing defects. On each fixed finite-rank event the crossed correction (5) and its diagonal evaluation are finite-label identities.

At defect rank $>d$, the mixed character in (6) has mean at most $p^{-d/2}$ against arbitrary separate bounded endpoint tests of modulus at most one. The intercept terms are absorbed into those tests. Multiply also by a continuous bounded function of $\sigma$. Pass first on the clopen event of rank $>d$, then let $d\to\infty$. Products of continuous tests determine the complex measure on the enlarged space. The conditional coefficient vanishes on the infinite-rank event. Taking one frequency zero proves each separate Haar assertion. Countability allows all tests of frequencies to hold on the same conull set.

**Regular case.** A positive finite-defect event contains one of positive mass with a fixed bound $b$. Clopen convergence supplies a fixed positive mass on every sufficiently large board in the subsequence. Regularity of the list promotes the rank bound to all slopes. Hence every matched pair is almost surely constant in membership and $J,\iota$ can be fixed. Projection of the marked measure is dominated by $C P_JW$ times the projected board measure. This proves both domination and positivity without conditioning on a single slope label.

**Exceptional case.** For nonzero representatives the pairwise rank ratios can be made convergent simultaneously, ignoring finitely many initial zero ranks per pair. For each pair one direction of comparison is eventually bounded. Its corresponding implication on membership in $K_\alpha$ follows by passing the inequality to the compactified limit. These simultaneous implications rule out incomparable cuts. Rank subadditivity gives closure. For fixed $L\ne0,M$, defect at most $b$ and ratio $\operatorname{rank}L/\log_p(1/\nu_a)<N$ define an open event. Its finite-board probability tends to zero by the exceptional estimate with $\epsilon=1/N$. The open-set inequality for weak convergence and a countable union give $J_\alpha\cap K_\alpha=0$.

For centered real $f$, the left side of (7) is the pairing of the two row and column products under $T$. After projection the autocorrelations are evaluated at $d$ and $ad$. The zero frequency vanishes, and for $\gamma\ne0$ the map $a\mapsto a\gamma$ is injective. The resulting sum is bounded by $\max\nu_a\|f\|_2^2\|g\|_2^2$. The remaining term is $o(1)$ by (1). Cauchy–Schwarz permits arbitrary bounded weights on $z$, giving the product row and column law conditional on $\alpha$. For a fixed nonzero $L$, continuous weights supported on rank ratio $>1000$ are supported on $s_a\le p^{R/1000}$ on the finite boards. Rank Lemma 1 then forces the character integral to vanish against row and column cylinders throughout this open set, including the value $\infty$. Thus conditional on $\alpha,r,c$ the Fourier transform vanishes off $K_\alpha$. Convolution with Haar measure on the annihilator of $K_\alpha$ leaves this law unchanged, exactly the uniform extension property.

The first probability lemma applies to the **full** endpoint law. Its positivity implication transfers to marks by domination. The marked submeasure projected onto $J_\alpha$ is bounded by projected board law at almost every $\alpha$. Positive total marked mass gives a positive-measure set of parameters with positive conditional mass. Conditioning there preserves the zero integral (4) by nonnegativity. All assertions involving the recorded parameter $\sigma$ hold after this conditioning since $\alpha$ is a coordinate of $\sigma$.

**Final return.** Conditional on the parameter and both endpoints, independently refreshing the crossed phase extensions above $J$ retains every possibly nonzero coefficient in (6). Fourier uniqueness preserves their joint law. This replaces both crossed weights by $W_0=P_J W$ in (4). The conditional marked pair measure is the product of the two unnormalized restrictions at $\sigma$. Its row domination follows from the full row law. Close finite initial spans in $J$ under the involution by adjoining their partners. Each resulting space is finite-dimensional, even in characteristic two. The finitely many needed correction lengths are bounded in the regular case and fixed by $\alpha$ in the exceptional case. For equal types the crossed identity on a basis reduces to the diagonal identity. By linearity, if the common diagonal label is $\theta_0$, then
$$
 T_1(L)-\theta_0(L)=T_2(\iota L)-\theta_0(\iota L)
$$
throughout that finite space. Bijectivity of $\iota$ gives the required equivalence of the two return events. The second probability lemma now contradicts (4). This also covers $J=0$ using the trivial phase type.

## Consistency check for the spectral hypothesis

I also checked that the two cases admit dense marked examples satisfying (1). Take $q=p^d$ with $d$ prime tending to infinity. Use any $s$ slopes, each with the same intercept set $B$, where $s=\lfloor\sqrt q\rfloor$ or $s=d$. One can arrange $|B|\sim q/s$ and
$$
 \max_{t\ne0}|\mathbb E_{b\in B}e([t,b])|=o(1).
$$
Indeed, let $X_b$ be independent Bernoulli variables of mean $1/s$. The sixth absolute moment of $\sum_b(X_b-1/s)e([t,b])$ is $O((q/s)^3)$ for each $t$. Surviving terms have no singleton index and at most three distinct indices, each contributing at most $1/s$ in absolute expectation. Sum the moment bound over all $q$ frequencies and choose a realization no larger than this mean for the sum. Every deviation is then $O(q^{1/6}\sqrt{q/s})=o(q/s)$, including at zero, which controls $|B|$.

On a nonzero translation frequency $(u,v)$ the pullback sends the frequency to $(av,u/a)$ and acts unitarily on differences. For any one input, at most one slope has $v-u/a=0$. Every other coefficient after averaging over intercepts is $o(1)$ uniformly, before the slope weight $1/s$. The sum of block norms in each column is at most $1/s+o(1)$ and the same holds for rows by self-adjointness. The Schur bound gives (1). Mark each covered cell once. The second moment of line multiplicities gives covered density at least $r/(q+r-1)$.

For $s=\lfloor\sqrt q\rfloor$ the only proper subfield has size $p$, its multiplicative cosets have negligible mass, and the regular argument applies on the given list. For $s=d$ even a positive sublist has largest mass at least $1/d$, which exceeds $q^{-c}$ eventually for every fixed $c>0$. No unbounded proper subfield exists, so the exceptional argument applies. These examples test compatibility of the hypotheses. They make no rainbow claim.

## Independent finite checks

I ran the [checker](conditional-check.py) with Python 3.12.14 using only the standard library, integers and rational arithmetic, with no seeds. A second run reproduced [the output](../outputs/conditional-review.txt) byte for byte.

```sh
python3 review/conditional-check.py > outputs/conditional-review.txt
python3 review/conditional-check.py | cmp - outputs/conditional-review.txt
```

* For three bilinear forms on $\mathbb F_2^4$ the checker runs through all 67 subspaces and all sign functions modulo multiplication by affine signs. The bound is attained at ranks 0, 2 and 4. All 16,384 binary symmetric-form and linear-twist pairs pass.
* In fields of sizes 4 and 9 it compares the exponent histograms in the expanded second moments and checks (5) at all additive map pairs, nonzero slopes and endpoint pairs with a prescribed varying intercept. It also checks the translation-averaged row identity with nonuniform slope weights. In size 9 the partner changes with slope for 72 of 81 maps.
* It tests all 16,384 subsets of $\mathbb F_{16}$ containing zero and one in the field-growth argument, 32,768 board and translated-graph combinations over $\mathbb F_4$, and the scalar obstruction over $\mathbb F_8$.
* For a seven-bit phase space the known suffix varies along a chain and the complementary subspace can depend on that suffix. All 24,576 label checks pass at the level containing the required frequencies. Forcing $\ell=j$ instead causes 256 pointwise inequalities to fail.
* Four unequal conditional endpoint masses give original pair mass $1987/8192$ and weighted mass $63/128$. At twelve combinations of row and phase levels both endpoint measures and both projected crossed measures agree with the formulas. The checker also verifies the truncation bounds.

These computations test finite identities and detect false strengthenings. The asymptotic verdict rests on the arguments above.

## Reviewed versions

SHA-256 digests relative to the project root follow. Only the probability manuscript changed during this review.

```text
ed00dc2d5f09a7eb2c0dc0b92f26e8883da906e51241e6f255d6f6806f8460e3  notes/affine-rank.md
ff582d437f3cf0810754eac6c83f4074cd2be60ba8a5ae007f9e8c50901d3f4d  review/versions/conditional-return-input.md
d47248f0b067d2b7567c19595d710f347a1bad9b7c5f5b616868e103963baa40  notes/conditional-return.md
dbea8c3dd83f37068796f89f156999aeca88e8103caea9ee9712e2581ad3a4cc  notes/affine-limits.md
4e078480b3d6aa303584d3126e94aa2dc94611cf3b107b085532b2027cb913f6  review/conditional-check.py
084c84ef700516dd48a12fbe75f8da81d49b21ef0ecf1b8d45c49bfd84d9ace1  outputs/conditional-review.txt
```
