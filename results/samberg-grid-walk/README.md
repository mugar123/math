# The longest grid walk with isolated revisits

**Field:** Enumerative combinatorics · **Result:** Resolved · **Verification:** ✅ Full Lean verification

The maximum length of a grid walk with isolated revisits is determined in every positive dimension and side length, refuting both later predictions in OEIS A387494.

## Artifacts

- [Research paper (PDF)](paper/grid-walk.pdf) · [LaTeX source](paper/grid-walk.tex)
- [Lean source](../../lean/Conjectures/Samberg/)
- [Interactive walk viewer](walk.html)
- [Reproducible checks](check.py)
- [Review and verification](verification/review.md) · [Sources and prior work](verification/sources.md)

## Statement and result

Start at a corner of a grid with `n` vertices in each of `k` directions. Each step changes one coordinate by one unit. Every return to a visited vertex must immediately lead to a first visit, so a walk cannot end with a return. The start counts as visited at time zero.

For every positive side length and dimension, the maximum number of steps is

```math
T(n,k)=2n^k-2-k(n-1).
```

This refutes both formulas in Ben Samberg’s [OEIS A387494, revision 68](https://oeis.org/history/view?seq=A387494&v=68) and agrees with all 15 tabulated values. In dimension three it proves his [earlier conjecture](https://oeis.org/history/view?seq=A387494&v=41). For every side length at least four, the later three-dimensional prediction falls short by one.

| Side | Dimension | Predicted | Maximum | Complete walks |
| ---: | ---: | ---: | ---: | --- |
| 2 | 5 | 56 | **57** | [By layers](walks/binary.txt) · [Alternate](walks/alternate.txt) |
| 4 | 3 | 116 | **117** | [By layers](walks/cube.txt) |

**[Explore the walks](walk.html)** by saving the HTML file and opening it locally. Each word in a text file encodes one vertex, including the initial corner. The paper lists just the first visits and explains how to reconstruct every step.

## Why the formula holds

There are one or two steps between successive discoveries. The first visits to consecutive distances from the starting corner are separated by an odd number of steps. Each such interval therefore costs at least one of the possible two-step gaps. A walk that stops short of the far corner misses at least one vertex for each distance it saves. This gives the upper bound even without assuming full coverage.

To attain the bound, group the vertices by coordinate sum. A reflected ordering makes consecutive vertices of the same layer differ by the transfer of one unit. Their coordinatewise minimum is an old neighbor of both. Inserting that neighbor uses two steps for each new vertex within a layer. The endpoint induction in Lemma 3 of the paper lets us join consecutive layers in just one step.

## Verification and credits

[Grid.lean](../../lean/Conjectures/Samberg/Grid.lean) proves attainment, the upper bound and both refutations. [Raw.lean](../../lean/Conjectures/Samberg/Raw.lean) proves that a chronological step checker accepts exactly the same lengths, and verifies all three examples. The [independent Python check](check.py) also compares the paper, Lean, viewer and text files. From the repository root run

```bash
python3 -I -B results/samberg-grid-walk/check.py
```

Samberg posed the problem. Andrew Howroyd supplied values for two grids. OpenAI Codex agents carried out the mathematical research, formalization, writing and separate reviews for Nicolás Muñoz García’s mathematics project. The [review record](verification/review.md) distinguishes the mathematical and formal checks. [Tracking issue](https://github.com/mugar123/math/issues/3).
