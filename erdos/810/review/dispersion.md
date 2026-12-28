# Independent review of dispersion, recolouring entropy and short lists

28 December 2026. Internal AI reviewer `/root/review_dispersion`. I received four manuscripts without the research conversation or a suggested verdict.

**Verdict.** I accept the four results at the hashes below. I compared the two revised texts with their saved inputs and checked the dependencies. All objections are resolved. This is a mathematical and computational review. I make no finding on priority or Lean verification.

[Erdős 810](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean) asks for one positive edge density for every sufficiently large order, in simple graphs using at most as many colours as vertices, with all four-cycles rainbow including those with chords. The [reduction to proper tables](octahedra.md) permits a loss of constant density. Even there the entropy upper bound still allows a single colouring. The mixed estimate requires many alternatives with few rectangles to force a contradiction. The short-list result uses exact opposition of signs, which two empty crosses can defeat, and it still permits a small fixed positive ratio of indices to states. **The graph question remains open in this work.**

## Objections and resolutions

* The [initial entropy note](versions/entropia_soporte-input.md) could be read as bounding the number of labels separately in each realization. The revision fixes one common palette. To see the issue, take the dense [outer tables](../team/810/obstruccion/defecto_hereditario.md) of order $n=m2^m$ for even $m$ with $n/2$ colours. Only same-colour pairs sharing the first row coordinate $x$ can conflict, so there are $O(n^3/m)$ conflicts. Choose a palette uniformly from $\lceil\exp(n^4)\rceil$ disjoint copies and relabel all colours accordingly. One cell identifies the palette, adding at least $n^4$ to entropy with no change in conflicts. The revision also describes the author's 243 assignment weights as nonuniform. They have five different values.
* The [initial mixed note](versions/dispersion_mixta-input.md) allowed $\tau_n=-1/n$. The counted sets are then empty, but the trace $0$ exceeds the proposed upper bound $\tau_n$. The revision takes $\tau_n\ge0$. It also invokes (2) with $L^{1/4}$ for the threshold in (7).
* The last paragraph of the same input used $k\ll\sqrt n$, which can mean $k=O(\sqrt n)$. The requested change to $k=o(\sqrt n)$ matters. Here is a boundary example satisfying the conditions on alternatives.

For a prime $k$ put $n=k^2$. Over $\mathbb F_k$ let the support consist of incidences $y=ux+b$ between rows $(u,b)$ and columns $(x,y)$, coloured by $x-u$. Every colour is a perfect matching. Every row and column has degree $k$, so $d_z(e)\le k$ for every cell and every colour. Take $B_z=A$ for each of the $k$ colours, with $\tau_n=1/k$ and $D=1$. Distinct rows share at most one column, so the ordered rectangles all repeat a row or column. Inclusion-exclusion gives

$$
 |B_z|=kn,\qquad C_4(B_z)=n(2k^2-k)=(2-1/k)k^4 .
$$

This respects (7) since the sum of all the sizes is $n^2=o(kn^2)$. The same support tests two other hypotheses below.

## Dispersion of one law

In [dispersion of colours](../team/810/orquestador/dispersion_colores.md), the event cutoff preserves the expected entry bound. Nonnegativity makes the crossing functional monotone under deletion. For truncated $Q$, $\|Q\mathbf1\|_2^2\le L^2/n$, so deleting rows above $B/n$ costs at most $L^2/B$ per realization. A contradiction to (1) requires positive $C,L$.

The small classes have total relative size at most $\eta$. On the large classes the weights $s_I/n$ indexed by $(I,y)$ sum to at most one. By Cauchy the first lower bound is $(\delta/2)^2/C$. Squaring after averaging gives the second lower bound $\rho=\delta^4/(16C^2)$. The derivative in either mask slot costs at most $BC/n^2$ per entry. This uses the pointwise row cap on one copy and the expected entry cap on the other, allowing arbitrary correlations.

For refinement, truncating either singular vector in uniform $L^2$ at $4/\epsilon$ loses at most $\epsilon/4$ in correlation by the first moment of its tail and the unit first moment bound on the other vector. Rescaling and maximizing over signs gives correlation above $\epsilon^3/32$. The column sign remains visible since the projection only averages rows. The squared correlation is a lower bound for the gain in normalized squared Frobenius norm. Starting from a bound $k$ on the number of parts, $k\,2^{\lceil1024\epsilon^{-6}\rceil}$ suffices at the next level.

