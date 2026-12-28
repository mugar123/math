# Independent review of *Two potentials for graphs with rainbow four-cycles*

28 December 2026 · Codex reviewer `/root/review_two`

**Verdict.** I found no remaining mathematical objection to Theorem 1 or Corollary 2 in the corrected manuscript. The claims hold with repeated incident colours and with chords allowed. The paper gives a quantitative partial result for Erdős problem 810.

I saved the input before reading it, checked the argument independently of the research note and earlier reports, and compared the revised source against the saved copy. I also ran the Lean checks and wrote the finite checker included below. This is an internal machine review.

## Scope of the result

Let $M(n)$ be the largest possible number of edges on $n$ vertices with at most $n$ colours under the rainbow condition. The question asks whether $\liminf M(n)/n^2>0$. A negative answer would follow from a subsequence on which the ratio tends to zero. A construction for an arbitrary unbounded sequence alone would not prove an affirmative answer. With $C=1$ the theorem shows $\limsup M(n)/n^2\le 1/4$. It leaves every candidate constant in $(0,1/4]$ undecided. The lower bound on palette size assumes a fixed excess over one quarter.

The [formal statement at the pinned Google DeepMind revision](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean) agrees byte for byte with the local copy. Its colour function need only be symmetric on edges. There is no surjectivity, properness, induced-cycle or bipartiteness requirement. The statement in the introduction preserves the order of the quantifiers. In the bipartite version of the paper, $n$ is the size of **each** side, the palette bound is $Cn$ and crossing pairs are counted in one direction.

## Objections and recheck

| Input location | Issue | Resolution in the corrected source |
| --- | --- | --- |
| Abstract, lines 35–38 | At order one, $L=0$ makes the displayed expression undefined. Simplicity was implicit. | The abstract explicitly assumes a simple graph and $n\ge2$. |
| Introduction, line 66 | A matching of arbitrary colours does not give the stated restriction. The two diagonal edges of a fully rainbow $2\times2$ array illustrate the problem. | The text specifies a single monochromatic matching and the submatrix on its endpoints. This gives $m+\binom m2$ occupied cells at most. |
| Reference [EP], lines 402–405 | The catalogue link did not distinguish Bloom's collection from the independently maintained *Erdős Problem a Day*. | Bloom's entry, the tracker and the formal statement are now separately labelled and linked. |

The source diff contains just these three edits. The theorem statements and proofs are unchanged. All three points are closed.

## Mathematical checks

