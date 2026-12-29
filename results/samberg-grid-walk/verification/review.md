# Independent checks of Samberg’s grid walk

[Paper](../paper/grid-walk.pdf) · [Sources](sources.md) · [Tracking issue](https://github.com/mugar123/math/issues/3)

## Mathematical review on 29 December 2026 UTC

Three parallel Codex solvers were asked for a proof or a verifiable counterexample and, if possible, a sharp replacement theorem. Their approaches included a direct search, bounds via a height invariant and a recursive ordering by layers. They obtained the same maximum. Separate Codex agents then conducted these reviews.

| Review | Main challenge | Outcome |
| --- | --- | --- |
| Mathematical proof | Can an early stop save more steps than the lost discoveries cost? Are the layer joins valid even at the boundary? | Accepted the nonnegative decomposition in Lemma 2 and the simultaneous endpoint induction, including singleton layers. |
| Source and examples | Does returning to the same vertex repeatedly violate the rule? Is an old final vertex allowed? | Confirmed the source permits repeated returns followed by discoveries and requires a discovery after every return. Replayed the certificates independently. |
| Grid model | Does the formula presume full coverage or a fixed terminal vertex? | Checked the unrestricted bound, explicit attaining construction and both counterexamples. |
| Chronological model | Does the checker remember a pending discovery and read the walk in the right direction? | Checked both directions of the equivalence and the three literal inputs, including the implicit initial corner. |
| Publication manuscript | Are the statement, source revisions, proof and formal scope consistent? | Accepted. Regenerated the two printed tables, compared the Lean inputs, checked all 15 tabulated values and tested the endpoint conditions on 52 small grids. |

The reviewers reported no unresolved gap. The tests on small instances supplement the proof. A separate [prior-work search](sources.md) addressed attribution and possible previous resolutions.

## Formal scope

[Grid.lean](../../../lean/Conjectures/Samberg/Grid.lean) models a direct discovery or a discovery through an old neighbor. It counts every edge. Its invariant bounds the heights of all discovered vertices by the number of direct discoveries. This gives another proof of the bound in the paper. A recursive family of paths supplies both endpoints of each layer and their behavior as the height changes.

- `Samberg.exact_max` gives both attainment and the upper bound. The parameter `b` is the side length minus one. Positive dimensions are included. The statement even allows dimension zero.
- `Samberg.refutation` and `Samberg.three_refutation` refute the two revision 68 formulas.
- In [Raw.lean](../../../lean/Conjectures/Samberg/Raw.lean), `Samberg.Raw.correspondence` proves equality of attainable lengths between the two models. The input list consists of positions **after** the initial corner. The checker validates coordinate bounds, adjacency, first appearances and any discovery owed at the end. `Samberg.Raw.raw_max` transfers the exact optimum to this model.
- `Samberg.Raw.binaryFiveLegal`, `Samberg.Raw.sideFourLegal` and `Samberg.Raw.alternateLegal` check the three literal examples by kernel reduction.

The paper proves separately that every maximizing walk visits every vertex. Its classification of when the earlier formulas agree with the answer is also a written consequence. The interpretation of the original wording, including the choice of a corner by coordinate reflection, was checked by the reviewers.

## Reproduction

Run from the repository root using the [project setup](../../../docs/setup.md).

```bash
python3 -I -B results/samberg-grid-walk/check.py
scripts/compute.sh cache
scripts/compute.sh lean
```

The local [Python check](../check.py) passed. It compares all vertex lists with the Lean literals and the offline viewer, expands both tables in the TeX source and tests legal and illegal controls. Squared distance one checks each individual move. First occurrence indices check the revisit rule.

| Walk | Edges | Discoveries | Revisits | One-edge gaps |
| --- | ---: | ---: | ---: | ---: |
| [Binary](../walks/binary.txt) | 57 | 32 | 26 | 5 |
| [Cube](../walks/cube.txt) | 117 | 64 | 54 | 9 |
| [Alternate](../walks/alternate.txt) | 57 | 32 | 26 | 5 |

The local Lean 4.35.0 build and [axiom audit](../../../lean/ProofAudit.lean) passed. At initial publication the project had 176 audited theorems and 124 other declarations. Only `propext`, `Classical.choice` and `Quot.sound` were allowed. The pinned kernel replay passed for both Samberg modules and the installation test. A standalone check under Lean 4.37.1 also passed with Lean4Lean and Nanoda before the module import was qualified for this repository.

Hosted verification of [the reviewed files](https://github.com/mugar123/math/commit/a5ddabf18c8a7ff436445c8a7ec16d6f11bdddc8) passed in [Lean verification](https://github.com/mugar123/math/actions/runs/52420116714), [Reproducible checks](https://github.com/mugar123/math/actions/runs/52420116657) and [Documentation and catalogue](https://github.com/mugar123/math/actions/runs/52420116644). The hashes below identify the mathematical files independently of subsequent documentation updates. The tracking issue records the final publication.

Build the paper with pdfLaTeX, Latin Modern and the standard AMS and microtype packages. PDF metadata can vary with the build environment.

```bash
cd results/samberg-grid-walk/paper
pdflatex -halt-on-error grid-walk.tex
pdflatex -halt-on-error grid-walk.tex
```

## SHA-256 of the reviewed files

Paths are relative to the repository root.

```text
e3506e15cfb9a2e6ac920ddaf784e9e653af743dc3fb3c8f1b5c3b5958037303  lean/Conjectures/Samberg/Grid.lean
e11bb16db5a6161b9d5962125727edaa13a7d76c51d4dd4c4eccbbfd03b00ee1  lean/Conjectures/Samberg/Raw.lean
9fd24df0946db0a18fd8f07afb2fd68ba157c5c4d696600b7f109e9154c480b0  results/samberg-grid-walk/paper/grid-walk.tex
4bf1a87f7c2448ef7535c8fa74da313332b965490f2a95057af356b3b634800f  results/samberg-grid-walk/paper/grid-walk.pdf
cba0cb44e5d197273f80857ce39a3d282cac7933d619d15ad80caa00156902f5  results/samberg-grid-walk/check.py
db7e4d7211f9ee51e08ce3caa99be7354da6fa2ba93c695bcb640dc8293ebfca  results/samberg-grid-walk/walk.html
17500713dd6c0455d19f77692848892d62f4026751417b9fe98fffc441d9a92d  results/samberg-grid-walk/walks/alternate.txt
e86d87c4b20243f1ad6ec46f1e5ccccefa3079fe4d7e2065c3f4a00f0f77935c  results/samberg-grid-walk/walks/binary.txt
f2ea29b1ddefee60dbc66056d1b2c47682bec3ad282a490590d1ba8e6895b414  results/samberg-grid-walk/walks/cube.txt
```
