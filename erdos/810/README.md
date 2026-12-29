# Erdős problem 810 · Rainbow four-cycles

**Field:** Extremal graph theory · **Status:** Open · **Lean:** Partial verification

**Partial result.** A simple graph on $n$ vertices with at most $Cn$ colours, all of whose four-cycles are rainbow, has at most $(1/4+o(1))n^2$ edges for any fixed $C\ge1$. The argument also bounds the number of ordered adjacent pairs between every two vertex sets. It allows colours to repeat at a vertex.

[Revised article (PDF)](paper/two-potentials.pdf) · [LaTeX](paper/two-potentials.tex) · [Lean 4 verification](lean/README.md) · [Review](review/two-potentials.md) · [Research log](RESEARCH.md)

[Original paper (PDF)](paper/rainbow.pdf) · [Original LaTeX](paper/rainbow.tex) · [First review and responses](review/responses.md)

**Nicolás Muñoz García** initiated and directed this project. OpenAI Codex (GPT-6) developed the mathematical argument, wrote the paper and implemented the experiments and Lean proofs. Separate Codex agents reviewed the manuscripts. Human peer review and independent assessment of priority are still needed.

## Question and result

[Problem 810](https://erdosproblemaday.com/problem/810) asks whether some constant $\varepsilon>0$ works for **every** sufficiently large order $n$. The requirement is a simple graph with at least $\varepsilon n^2$ edges, a palette of at most $n$ colours and four distinct edge colours on each four-cycle, including cycles with chords. See the [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean).

Let $e(S,U)$ count ordered adjacent pairs in $S\times U$. Write $`L=\log^* n`$ in base two for $n\ge2$. The two estimates proved in Lean give

```math
e(S,U)\le \frac{|S||U|}{2}+C n^2\min\left(\frac{168}{L},\frac{524288(2+\log(1+8L^2))}{L^2}\right).
```

The second estimate is asymptotically stronger. If the number of edges is at least $(1/4+\varepsilon)n^2$ for fixed $\varepsilon>0$, then at least $c_\varepsilon nL^2$ colours are necessary for all sufficiently large $n$. This uses the finite version of the theorem with the excess fixed before choosing the palette.

Two subsequent notes on [clipping](notes/clipped-frequencies.md) and [variational optimization](notes/variational-bound.md) improve the rates above the same density threshold. The latter gives an error of order $\exp(-cL)$ even for $n\exp(cL)$ colours, with an absolute constant $c>0$. The article and the Lean development cover the earlier estimates.

Taking both sets to be the entire vertex set counts each edge twice. For problem 810 this forces $\varepsilon\le1/4$. **The existence of a positive $\varepsilon$ remains open.**

In a balanced bipartite graph, take $n$ to be the size of one part. If each of $t$ colours occurs on $cn$ edges with $0<c\le1$, the theorem gives

```math
\frac{t}{n}\le \frac{1}{2c}+\frac{168}{c^2\log^*n}.
```

For $2/3<c<1$ the first term improves the limiting coefficient obtained from [Gyárfás and Sárközy, Theorem 2.2](https://doi.org/10.1556/012.2023.01539) by $(1-c)/(2c)$. The original paper explains the comparison and its range.

## Research developments

The [research developments](DEVELOPMENTS.md) collect the detailed partial theorems, constructions, obstructions and independent reviews, including the later variational estimates. They do not resolve the positive-density question.

## Reproduction

Run these commands from this problem directory. The mathematical proof is independent of the experiments.

| Task | Command | Requirements |
| --- | --- | --- |
| Compile and replay formal proofs | `cd lean && lake exe cache get && bash check.sh` | [Elan](https://lean-lang.org/install/) |
| Check the integer counts and examples | `bash experiments/reproduce.sh` | Python 3 and NumPy |
| Run just the referee's exhaustive check | `python3 -B review/referee-1-check.py` | Python 3 with assertions enabled |
| Reproduce the checks for the additional notes | `bash experiments/reproduce-notes.sh` | Python 3 and NumPy |
| Check the block identities independently | `python3 -B review/blocks-check.py` | Python 3 with assertions enabled |
| Check the octahedron and trace counts independently | `python3 -B review/octahedra-check.py` | Python 3 with assertions enabled |
| Check the unequal sizes and weights independently | `python3 -B review/unbalanced-check.py` | Python 3 with assertions enabled |
| Check the swap lists and palette estimates independently | `python3 -B review/swap-lists-check.py` | Python 3 with assertions enabled |
| Check the box norms and defect examples independently | `python3 -B review/box-check.py` | Python 3 with assertions enabled |
| Check tournament cycles and induced matchings independently | `python3 -B review/cycles-check.py` | Python 3 with assertions enabled |
| Check the uniform tournament bound independently | `python3 -B review/gap-check.py` | Python 3 with assertions enabled |
| Check product crossings and the theta certificates independently | `OPENBLAS_NUM_THREADS=1 python3 -B review/product-check.py` | Python 3 and NumPy |
| Check the cube and information arguments independently | `python3 -B review/entropy-check.py` | Python 3 with assertions enabled |
| Check the marked permutation constructions independently | `python3 -B review/marked-check.py` | Python 3 with assertions enabled |
| Check the bilinear and moment calculations independently | `python3 -B review/bilinear-check.py` | Python 3 with assertions enabled |
| Check the bounds on the number of rows independently | `OPENBLAS_NUM_THREADS=1 python3 -B review/defect-check.py` | Python 3 with assertions enabled |
| Check the simple group estimates independently | `OPENBLAS_NUM_THREADS=1 python3 -B review/simple-check.py` | Python 3 with assertions enabled |
| Check rectangle selection and colour collisions independently | `python3 -B review/turns-check.py` | Python 3 with assertions enabled |
| Check the five-letter argument independently | `python3 -B review/five-check.py` | Python 3 with assertions enabled |
| Check the finite-field arguments independently | `python3 -B review/linear-check.py` | Python 3 with assertions enabled |
| Check the coverage and pair bounds independently | `python3 -B review/layers-check.py` | Python 3 with assertions enabled |
| Check the arguments for definable rows independently | `python3 -B review/fields-check.py` | Python 3 with assertions enabled |
| Check the simultaneous swaps independently | `python3 -B review/two-swaps-check.py` | Python 3 with assertions enabled |
| Check the group recurrence and tournament patterns independently | `python3 -B review/tiles-check.py` | Python 3 with assertions enabled |
| Check the projective and affine identities independently | `python3 -B review/projective-swaps-check.py` | Python 3 with assertions enabled |
| Check the modes, ranks and recolourings independently | `python3 -B review/modes-check.py` | Python 3 with assertions enabled |
| Check the finite and metric returns independently | `python3 -B review/returns-check.py` | Python 3 with assertions enabled |
| Check additive ranks and finite projections | `python3 -B experiments/affine_limits.py` | Python 3.10+ with assertions enabled |
| Check conditional return independently | `python3 -B review/conditional-check.py` | Python 3.10+ with assertions enabled |
| Check the joint translation law and circle characters | `python3 -B experiments/affine_extensions.py` | Python 3 with assertions enabled |
| Check rotations and reflections independently | `python3 -B review/rotations-check.py` | Python 3 with assertions enabled |
| Check the tetrahedra and torus identities | `python3 -B experiments/affine_high.py` | Python 3 with assertions enabled |
| Check the finite field line argument independently | `python3 -B review/lines-check.py` | Python 3 with assertions enabled |
| Check the signed equations and polynomial phases independently | `python3 -B review/signs-check.py` | Python 3.10+ with assertions enabled |
| Check projective maps and twists | `python3 -B experiments/projective_extensions.py` | Python 3 with assertions enabled |
| Check the projective argument over extensions independently | `python3 -B review/extensions-check.py` | Python 3.10+ with assertions enabled |
| Check the reading and entropy bounds independently | `python3 -B review/readings-check.py` | Python 3.10+ with assertions enabled |
| Check the dispersion and list estimates independently | `python3 -B review/dispersion-check.py` | Python 3.10+ with assertions enabled |
| Check the ternary identities | `python3 -B experiments/ternary_words.py` | Python 3 with assertions enabled |
| Check the argument for ternary words independently | `python3 -B review/ternary-check.py` | Python 3.10+ with assertions enabled |
| Compare the explicit thresholds | `python3 -B experiments/color_potential.py` | Python 3 with assertions enabled |
| Check the two-potential inequality independently | `python3 -B review/potential-check.py` | Python 3.10+ with assertions enabled |
| Check the window estimates independently | `python3 -B review/windows-check.py` | Python 3.10+ with assertions enabled |
| Check frequency clipping and the convexity bounds | `python3 -B experiments/clipped_frequencies.py` | Python 3 with assertions enabled |
| Check the two complementary rectangles in small blocks | `python3 -B team/810/construccion/verifica_rectangulos.py` | Python 3 with assertions enabled |
| Check the clipping and block arguments independently | `python3 -B review/clipping-check.py` | Python 3.10+ with assertions enabled |
| Run numerical checks on the optimizer | `python3 -B experiments/variational_bound.py` | Python 3 with assertions enabled |
| Check the variational bound independently | `python3 -B review/variational-check.py` | Python 3.10+ with assertions enabled |
| Check the energy estimates independently | `python3 -B review/energy-check.py` | Python 3 with assertions enabled |
| Repeat the optional numerical theta search | `OPENBLAS_NUM_THREADS=1 python3 -B experiments/permutation_theta.py {2..12}` | Bash, NumPy, SciPy and Clarabel 0.11.1 |
| Typeset the revised article | `python3 paper/build.py` | latexmk, pdfLaTeX with Latin Modern, reportlab and pypdf |
| Typeset the original paper | `python3 paper/build.py rainbow` | latexmk, pdfLaTeX with Latin Modern, reportlab and pypdf |

The experiments were run with Python 3.12 and NumPy 2.3.5. The PDFs use ReportLab 4.4.9 and pypdf 6.21.4 for running headers and footers. The source also compiles directly with pdfLaTeX. The [exact output](outputs/referee-1.txt) covers 115,975 small tables up to colour renaming, 53,005 tests of legal tables with row partitions, multiplicity boundary cases and 33,867 labelled simple graphs. Floating-point eigenvalues in [crosses.txt](outputs/crosses.txt) are exploratory.

The [numerical theta search](outputs/permutation-theta.txt) suggested the certificate. The proof does not depend on its output or the accuracy of the solver. This exploratory search falls outside the ninth review.

## Research materials

- [Research log](RESEARCH.md) and [team assignments](AGENTS.md) record the search in Spanish. [Source instructions](sources/README.md) give the pinned catalogue revisions. Third-party paper caches and build dependencies are omitted.
- [Team notes](team/810/PLAN.md) and [operator experiments](notes/operator.md) record approaches to the full problem. They include preliminary claims, failed attempts and unresolved questions. Each review covers the files it names. The formal proof is independent of these notes.
- [The first report](review/referee-1.md), [its test program](review/referee-1-check.py) and [the follow-up](review/referee-1-followup.md) document what was checked. The [first draft](review/versions/referee-1-input.tex) is preserved to identify the exact review input. Historical copies in `review/versions/` retain the original bytes for checksum verification. Their relative links refer to the directories of the source notes.
- [Permutations](notes/commutators.md) and [orientations](notes/orientations.md) give two approaches to the full statement. [The column experiment](review/columns.md) explains why one density amplification fails. The other working notes in `notes/` are exploratory unless explicitly covered in a report.
- The initial screening also covered other problems. Files named `carry_check`, `hall_ideas`, `644` and `rosen` belong to that preliminary search.
