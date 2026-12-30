# Mathematics

Proofs, counterexamples and reproducible research by [Nicolás Muñoz García](https://github.com/mugar123), with assistance from OpenAI Codex. Each entry links to its precise mathematical statement, source, proof and verification record.

[Full catalogue](CONTENTS.md) · [Verification](docs/verification.md) · [Lean status](docs/lean-status.md) · [Project history](HISTORY.md) · [Research setup](docs/setup.md)

**Lean proofs of the 5 ranked results:** ✅ 3 verified · 🟡🟢 2 partial · ⬜ 0 none

## Results

The ranked entries are reviewed resolutions, ordered by mathematical significance. Unranked entries are open investigations with partial results; they are not included in the resolved count.

| Problem | Field | Result status | Lean verification status |
| :--- | :--- | :--- | :---: |
| **1.** [The maximum number of induced paws](results/paw-inducibility/) | Extremal graph theory | Resolved | 🟢 |
| **2.** [Simultaneous violations of Wigner and quadrature entropy bounds](results/joint-entropy/) | Mathematical physics · Quantum information | Resolved | ✅ |
| **3.** [Kahle–Oelbermann–Schwabe redundancy](results/kahle-poisson-redundancy/) | Algebraic statistics · Optimal design | Resolved | ✅ |
| **4.** [A uniform gap for linear-optical qudit fusion with minimal ancillas](results/qudit-fusion/) | Mathematical physics · Quantum optics | Resolved | 🟡 |
| **5.** [Samberg’s grid walk](results/samberg-grid-walk/) | Enumerative combinatorics | Resolved | ✅ |
| [Erdős 688 · Prime residue coverings](erdos/688/) | Analytic number theory | Open · partial results | 🟡 |
| [Erdős 810 · Rainbow four-cycles](erdos/810/) | Extremal graph theory | Open · partial results | 🟡 |

✅ Full Lean verification · 🟢 Partial Lean verification plus a computer-assisted proof · 🟡 Partial Lean verification · ⬜ No Lean verification

The badges describe the formal coverage of the documented claims, not peer review. Independent internal review and mathematical scope are recorded on each result page. Journal peer review is a separate process.

## Checking a proof

Each result has a landing page with its exact statement, paper, Lean sources, reproducible checks and review. Published proofs are in [results](results/); the shared formalizations are in [lean](lean/). The open Erdős campaigns retain their own research packages and mathematical history.

Follow the [setup guide](docs/setup.md) to run the [reproducible checks](docs/verification.md). For precise formal coverage, see the [fully verified statements](docs/lean-status.md), [partial formalizations](docs/lean-status-partial.md) and [written proofs](docs/lean-status-written.md).