1. **Averaging and losses.** Orthogonal projection gives $\langle A,A_{\mathcal P}\rangle=\|A_{\mathcal P}\|^2$. For a repeated row group of size $r\ge2$, each other row meets at most one of its columns. The group's excess is at most $r/|I|$, even for a singleton part. Summing over the groups costs at most $kn$. Each unordered row pair can agree in at most one column, even allowing a different common colour in each column. Thus $\sum b_z(y)^2\le2n^2-n$ in the original table. Removing the remaining occurrences of load above $4K$ costs at most $n^2/(4K)$ in excess. These upper bounds also hold if the discarded excess is negative.
2. **Crosses.** A retained block has distinct rows. Equal columns account for exactly $\sum b(y)^2$ ordered pairs, including the diagonal. Among the remaining ordered pairs, a pair and its reversal contribute at most one occupied cross together. This yields the stated $m/2+2K$ bound. A nonzero block has mass $m$ and squared norm $\sum b(y)^2/m\le4K$. Empty blocks contribute zero. After division by $n^2$, the three losses are at most $1/(16K),1/(4K),1/(8K)$. Their sum $7/(16K)$ is smaller than $h/2$ under the lemma's hypotheses.
3. **Logarithmic potential.** Within a fixed table, the retention rule depends only on the table and $K$. In particular $B$ is fixed throughout the refinement. The bound on its total mass supplies the factor $C$, without a further $\log C$. For $t=(q+\tau)/(p+\tau)$, the gap between $t-1-\log t$ and $(\sqrt t-1)^2$ is $2(\sqrt t-1-\log\sqrt t)\ge0$. The squared sum of the two square roots of the shifted frequencies is at most 8. Summation cancels the affine term on every old part for every colour. This gives the sign and factor 8 in the slope bound, including $p=0$.
4. **Projected weights.** The truncation uses the old frequency. A dropped block has mass less than $\tau|I|$, giving total error at most $C\tau n^2$. On the retained blocks, the original multiplicities and denominators stay fixed under projection. The difference of the two projections has exactly the displayed coordinates of $D$. The bound $\sum_z b_z(y)\le |I|$ holds because every cell carries at most one colour. Weighted Cauchy–Schwarz gives the denominator $p_z$, and $p_z\ge\tau$ gives $1/p_z\le2/(p_z+\tau)$. The squared norm bound is $16n^2\Delta\Psi$. This proves the absolute drift bound with coefficient 4.
5. **Choosing a split.** In a round the old weights, $h$ and $k$ stay fixed. For a product below $h^2/1024$, the two drift terms each cost at most $h/8$. The residual correlation is at least $hn^2/4$, so some colour contributes at least $hn/(4C)$. The binary split makes that colour's old weight constant on the new parts. The sign of $A_{\mathcal Q}-A_{\mathcal Q'}$ in this pairing is correct. Its squared norm gives an energy increase of at least $1/(64C^2 k K^3)$ after normalization. The advertised number of unsuccessful steps would raise the energy by at least two, exceeding its upper bound of one.
6. **Summing rounds.** For $u=h+\Delta h$, the reciprocal change is $\Delta h/(hu)$. If $u\le2h$, the product estimate gives the charge $1/2048$. Otherwise the square term alone gives at least $1/2$. The reciprocal sum is at most $K$ and the other sum is at most $1+C(1+\log(1+8K))$. Their product is at most $CK(2+\log(1+8K))$. This contradicts the strict lower bound on $J^2/2048$. The part count permits all $J$ rounds because $v=256C^2 k K^3$ starts at most at the prescribed seed and obeys $v'\le v2^{v/2}\le 2^v$. The required size is at most $v$ at the start of each round.
7. **Local and global conclusions.** Restricting the table may change the retained cells. The argument restarts with that restricted table, so there is no comparison of potentials for different supports. The two-part projection remains supported on the rectangle. Cauchy–Schwarz gives $h\ge(d/\alpha)(d-\alpha/2)$ for $\alpha>0$, and an empty rectangle satisfies the strict bound directly. An occupied rectangle of the adjacency matrix has four distinct vertex labels since a loop is impossible. Chords place no extra restriction. In $S\times U$, each orientation is counted independently. At $S=U=V$ every edge contributes exactly twice.
8. **Asymptotics.** Rounding real $C\ge1$ up costs at most a factor two. For $x\ge1$, $\lfloor x\rfloor\ge x/2$, and the trivial estimate handles $x<1$. In the nontrivial regime the seed is at most $512L^{10}$, whose iterated logarithm is $o(L)$ uniformly. A threshold of iterated logarithm strictly below $L$ is below $n$, even immediately above a tower boundary. A fixed $K>1/\varepsilon$ allows $C=\lfloor a_\varepsilon L^2\rfloor$ with no logarithmic loss. The second claim therefore has the stated quantifiers and dependence on $\varepsilon$.

## Lean correspondence and replay

I ran the following in the project root using the existing dependency cache.

```bash
cd lean
export ELAN_HOME=/workspace/lean-runtime/elan
export PATH="$ELAN_HOME/bin:$PATH"
export LEAN_NUM_THREADS=2 MATHLIB_CACHE_DIR=/workspace/lean-runtime/cache
bash check.sh
```