The old weights stay fixed on replacing $P$ by $P'$. One drops them by positivity before comparing traces with a signed residual $D=A-P'$. Cauchy on the two Gram matrices gives $\|QD^\top\|_F\le\|Q\|_{S_4}\|D\|_{S_4}$. The largest singular value bound and $\|D\|_F\le n$ give $\|D\|_{S_4}\le n\sqrt\epsilon$. Thus the error before the weight factor is at most $2L^2\sqrt\epsilon$. More than $(8BC/\rho)^2$ transitions suffice to find a consecutive pair with the required small difference. Each level chooses $\epsilon$ from the **previous** bound on the number of classes. The maximum of these finitely many bounds is independent of $n$, even if the successful pair varies with $n$. This justifies the final limit.

The expected entry bound is essential. For $Q$ uniform on the affine incidences above,

$$
 n^4\|Q\|_{S_4}^4=2-1/k,\qquad b=M_A(Q)=(2-1/k)/n,\qquad
 2\log n+\tfrac12\log b-H(Q)=\tfrac12\log(2-1/k).
$$

Thus both the dispersion conclusion and the diverging cell entropy deficit fail without this bound. Here $n^2\max Q=k$.

## Entropy of colour assignments

In [support entropy](../team/810/orquestador/entropia_soporte.md), coincident rows give $b\ge 1/n$, so $B=n^2\sqrt b$ is positive. Bounding the two opposite light entries by $K/B$ times the mask gives $\mathbb E n^4\|Q'\|_{S_4}^4\le K^2$. The cutoff theorem first takes $n\to\infty$ at fixed $K,L$. Markov on the complementary event costs $K^2/L^4$ since $|Q'|\le1$. Then let $L$ increase. For the square-root matrix, exchanging the two columns interchanges the opposite products in Cauchy's inequality. Their sums with the two required cross indicators are both $M_A(Q)$. The constant unit vectors give $\mathbb E\sum\sqrt Q\le n b^{1/4}=\sqrt B$. The negative part of $\log(BQ)$ under size bias therefore costs at most two. The positive part is at least $(1-o(1))\log K$ in expectation for every fixed $K>1$. Letting $K$ increase last proves (1).

I rechecked the [recolouring recurrence, section 1](../team/810/obstruccion/entropia_giros.md) at the hash in [the previous review](modes.md). The actual ordered pair of successive cells has distinct entries and mean conflict probability $\lambda$. Its two marginal laws given the prefix are identical. Their product includes ties and has mean crossing probability $b_j$. Tilting the product by $\exp(-1_F)$ for the crossing event $F$ gives the first inequality in (4) after averaging. The divergence on the left averages to $h_j-h_{j+1}$. Jensen gives $b_j\ge n^{-4}\exp(2h_j)$. In the recurrence for $W_j$, the geometric bound uses $(1-t)^{j+1}\le1/(1+t(j+1))$ for $0<t=2\lambda<1$. For $t=0$ the lower bound is $j+1$. For $t\ge1$ it suffices to use $W_j\ge1$. A singleton class uses only $j=0$ and has no pair cost. Empty classes have zero sampling weight.

For the possible extremal subsequence, $b_*=(1+V/a)/n\to0$ and $b_*\ge1/n$. The positive deviations satisfy
$2\mathbb E_*(h_j-l)_+\le mn/a+8$.
The subtraction of $\log(s_i!)$ is justified by ordering each class uniformly after fixing its set. Conditional subadditivity requires no independence between these sets. Using $\sum_i\log(s_i!)\ge a\log(a/m)-a$ and $H(S)=o(n^2)$ gives the lower bound on the mean of $h_j-l$. Together these imply (6).

