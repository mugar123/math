# The maximum number of induced paws

**Field:** Extremal graph theory · **Result:** Resolved · **Verification:** 🟢 Partial Lean verification + computer-assisted proof

An exact answer to OEIS A352667: the maximum number of induced paws and every extremal graph are determined for each finite order.

## Artifacts

- [Research paper (PDF)](paper/paw.pdf) · [LaTeX source](paper/paw.tex)
- [Lean source](../../lean/Conjectures/Paw/)
- [Reproducible checks](certificates/)
- [Review and verification](verification/review.md) · [Sources and prior work](verification/sources.md)

## Statement and result

A paw is a triangle with one pendant edge. Count each four-vertex subset once. This resolves the prediction of Pontus von Brömssen in [OEIS A352667, revision 22](https://oeis.org/history/view?seq=A352667&v=22), including every conjectural value and example through 50.

## Theorem

Above ten vertices, every maximizing graph is the complement of two disjoint complete bipartite graphs of orders $`s\le t`$, each split as evenly as possible. The maximum is

```math
tB(s)+sB(t),\qquad B(u)=\frac{u-2}{2}\left\lfloor\frac{u^2}{4}\right\rfloor.
```

The following rules give **all** the optimal orders.

- For $`n=2h+1`$, let $`k=\lfloor\sqrt{h+1}\rfloor`$. Use $`(s,t)=(h-j,h+j+1)`$ with $`j=k`$. Also use $`j=k-1`$ exactly when $`k^2\ge h`$.
- For $`n=2h`$, use $`(s,t)=(h-x,h+x)`$ where $x$ ranges over the integers of parity $h$ nearest to $`\sqrt{h-1}`$.

There are exactly two optimal isomorphism classes when

```math
n\in\{2k^2-1,2k^2+1,2k^2+2\},\qquad k\ge3\text{ an integer}.
```

There is one at every other order above ten. For example, at 17 vertices the pairs of orders 5 and 12, and 6 and 11, both give 1,008 paws. For orders 1 through 10 the maxima are 0, 0, 0, 1, 4, 9, 18, 36, 60 and 97. The [small-order check](small.py) recovers the full optimizer lists from order 4 through 12.

## Proof and verification

In the complement the desired four vertices form a path on three vertices and an isolate. Integer optimization gives an explicit lower bound. A certificate conditioned on one fixed triangle puts every complement containing a triangle strictly below that bound. For a triangle-free complement, a count over induced matchings compares the optimum with a balanced construction at each edge. The equality conditions force the two components.

This is a complete computer-assisted proof with partial Lean verification. [Paw.family_iff](../../lean/Conjectures/Paw/PawTuples.lean) checks the unbounded integer criterion for multiple maximizing tuples. The graph interpretation, reduction to those tuples and exact rational inequalities are outside Lean.

## Reproduction

From the repository root with Python 3.10 or newer, run both independent verifiers and the table check. No external Python package or optimizer is required.

```bash
python3 -I -B results/paw-inducibility/certificates/check.py
python3 -I -B results/paw-inducibility/certificates/verify.py
python3 -I -B results/paw-inducibility/table.py
```

The first two commands check the same 36 matrices and 4,128 residual entries by different methods. The third checks arbitrary hosts through order 12 and all choices of part sizes through 50 against [the source](https://oeis.org/A352667). Follow [the shared setup](../../docs/setup.md) and run `bash scripts/verify_lean.sh` for the formal proofs. Compile `paw.tex` with pdfLaTeX three times from [paper](paper/).

The mathematics project is directed by Nicolás Muñoz García. OpenAI Codex carried out the proof search, mathematical arguments, exact computation, formalization, independent agent reviews and drafting.