Lean 4.37.1 completed the build, all 16 axiom checks and the kernel replay for all 16 local modules. Each checked theorem had precisely `[propext, Classical.choice, Quot.sound]`. The printed audit and replay sections matched `outputs/lean-audit.txt` and `outputs/replay.txt` byte for byte. The audit checks seven results for the new argument and nine earlier results. I checked the definitions and theorem statements in addition to the axiom lists.

| Manuscript claim | Lean declaration in namespace `Rainbow` | Check |
| --- | --- | --- |
| Table and graph, Theorem 1 | `Table.local_color_bound`, `graph_color_bound`, `erdos810_color_upper` | Same strict inequalities, constants, tower seed and order assumptions. The two sides of an array may be independently relabelled into a common finite type. |
| Local estimate, Corollary 2 | `Table.color_log_bound`, `graph_color_log_bound` | The ordered-pair coefficient is $524288 C(2+\log(1+8L^2))/L^2$. The global coefficient is half as large. For $L\ge1$, $1+8L^2\le 9L^2$, so the explicit inequality implies the printed asymptotic estimate. |
| Palette growth | `finite_palette`, `many_colors_squared` | The finite estimate includes the additive $n$ beside $m$. The eventual estimate absorbs this term and quantifies over every palette size, graph and colouring for all sufficiently large orders. |

The implementation takes a few equivalent routes. The array predicate compares one chosen corner against three others for every ordering, supplying all six comparisons. A colouring defined only on edges extends arbitrarily to nonedges for a nonempty palette. The edgeless case also admits a one-colour palette. The Lean proof uses the necessary one-sided consequence of the drift inequality, a weighted arithmetic–geometric mean inequality for the reciprocal sum, and a squared half-mask estimate for the restriction. It chooses $J=\lfloor L/4\rfloor$ to get explicit constants. The manuscript's separate asymptotic argument uses $\lfloor L/2\rfloor$. These differences leave the final claims intact. The audited theorems do not assert a complete answer to problem 810.

## References and constants

I checked the four journal DOIs against Crossref, including year, author list, title, volume and pages or article number. Burr, Erdős, Graham and Sós discuss the four-cycle possibility on p. 273 and the broader bipartite question on p. 278. Sárközy and Selkow, Theorem 4 on p. 150, exclude complete bipartite targets and explicitly mention the unresolved four-cycle case. The Crossref DOI is `10.1002/jgt.20148` despite a discrepancy in the local text extraction. Gyárfás and Sárközy, §2.1 and Theorem 2.2, treat equal-size matching classes in proper B-colourings. For Gyárfás, Sárközy and Wagner I checked the bibliographic record and scope indicated by the title. The perfect-matching calculation in the manuscript follows independently by counting crosses.