One can take $\tau$ with $C\tau/\delta\le1/8$. The probability of $s\ge\tau n$ and $\lambda>D b_*$ is at most $4/(\tau D)$ by (5). Increasing $D$ controls the remaining exception by (6). In the middle interval, monotonicity bounds the absolute deviations by $5D$ for large $s$. Telescoping costs at most $10D$ plus $\lambda$ times the interval length. Thus an index with $b_{j_*}=O(b_*)$ exists for each good choice, and can be fixed before seeing its prefix. Averaging over that prefix gives $\Pr[T(x,y)=i\mid S]/s_i$. The factor $s_i/a$ cancels the class size. The good event of probability at least half gives an entry cap $2/a\le2/(\delta n^2)$. The cell lemma contradicts the middle entropy lower bound. The resulting $\omega(n^2)$ deficit is a sequential statement for $V=o(n^3)$. It gives no fixed reduction of the exponent $1/2$ when $V=0$.

## Mixed dispersion

In [mixed dispersion](../team/810/construccion/dispersion_mixta.md), after the joint cutoff, scale each row to the smaller mass, with a zero row retained as zero. Left multiplication by a diagonal contraction preserves the Schatten bound. Equality of row sums then enforces the common mass needed in (3). Small parts cost at most $\delta/4$. The number of ones in regions where $P<\tau$ is at most $\tau n^2$ by summing the projection. Thus the two low-density losses together cost at most $\delta/4$ in expectation. The product $a_I b_I$ dominates $\min(a_I,b_I)^2$. Weighted Cauchy and Jensen give $c=\tau^2\delta^2/4$.

The derivative bound is $C^2/n^2$ per slot. The row and column bounds on $R$ imply $\|R\|_{\rm op}\le C/n$. Moving the last residual to the front of the second trace by cyclicity places it next to $Q$ in both errors. This proves the claimed $2LC\sqrt\epsilon$ bound with a single Schatten cutoff. The same finite refinement argument applies with $BC,\rho$ replaced by $C^2,c$.

The matching may be chosen at random. A **fixed** matching of mass one generally fails the expected entry cap. For even $n$ take the diagonal together with the upper-right block of side $n/2$. Let $Q$ be uniform on that block and $R$ uniform on the diagonal. All other assumptions hold with $C=4$, $n\|Q\|_{S_4}=2$ and common row mass $1/2$. For a block cell $(x,y)$ only the diagonal positions indexed by $x,y$ give both crosses. The mixed trace is $2/n$.

For (6), padding to $m\ge n$ gives $\mathbb E R\le 1/(mn)$ entrywise. Each chosen cell contributes $d_z(e)/n$ times its $Q$ weight to the trace. The expected common mass is the count in (6) divided by $mn^2$. In (7) the membership cap gives $\mathbb E Q\le D/(mn)$, and coverage plus the per-row cap gives $\min(q_x,r_x)\ge q_x/\max(1,D)$. Multiplying back by $mkn\max(1,D)$ yields the stated little-oh estimate. Repeated rows alone contribute at least $|B_z|^2/n$. This explains the strict scale restriction in the final paragraph.

## Short lists for a hidden letter

I checked [the short-list proof](../team/810/construccion/lista_de_letras.md) against [signed antisymmetry](../team/810/construccion/antisimetria_completa.md) and [collision expansion](../team/810/construccion/expansion_por_choques.md). Both dependencies have the hashes in [the signs review](signs.md).

Right multiplication of all the signed maps and $A$ by $P_{z_0}^{\mathsf T}$ preserves $AP_z^{\mathsf T}$ and original graph disjointness. We use $B=A^{\mathsf T}$ after this change. Moving from $P_zB$ versus $-AP_z^{\mathsf T}$ to $P_zBP_z$ versus $-A$ permutes the exceptional columns and preserves the number of isolated discrepancies. Comparison through $z_0$ then costs at most $e_z+e_{z_0}$ rows, as many columns and $2n$ further positions. Inversion and left composition transport these sets bijectively. This justifies (2) for arbitrary words, including repetitions and inverses.

Take $\alpha\le1$ by decreasing it if necessary. Under $\eta\log n\to0$, a valid choice is
$L=\lfloor\log n\min\{\log n,(\eta\log n)^{-1/2}\}\rfloor$,
with the second argument infinite for $\eta=0$. Then $\log n=o(L)$ and $L\eta=o(1)$. The expected fraction of discrepancies for any fixed subword is at most $4L\eta+2L/n$. In particular the independent suffix used later has this bound.

