# Independent review of triangular readings and entropy on four faces

28 December 2026. Internal AI reviewer `/root/review_readings`. I received the two notes without the research conversation or a suggested verdict.

**Verdict.** I accept the two notes at the hashes below. I compared both revisions with the [saved inputs](versions/). No objections remain. This is a mathematical and computational review. I make no finding on priority or Lean verification.

[Erdős 810](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean) asks for one fixed positive edge density for every sufficiently large order, in simple graphs using at most as many colours as vertices, with all four-cycles rainbow including those with chords. Properness and bipartiteness are additional conditions. Even after the [reduction to proper tables](octahedra.md), no argument here extracts the specified four faces and readings from an arbitrary dense example. The results constrain a method of finding violations. They leave the existence question open.

## Objections and resolutions

* The [initial entropy note](versions/entropia_triangular-input.md) gives equality for an abelian sum with independent uniform inputs. The reference law matters. For the binary sum, fix the coins, keep the input law uniform, and change only the reference for $a$ to $(3/4,1/4)$. Then $2D=\log(4/3)$ and the right side exceeds the left by $4\log(4/3)$. The revision takes $P=Q$ with constant coins.
* Both notes now specify finite alphabets for the four faces and bound all three part sizes where the [ordinary octahedron estimate](../notes/octahedra.md) is used. This permits padding with unused indices, even after reordering the parts. The [initial reading note](versions/lecturas_triangulares-input.md) also left the integrality of the list length implicit and allowed ambiguity about conditioning in (3). The revision specifies an integer $n$, finite private coins and three separate conditional bounds.

## Triangular readings

In [Theorem 1](../team/810/orquestador/lecturas_triangulares.md), the three applications of the second moment duplicate an input together with precisely the coins indexed by it. A coin persists across the two corners that share its label. Fresh randomness for each of the twelve labels is valid. After revealing $c_0$ the first four label tests use independent blocks. The last uses a fresh $c_1$ and coin with $b_0$ fixed. The resulting fifth power bound costs no factor for the alphabet sizes. This proves the upper bound for each law, hence for the supremum.

For the converse, fixing the root and its three neighbours determines the other three adjacent completions uniquely if they exist. The last corner tests compatibility. Each genuine neighbour has probability $1/n$, and adding dummy choices never creates a success. This remains true when indices repeat. The middle inequality in (2) follows from $|H|\le n^2$.

Each of the three hypotheses of (3) is necessary if one only imposes the other two. Take independent uniform $a,b,c$ of order five and the Latin square $T$ with rows `01234 10342 23401 34120 42013`. There are 1,949 octahedra. Each line gives success probability one with the two remaining bounds set to $1/5$. Applying (3) would require at least $5^5=3,125$ octahedra.

| Omitted bound | $x$ | $y$ | $z$ |
|---|---|---|---|
| $x$ given $b$ | $b$ | $a$ | $T(b,a)$ |
| $x$ given $c$ | $c$ | unique $y$ with $T(c,y)=a$ | $a$ |
| $y$ given $c$ | unique $x$ with $T(x,c)=b$ | $c$ | $b$ |

## Information and concentration

In Theorem 2 conditional independence under $Q$ given the shared input bounds the conditional mutual information under $P$ by $D(P\Vert Q)$. For instance,
$D(P_{xb}\Vert\mu_x\otimes Q_b)=I_P(x;b)+D(P_b\Vert Q_b)\le2K$.
Thus the combined loss from the seven upper tails and three lower tails is at most
$7(2K+\log 2)/\log L+3/L$. The joint mass of a good triple equals each of its pair masses by properness. This gives the stated factor $L^2$ between marginal masses.

After the light intervals are removed, at least $4/5$ of the probability remains good. Each positive $y$ mass belongs to at most $3+4\log_2 L$ expanded dyadic intervals, so there are at most $10L(3+4\log_2 L)$ surviving scales. At the selected scale every good atom has mass at least $1/(4L^5t^2)$, forcing $t\to\infty$. Only the alphabet tests and the local conditional tests are applied to the individual readers. Requiring the pair ratios locally would be unjustified. The local filters retain positive $P$ mass, hence positive $Q$ mass bounded below in terms of $K$. With $s=\lceil 2L^2t\rceil$, the conditional cap is at most $L^3(2L^2+1)/s$, which suffices for (5).

The product reference is essential. Allowing three identical uniform coins under $P=Q$, constant main inputs and outputs equal to those coins would give zero information costs and maximum atom $1/n$ on the diagonal table. Each restriction to at most $s$ letters per part has at most $s$ octahedra.

For the four-face corollary remove the common coordinates after conditioning. The disjoint input groups $a,b,c$ have exact memberships $124,123,134$. The opposite readings give the four information bounds in faces $2,4,2,3$ respectively in the order of (4). Conditioning outside the top $l$ cells is legitimate even if the event is invisible to a face. Writing $F$ for the variables on one face and $B$ for the event indicator, the mean conditional divergence is $D(P_F\Vert Q_F)+I_P(F;B)\le K+\log 2$. The remaining atom bound $1/(l\eta)$ and Theorem 2 contradict uniform decay on restrictions. For varying $W$, apply the chain rule on each face and Markov's inequality to the sum. When $K=0$ the conditional divergences vanish almost surely. The same size bound then applies to every retained fibre. No rate uniform over arbitrary non-rainbow sequences is asserted.