The [tracker](https://erdosproblemaday.com/problem/810), the pinned formal statement, the [community database](https://github.com/teorth/erdosproblems/blob/350b210f569a1dfc93ea1ba6a9d1ac02b44eab71/data/problems.yaml) and the 26 December 2026 [Ledger entry](https://erdosledger.com/problems/810) agree on the problem. A direct request to Bloom's page returned HTTP 403. The linked formal file was independently retrieved and compared by SHA-256. These checks cover the cited claims and do not establish priority against all recent literature.

The [first manuscript](../paper/rainbow.tex) states $T_{17CK}(32CK^2)$. To certify the numerical examples in the new text, I bounded $\log x$ by writing $x=2^e v$ with $1\le v<2$. For each logarithm of $w=2$ or $w=v$, put $y=(w-1)/(w+1)$. For the first seven terms of $2\sum_{j\ge0}y^{2j+1}/(2j+1)$, the omitted tail lies between zero and $2y^{15}/(15(1-y^2))$. Rational arithmetic gives the following strict brackets with $C=1$.

| $K$ | Lower and upper bounds on $2048K(2+\log(1+8K))$ | Least admissible $J$ | Earlier height |
| ---: | ---: | ---: | ---: |
| 1 | 8,595 to 8,596 | 93 | 17 |
| 4 | 45,027 to 45,028 | 213 | 68 |
| 1,024 | 23,091,814 to 23,091,815 | 4,806 | 17,408 |

## Independent finite checks

The Python checker below uses integer arithmetic and rational logarithm bounds. Colour zero denotes an empty cell. Restricted growth words identify colourings that differ only by a permutation of the colour names. Rows, columns and graph vertices remain labelled. The table counts include all palette sizes. The last column counts ordered pairs of partitions with the second refining the first, including equality, across all valid tables.

| Side length | Tables examined | Rainbow tables | Rainbow with at most $n$ colours | Refinement tests |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 2 | 2 | 2 | 2 |
| 2 | 52 | 38 | 33 | 114 |
| 3 | 115,975 | 10,601 | 6,193 | 127,212 |

With $K=1$ and $C=\max(1,\lceil m/n\rceil)$ for $m$ used colours, I checked the column second moment, both discard estimates, raw correlation before imposing the size hypothesis, cross count, weight mass, energies, cancellation, logarithmic monotonicity via products, projection formula, projected norm and final Cauchy–Schwarz estimate. Special tables of orders 8, 9 and 16 exercise a column load of five, equality at the truncation threshold, and strictly positive mass below it. An independent binary-support check covers all 33,032 choices of support and rectangle through order three.

For simple graphs I compared all vertex orders around a four-cycle to the entire adjacency-table condition and checked double counting. Of the 877 canonical edge assignments on four labelled vertices, 351 pass and 344 pass with at most four colours. All assignments on one to three vertices pass. These computations check finite identities and boundary cases. The tiny orders cannot test the large tower hypothesis itself.

<details>
<summary>Reproducible finite checker, Python 3.12.14 with assertions enabled</summary>

```python
from itertools import combinations, permutations
from math import lcm, prod
from collections import Counter
from fractions import Fraction as F

def words(m, start=0, prefix=()):
    """Zero denotes empty cells. Start at -1 to generate partitions instead."""
    if len(prefix) == m:
        yield prefix
        return
    for value in range(max(prefix, default=start) + 2):
        yield from words(m, start, prefix + (value,))

def rainbow(T):
    n = len(T)
    for i, j in combinations(range(n), 2):
        for x, y in combinations(range(n), 2):
            box = {T[i][x], T[i][y], T[j][x], T[j][y]}
            if 0 not in box and len(box) != 4:
                return False
    return True

def all_parts(n):
    for w in words(n, -1):
        yield tuple((tuple((x for x in range(n) if w[x] == u)) for u in range(max(w) + 1)))

def finer(P, Q):
    return all((any((set(J) <= set(I) for I in P)) for J in Q))

def avg(A, P, M):
    """Return M times the matrix of row averages."""
    out = [None] * len(A)
    for I in P:
        r = [sum(col) * (M // len(I)) for col in zip(*(A[i] for i in I))]
        for i in I:
            out[i] = r
    return out

def verify(T, pairs, K=1):
    n = len(T)
    rng = range(n)
    M = lcm(2, *range(1, n + 1))
    zmax = max(map(max, T))
    Z = range(1, zmax + 1)
    C = max(1, (zmax + n - 1) // n)
    R = 8 * C * K
    A = [[int(bool(z)) for z in row] for row in T]
    hrow = list(map(Counter, T))
    hcol = list(map(Counter, zip(*T)))
    assert sum((v * v for col in hcol for z, v in col.items() if z)) <= 2 * n * n - n
    E = [(x, y, z) for x in rng for y, z in enumerate(T[x]) if z]
    dup = [(x, y) for x, y, z in E if hrow[x][z] > 1]
    heavy = [(x, y) for x, y, z in E if hrow[x][z] == 1 and hcol[y][z] > 4 * K]
    assert 2 * K * len(heavy) <= n * n
    F = [(x, y, z) for x, y, z in E if hrow[x][z] == 1 and hcol[y][z] <= 4 * K]
    B = [[0] * zmax for x in rng]
    for x, y, z in F:
        B[x][z - 1] = 1
    assert sum(map(sum, B)) == len(F)
    AP = {P: avg(A, P, M) for P in pairs}
    BP = {P: avg(B, P, M) for P in pairs}
    Ex = {P: sum((a * a for row in AP[P] for a in row)) for P in pairs}
    eq = rare = 0
    for P, Qs in pairs.items():
        ap, bp = (AP[P], BP[P])
        assert Ex[P] == M * sum((ap[x][y] for x, y, z in E))
        assert sum((2 * ap[x][y] - M for x, y in dup)) <= 2 * M * len(P) * n
        assert sum((2 * ap[x][y] - M for x, y in heavy)) * 2 * K <= M * n * n
        # W and H are M times W and the retained part W+ of the paper.
        W = [[0] * n for _ in rng]
        H = [[0] * n for _ in rng]
        blocks = []
        for I in P:
            for z in Z:
                Fz = [(x, y) for x, y, c in F if c == z and x in I]
                m = len(Fz)
                if not m:
                    continue
                b = Counter((y for x, y in Fz))
                num = sum((A[x][y] for x, _ in Fz for _, y in Fz))
                b2 = sum((v * v for v in b.values()))
                assert 2 * num <= m * m + b2 and b2 <= 4 * m * K
                keep = R * m >= len(I)
                eq += int(R * m == len(I))
                rare += int(not keep)
                if keep:
                    blocks.append((I, z, m, b))
                for x, _ in Fz:
                    for y, v in b.items():
                        W[x][y] += M // m * v
                        if keep:
                            H[x][y] += M // m * v
        assert sum(map(sum, W)) == M * len(F)
        assert (sum(map(sum, W)) - sum(map(sum, H))) * 8 * K <= M * n * n
        corr = sum(((ap[x][y] - M * A[x][y]) * W[x][y] for x in rng for y in rng))
        assert 4 * K * corr >= 4 * K * Ex[P] - M * M * (2 * K * len(E) + 4 * K * len(P) * n + n * n + 8 * K * K * len(P) * C * n)
        hp = avg(H, P, M)
        for Q in Qs:
            aq, bq = (AP[Q], BP[Q])
            hq = avg(H, Q, M)
            delta = sum(((aq[x][y] - ap[x][y]) ** 2 for x in rng for y in rng))
            assert delta == Ex[Q] - Ex[P]
            # Compare products to avoid numerical evaluations of logarithms.
            rhs = 0
            for I in P:
                for z in range(zmax):
                    p = bp[I[0]][z]
                    q = [bq[x][z] for x in I]
                    assert sum(q) == len(I) * p
                    assert prod((M + R * t for t in q)) <= (M + R * p) ** len(I)
                    if R * p >= M:
                        assert M ** 3 % p == 0
                        rhs += sum(((p - t) ** 2 for t in q)) * (M ** 3 // p)
            # D has scale M squared, rhs has scale M to the fourth.
            D = [[0] * n for _ in rng]
            for I, z, m, b in blocks:
                for x in I:
                    qmp = bq[x][z - 1] - bp[x][z - 1]
                    for y, v in b.items():
                        D[x][y] += qmp * v * (M // m)
            assert all((D[x][y] == hq[x][y] - hp[x][y] for x in rng for y in rng))
            assert sum((a * a for r in D for a in r)) <= rhs
            corrH = sum(((aq[x][y] - ap[x][y]) * H[x][y] for x in rng for y in rng))
            assert (corrH * M) ** 2 <= delta * rhs
    return (len(heavy), eq, rare)


for n in (1, 2, 3):
    parts = list(all_parts(n))
    pairs = {P: [Q for Q in parts if finer(P, Q)] for P in parts}
    total = valid = limited = 0
    for w in words(n * n):
        total += 1
        T = [w[i:i + n] for i in range(0, n * n, n)]
        if rainbow(T):
            valid += 1
            limited += max(w) <= n
            verify(T, pairs)
    print('tables', n, total, valid, limited, valid * sum(map(len, pairs.values())), flush=True)

for n in (8, 9, 16):
    T = [[0] * n for _ in range(n)]
    for i in range(5):
        T[i][0] = 1
    T[5][0] = 2
    T[6][2] = T[7][2] = 3
    T[0][3] = T[0][4] = 4
    for i in range(8, n):
        T[i][i] = 5
    assert rainbow(T)
    P = (tuple(range(n)),)
    Q = tuple(((i,) for i in range(n)))
    print('boundaries', n, verify(T, {P: [Q], Q: []}), flush=True)

for n in range(1, 5):
    total = valid = limited = 0
    E = list(combinations(range(n), 2))
    for w in words(len(E)):
        total += 1
        T = [[0] * n for _ in range(n)]
        for (i, j), z in zip(E, w):
            T[i][j] = T[j][i] = z
        ok = True
        for a, b, c, d in permutations(range(n), 4):
            cs = {T[a][b], T[b][c], T[c][d], T[d][a]}
            if 0 not in cs and len(cs) < 4:
                ok = False
        assert ok == rainbow(T)
        assert sum((v > 0 for row in T for v in row)) == 2 * sum((v > 0 for v in w))
        valid += ok
        limited += ok and max(w, default=0) <= n
    print('graphs', n, total, valid, limited, flush=True)

for n in range(1, 4):
    masks = range(2 ** n)
    orders = range(n)
    num = 0
    for A in range(2 ** (n * n)):
        for S in masks:
            for U in masks:
                s, u = (S.bit_count(), U.bit_count())
                loads = [sum(((A >> (x * n + y)) & 1 for x in orders if S >> x & 1)) for y in orders if U >> y & 1]
                e = sum(loads)
                if s * u > 0:
                    assert u * sum((t * t for t in loads)) >= e * e
                else:
                    assert e == 0
                num += 1
    print('rectangles', n, num)


def b(y):
    lo = 2 * sum((y ** (2 * j + 1) / (2 * j + 1) for j in range(7)))
    return (lo, lo + 2 * y ** 15 / (15 * (1 - y * y)))

for k, j in [(1024, 4806), (4, 213), (1, 93)]:
    x = 1 + 8 * k
    e = x.bit_length() - 1
    q = 1 << e
    lo, hi = [2048 * k * (2 + e * d + f) for d, f in zip(b(F(1, 3)), b(F(x - q, x + q)))]
    assert (j - 1) ** 2 < lo <= hi < j * j
    print('height', k, j, lo // 1, -(-hi // 1))
```

</details>

## SHA-256 manifest

Paths are relative to the project root. The source cache is local. The Lean manifest includes the full local replay dependency set.

```text
76291f73bb9da030451859c460297223517273d5e46c6a22b0f906f2fc820390  review/versions/two-potentials-input.tex
38ac921d4659fdaa10b17d75c8002fc2102b7da37fc61935b8afef33cecd09c2  paper/two-potentials.tex
3d5c581f52efe4d3300e9468b9e412147b8b79d4076bbc2324194ca158cae8d8  paper/rainbow.tex
969b43ae50f4c854acb7a8e5fbfadf96e1ef7b771e31e80e43d3fda797b1ae7b  lean/check.sh
5c2a745090ddafd0bd2bd1e89a08a868fe185fed2489b248848611a576dd3ac0  lean/Audit.lean
f8ac89a81197191831342f9a864609b0deae49e7bffe6d4fcf4e8cf8c106e2bf  lean/Rainbow.lean
2c9679a203e5e55aa7ffd294561b5e73b561fac6e87c4e608b5a352ec83028bb  lean/lakefile.toml
594cc3ad2eedf283172021b4e0ca9f6c684ae453390a534fc5d72b6f404f110b  lean/lake-manifest.json
8fb7c58358b1b6d48fcc33c9b1346e0b3e1e0fca517e1e3c0f8d36860b75c205  lean/lean-toolchain
3efcf67eb4e12ff620496805113581ef46dc7f966c6555508c35235a227dd2df  lean/Rainbow/Block.lean
04a3a564c2b364d9afbf5f8229c6c0f387cf4f3f7514c95dfecf5b1ffa9b4174  lean/Rainbow/Classes.lean
89507d3b28e155f4ea949116802397c12224fedc52d8aa5420403b2bf8877b18  lean/Rainbow/ColorDrift.lean
3f94e7f6bb3beeb9723b3ce596e097345b97e2d58b2acb2881b45cfea3d94d3b  lean/Rainbow/ColorRounds.lean
e7d149989a4d113aeb743d3d560e339abde9e3de1909649e6936f23a257b80c4  lean/Rainbow/ColorStar.lean
96a5effc6e9bca149e5258598be70648877fa1a23de3f305a52fde6f5faf4879  lean/Rainbow/ColorTower.lean
c683a541d6006a259fd66cf29a2ff27f13ca3774a0e3d08e51b1006832f0ec49  lean/Rainbow/Energy.lean
a6d39d8e46e864a88cf9966d02d01bc566472e814fb30cb22dcd88270f0896ec  lean/Rainbow/Graph.lean
90ba8277455831c087c1ac831fc28f79e4f9dbe36cd7d527b56c1606dff16465  lean/Rainbow/LogStar.lean
6508070451e3f9a6e9c2cd4ec9ab9cdb5d704c1ab93a050249c2e3008f8df2aa  lean/Rainbow/Means.lean
a1bffd527301d344840b615fff95190b7cd583b9b339165060e58b97f4e911ba  lean/Rainbow/Potential.lean
919ea9652d90ad2bd9281267d2846dec9f99add83b1b673f7c956d2730f9ae77  lean/Rainbow/Rectangle.lean
9b7d1e90937c8f6d3e31fcd83287756662a510dfc5cdf0fe46de0ec21d582b50  lean/Rainbow/Table.lean
641889aff8f5c9d2230f733651065d55a3d58a3bb3917fd511110148b8ff2043  lean/Rainbow/Tower.lean
54c88d0f4940687d3918c22d5aceeeca0a8ad7d9b4401c8568bcd3801f828862  lean/Rainbow/Weights.lean
43920d90253dc38f917b9a368f02af864521b5e0f81289e0b3227b5efec6503e  outputs/lean-audit.txt
71cfba4771a17d2604869e690f674fc368bffbba84d18bb770617817a3145df6  outputs/replay.txt
68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f  sources/ErdosProblems/810.lean
42c6784760e3dcff2eaf781d4a7d4443781bc6aa0f01b9705706a7d236520ca3  sources/810.html
032d426d59060ffac254e1dd8baaed7b789ae336561cabf718422f2a9a28c714  sources/problems.yaml
ff48e507cd7fcbce611b5879a189e2888b4d5d78ede1cd0761f7fad7084ea692  sources/ledger810.json
cfee0967c4d6e0a85da3925683ce6c28bc15b7b6e05dc92de49c76aabe622f62  sources/BEGS89.txt
c41f0bde2b5b51e6f011a507384e32167f89f57e92f67fdd50c14abf70f9ac37  sources/SS2006.txt
658a7ad7dd1d59ae4aee7aa89a6c8ea431c444cf1251b0e877ef02567bd09046  sources/GS23.txt
a8f9fdec48a59126d71f4676828235066f991db989e2310831a2f6dcd8d13325  sources/GSWcross.json
```