The separation argument in the earlier note applies to both parts, by transposing and inverting the signed partial injections. Three good rows close to a given one, including that row, would appear together on at least $0.7m$ injections. At most $0.06\alpha n$ of these hit the exceptional columns in the three rows. The remaining case requires three signs pairwise opposite. Thus there is at most one alternative good destination per good index, with a unique sign at distance at most $\delta n$.

For fixed $\delta=\alpha/1000$, sampling $O_\delta(\log n)$ probes in each part separates the signed pairs at distance above $\delta n$ with probability tending to one by the binomial tail bound and a union bound. Before imposing separation, conditional on the word, the preimages are uniform, so their expected discrepancy fraction tends to zero. Conditioning the probe choice on separation preserves the latter estimate, allowing fixed lists. Two independent conditional copies given $Z$ have the same signed preimages there. Any pair of destination columns at distance above $\delta n$ causes disagreements on at least a $\delta/2$ fraction of the aligned row probes. The same holds for rows. Each copy sends at most a $10\eta$ fraction to bad indices in either part. Thus the expected fraction of failed substitutions tends to zero.

Here the reconstruction samples a full second word from its conditional law. Its unconditional law is again the uniform word. For the index selected by the chain rule, the prefix is independent of $z_j$, and conditional on $Z$ the copy is independent of the entire first word. Therefore
$I(z_j;\widehat V)\le I(z_j;Z\mid z_1,\ldots,z_{j-1})=o(\log n)$.
Left cancellation reindexes the inputs and signs together in both copies. In the expression for $\widehat V$ of length at most $2L$, each letter is still marginally uniform. Linearity of expectation in (2) gives an expected $O(L\eta n)$ removed indices. Taking a minimum cover by fixed tie breaking makes the list a function of $\widehat V$ alone.

On the completed graph of $p_{z_j}$ the two signs cancel. The reading through $V$ is the reading of the transposed graph through the independent suffix $W$. For a fixed exceptional set of size $h$ after fixing $W$, disjointness on the original domains bounds the exceptional probability by $h/(mn)+\eta$. This applies to the errors of $WB$, to the comparison $B$ with $-B^{\mathsf T}$, and to the union of possible sign changes under substitutions. For the last union, row substitutions cost $\delta n^2$ positions. Column substitutions cost another $2\delta n^2$ since each intermediate row has at most two possible sources. Failed substitutions cost $o(n)$ positions in expectation on the completed permutation. Restriction back to the original graph and removal of the cover cost at most $e_{z_j}$ and one position per removed index respectively.

The total expected loss is at most $3n/1000+o(n)$. Markov gives success probability above $1/2$ for large $n$. Disjoint graphs and $4Ln$ remaining discrepancies bound the list size by $8L$. The entropy lower bound on information is at least $\tfrac12\log(m/(8L))-\log 2$ for large $n$, contradicting the preceding upper bound. This proves a uniform positive $c_\alpha$ by the subsequence criterion.

For the state corollary, a violating sequence can first be truncated to $r\le N$ with $N-r=o(N/\log N)$. The collision argument through the exclusion of many double fibres uses only $r/N\to1$, including the two applications of triangle removal and the fixed moment $32$. In the last step, setting $a=N-r+1$, the reciprocal sum is at most $r/2$ because each close pair contributes at most one. A state with $h_z>2a$ contributes more than $2/3$ whenever $h_z+a\le N/10$. The latter condition holds in $N-o(N)$ states. Thus at least $N/4-o(N)$ states have $h_z\le2a$. Keeping one index per image and padding unused rows provides at least $N/5$ disjoint injections with defect at most $3a/N=o(1/\log N)$. The new bound applies with $\alpha=1/5$.

## Reproduction and attempts at falsification

Python 3.12.14, standard library. I inspected the three programs supplied by the authors and reproduced the outputs byte for byte. The colour and mixed dispersion checks use seeds 810280925 and 8102901 respectively. The [independent program](dispersion-check.py) uses integers and fractions without sampling. [Its output](../outputs/dispersion-review.txt) records finite tests only.

