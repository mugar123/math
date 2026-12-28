# Formal verification

Lean 4.37.1 and Mathlib v4.37.1 are pinned in this folder. Install [Elan](https://lean-lang.org/install/) and run the following from the directory containing this file.

```sh
lake exe cache get
bash check.sh
```

The script builds the source, runs [Audit.lean](Audit.lean) and replays declarations with Lean's own kernel. The [audit output](../outputs/lean-audit.txt) includes definitions, the exact statements and their axiom dependencies. The [replay log](../outputs/replay.txt) lists the modules. The kernel replay checks the compiled declarations against their imports. It uses the same Lean kernel. No external prover is required. The sixteen audited theorems use only `propext`, `Classical.choice` and `Quot.sound`.

## Two potentials for graphs with rainbow four-cycles

The [revised article](../paper/two-potentials.pdf) improves the quantitative error at the same limiting density. Write $L=\log^* n$ and $D(K)=51200K(2+\log(1+8K))$.

| Claim | Lean declaration in namespace `Rainbow` |
| --- | --- |
| Theorem 1 for the bipartite case | [Table.local_color_bound](Rainbow/ColorTower.lean) |
| Theorem 1 for simple graphs | [graph_color_bound](Rainbow/ColorTower.lean) |
| Finite special case with $n$ colours | [erdos810_color_upper](Rainbow/ColorTower.lean) |
| Corollary 2 for a table, with explicit constants | [Table.color_log_bound](Rainbow/ColorStar.lean) |
| Corollary 2 for a graph, with explicit constants | [graph_color_log_bound](Rainbow/ColorStar.lean) |
| $nL^2\le D(K)(m+n)$ with $m$ colours and at least $(1/4+1/K)n^2$ edges | [finite_palette](Rainbow/ColorStar.lean) |
| At least $c_\varepsilon nL^2$ colours for a fixed excess $\varepsilon>0$ and all large $n$ | [many_colors_squared](Rainbow/ColorStar.lean) |

The two arguments share the estimates for one colour in one part of a partition. [Potential](Rainbow/Potential.lean) measures the frequencies of retained colours. [ColorDrift](Rainbow/ColorDrift.lean) bounds the pairing with a change of row averages, separating the blocks below the frequency threshold. [ColorRounds](Rainbow/ColorRounds.lean) forces the product bound and estimates the change in the reciprocal gap. [ColorTower](Rainbow/ColorTower.lean) sums the inequalities and tracks the number of row classes. [ColorStar](Rainbow/ColorStar.lean) uses $J=\lfloor L/4\rfloor$ when the bound is nontrivial. Its rounding choices give explicit constants in the asymptotic statements.

## A local density bound for graphs with rainbow four-cycles

The [original article](../paper/rainbow.pdf) and its estimates remain available.

| Claim | Lean declaration in namespace `Rainbow` |
| --- | --- |
| Theorem 1 for the bipartite case | [Table.local_bound](Rainbow/Rectangle.lean) |
| Theorem 1 for simple graphs | [graph_bound](Rainbow/Graph.lean) |
| Finite special case of the problem with n colours | [erdos810_upper](Rainbow/Graph.lean) |
| Local log-star bound for a table | [Table.log_bound](Rainbow/LogStar.lean) |
| Local and global log-star bounds for a graph | [graph_log_bound](Rainbow/LogStar.lean) |
| At least $(\varepsilon/84)n\log^* n$ colours above density $1/4+\varepsilon$ for large n | [many_colors](Rainbow/LogStar.lean) |
| Classes of $cn$ cells each | [Table.equal_classes](Rainbow/Classes.lean) |
| Difference of the two limiting coefficients | [coefficient_difference](Rainbow/Classes.lean) |
| Any witness density for problem 810 is at most $1/4$ | [erdos810_density](Rainbow/LogStar.lean) |

`RainbowC4` expands the symmetric edge-colour and all-four-distinct requirements of the [reference formulation](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean). The colouring is a total function. Its values on nonedges are immaterial. The theorem `erdos810_density` takes the eventual existence clause as a hypothesis. The conclusion $\varepsilon\le 1/4$ permits strictly positive values. Whether any such value exists is open.

## Proof map for the original article

1. [Means](Rainbow/Means.lean) proves orthogonality and the increment identity by finite summation. Labels can have empty fibres. This keeps the size bound valid when a split is trivial.
2. [Table](Rainbow/Table.lean) bounds the losses from repeated colours. A table uses a common label type for rows and columns. Label the two parts independently by the same set. There is no diagonal restriction for a table.
3. [Block](Rainbow/Block.lean) counts crossed pairs and proves the single-block estimates. [Weights](Rainbow/Weights.lean) adds the blocks and proves the correlation estimate of Lemma 3.
4. [Energy](Rainbow/Energy.lean) proves Lemma 4 by successive binary splits. [Tower](Rainbow/Tower.lean) bounds the number of stages by tracking the reciprocal of the gap.
5. [Rectangle](Rainbow/Rectangle.lean) tests the projection on half the rectangle indicator. Expanding its squared distance to the projection gives $n^2 h\ge e(S,U)/2-|S||U|/4$, including empty rectangles. This is a short alternative to the Cauchy–Schwarz step in the paper. [Graph](Rainbow/Graph.lean) maps a cycle to a full rectangle and uses the degree-sum identity.
6. [LogStar](Rainbow/LogStar.lean) defines $\log^* n$ as the least $j$ with $n\le T_j(1)$. For integral $C$ it uses $K=\lfloor(\log^*n-1)/(21C)\rfloor$ when $\log^*n>21C$. This gives the absolute constant 168 in the ordered-pair error after rounding real $C$ up. [Classes](Rainbow/Classes.lean) proves the finite equal-size estimate with error $168/(c^2\log^*n)$. The formal comparison checks the algebra. The historical theorem and bibliographic claims are cited in the paper.