## Entropy and products

In the [entropy note](../team/810/orquestador/entropia_triangular.md) each conditional duplication preserves both marginals with the fixed variables and costs at most twice the previous divergence. Consequently each corner has exactly the original law, even when private coins are dependent under $P$. The five new blocks are disjoint and each earlier input is already revealed. Since $U_l$ is a function of $L_l$,
$I(V_l;L_l\mid U_l)=I(V_l;L_l)-I(V_l;U_l)$.
The chain rule charges the sum of the five unconditional information terms to the final divergence, at most $8D$. The projected label support has size at most $O(H)$. The alternative fifth block also satisfies these conditions, and each conditional entropy has total coefficient five across the six permutations.

In fact the equality example works for any finite group with $X=bc$, $Y=c^{-1}a$, $Z=ba$ and independent uniform inputs under $P=Q$. All six conditional entropies equal $\log n$. The proved inequality and the rooted upper bound force $O(H)=n^5$.

For the product, the count factors because the constraints are coordinatewise. The input law may correlate the output coordinates. After conditioning on $W$, averaging the two fifth blocks charges $D_2$ once, $D_3,D_4$ twice each and $D_1$ eight times. The simultaneous relabelling $(1\ 2)(3\ 4)$ exchanges the first two costs. This gives the coefficients $9/2$ and $2$ in (3). For any $k=k(n)\ge1$, the left side per factor is bounded below by the negative logarithm of the largest allowed $O(H_j)/n^5$. Padding each rainbow orientation to $n$ gives uniform decay of that ratio, regardless of $k$.

Conditioning on $W$ cannot be omitted. Take $H=\{(0,w,w):1\le w\le n\}$ and let each face consist only of the common uniform $W$, with $P=Q$. The row is constant and the column and colour equal $W$. Then $O(H)=n^2$. The unconditional version of (3) would give $3\log n\le(5/2)\log n$, and an unconditional list covering half the mass would need at least $n/2$ cells.

## Reproduction and attempts at falsification

Python 3.12.14, standard library. I inspected both author programs and reproduced the outputs byte for byte with their seeds 810280901 and 810280906. The [independent program](readings-check.py) uses no sampling. [Its output](../outputs/readings-review.txt) records finite tests only.

```sh
python3 -B review/readings-check.py | cmp - outputs/readings-review.txt
cd team/810/orquestador
python3 -B verifica_lecturas.py | cmp - verifica_lecturas.out
python3 -B verifica_entropia_triangular.py | cmp - verifica_entropia_triangular.out
```

* On ordered pairs of rows and ordered pairs of columns, join two pairs when the corresponding cells have the same symbol. The part-preserving homomorphisms from $K_{2,2}$ into this graph count octahedra. This agreed with the successful completions of all 56,619 roots among 11,776 labelled partial Latin squares of order three.
* I enumerated all 4,862,025 combinations of binary partial tables and deterministic partial readers obeying the three caps for uniform binary inputs. I also tested local filtering with a skew product reference. The surviving probabilities under $P$ and $Q$ were $64/125$ and $1/8$.
* For integer weights of sum $M$, I compared exact rational exponentials of $M$ times entropies and divergences. The tests include 6,120 oriented binary inequalities, all six equalities for the symmetric group on three letters, and a direct joint law on 18 bits with 2,048 positive atoms. I checked the eight corner marginals, three entropy identities and ten block inequalities.
* Sixteen four-face systems use binary and ternary factors with a part permutation, varying restrictions, weights, private bits and common coordinates. The tests also check the two asymmetric estimates before averaging and the conditional divergence decomposition.

## SHA-256

```text
550dca163952e3b6f265079b1734d0d85ad91a1acfe39ce0dc0636e731960b16  team/810/orquestador/lecturas_triangulares.md
944fa7be03ff4080711e974a5f2619ca190292bff59e2b6a8bf0de157ef0b5a0  team/810/orquestador/entropia_triangular.md
9aacde4b25c29c8e0f1e2f653ebbe10999261082453ccf72c431b5f984e04592  review/versions/lecturas_triangulares-input.md
a365442d6e220e503d3b05c07f07a5f2e44f94779f6d641468491e404af1a780  review/versions/entropia_triangular-input.md
7c62f1a42ea37d1d8e403859ba03fa75082e3f80c5991d2e70f80221c46989a9  team/810/orquestador/verifica_lecturas.py
222f9cddb2b3c8b6e7a09533fa8a7f099e7c381c20cf1421e77af6f985b4d29e  team/810/orquestador/verifica_lecturas.out
12214b0d0cda1a4619f03feb85d21769a8f1150a5aa4eeae232995692a2627c8  team/810/orquestador/verifica_entropia_triangular.py
cff372a799b15bbbbd9bb61ac2e9c0795ab88d3b0dd799727065b8f2f4fd047e  team/810/orquestador/verifica_entropia_triangular.out
fefc5708e032e982af438a832c2d541af6d2dc6aa92d079cd8880263c3e81d4e  review/readings-check.py
ee5d5c8019575a8be93bf727c8c38b317ef6184f8049c4823e5ee7a87c8c8fff  outputs/readings-review.txt
```