```sh
python3 -B review/dispersion-check.py | cmp - outputs/dispersion-review.txt
cd team/810
python3 -B orquestador/verifica_dispersion_colores.py | cmp - orquestador/verifica_dispersion_colores.out
python3 -B construccion/verifica_mixta.py | cmp - construccion/verifica_mixta.txt
python3 -B construccion/verifica_lista.py | cmp - construccion/verifica_lista.txt
```

* For all 527 nonempty binary supports up to order three and their 2,586 row partitions, I tested a three-atom coupling, both mask derivatives, the lower bounds, energy increments for all row signs, and the two trace errors separately. In 288 cases the latter errors had opposite signs. An order 24 support triggers both the singleton exclusion and the low-density exclusion. Another 1,836 tests check truncation and the square-root inequality.
* For integer counts of sum $M$ I computed $\exp(MH)$ as an exact rational. For the additive entropy step I used $\log(2^k(1+z))\ge693k/1000+2z/(2+z)$ for $k,z\ge0$. This certified even the coefficient $2/3>1-e^{-1}$ in the tested cases. The law on all 729 assignments to six cells has 28 size vectors and 63 nonempty conditional classes. Enumerating sets of prefix cells gives the same one-cell marginal at all 168 prefix levels. Conditioning the mixture on class size at least two retains mass $211/243$ and respects the $2/a$ cap.
* The incidence example was checked for $k=2,3,5,7,11$. The fixed diagonal example was checked for even orders from two through 32.
* An order four signed system has four disjoint full maps, showing why a large-order qualification matters. After restricting and changing two completions, 64 words give 30 codes for two probes in each part. I enumerated all pairs of words with a common code with the conditional weights, checked both marginals, and compared the information before and after reconstruction for each letter. The common probability denominator was 3,840.
* In an order 16 system I tried all 120 words of lengths one to four in the identity and one generator with its inverse. I minimized the number of removed indices by enumerating row sets and then taking the columns with largest remaining counts. Six words require removal, up to ten indices. If graph disjointness is dropped, nine copies of one swap survive the list test at $L=1$, exceeding $8L$.

## SHA-256

```text
4697cabdc80c18d61fb4a30f2386986ad725c3c52f1e34a24e4efa1b4d13780a  team/810/orquestador/dispersion_colores.md
0731b543bb3e12c0e9a5fd0a909421a844518321d4ca8c9fcebb24d79fab087c  team/810/orquestador/entropia_soporte.md
3ba901da7e3d24a700db0af3d5aa2fb7af535a1951ae594c6e70365c16dfd050  team/810/construccion/dispersion_mixta.md
d3e1ee3a6a73fd7d78ee5427e69a486fa0c445b082fcf9f86a7b16fb2630ca57  team/810/construccion/lista_de_letras.md
85a94800de8b7e6a7ab88156e837b7777a926bf564159fb663ece44dfbedb743  review/versions/entropia_soporte-input.md
f8e1f2f48f2bf264c81e6b83a8b2cfd631e11935fe07c84297eb1ab6230a9ed4  review/versions/dispersion_mixta-input.md
42f566cbbebb1a65ba1656d408ad0d6843336c1f584157135b80e2d025af9798  team/810/orquestador/verifica_dispersion_colores.py
5153b8c5d70802a6ee93e2eb48515595a3b12fc3c341954313e04b8ca25677ce  team/810/orquestador/verifica_dispersion_colores.out
ee6725131be05d2633bcdfcca84ac05fb2aa932dc25abfbc714f6da46f4ac2d2  team/810/construccion/verifica_mixta.py
9a2bcf0024b42b05e52a40d8466634934ec6765b0e9552be669ae15617a18ad1  team/810/construccion/verifica_mixta.txt
229458cfe405762b9b0dde2a0d1acd47c0d43d93273bcad8a638a2bc9a90c972  team/810/construccion/verifica_lista.py
783779b22ae89e8315f27fad4cf2d803a6d617e3cdc494215a9aa51cf61c3469  team/810/construccion/verifica_lista.txt
a9c22640f10702c065efe7bcdc000ce9c5fb4dea9d6e63c9ff05106f58bc67bc  review/dispersion-check.py
0e3b05c482672ef37cdae864f91f36503c01a4c38b8829fbff4d2a7e36dbc9b5  outputs/dispersion-review.txt
```
