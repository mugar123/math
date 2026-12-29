# Mathematics

Research notes, reproducible experiments and formal proofs by Nicolás Muñoz García, with assistance from OpenAI Codex. Each project records the division of work and review status.

| Problem | Result | Files |
| --- | --- | --- |
| [Erdős 688 · Prime residue coverings](erdos/688/) | Open. General bound $\limsup \varepsilon_n\le 1/e$. A sufficient condition for $0.36$ remains unproved. | [Reduction](erdos/688/research/packets/umbral_filas/informe.md) · [Checks](erdos/688/#comprobaciones) |
| [Erdős 810 · Rainbow four-cycles](erdos/810/) | Partial progress. At most $(1/4+o(1))n^2$ edges for a fixed linear colour budget. Positive density remains open. | [Paper](erdos/810/paper/rainbow.pdf) · [Lean 4](erdos/810/lean/) · [Review](erdos/810/review/responses.md) |

## Research workflow

[Inicio con Codex y Claude Code](docs/setup.md) · [Verification](docs/verification.md) · [Contents](CONTENTS.md) · [History](HISTORY.md)

The projects above are open investigations. The catalogue below records results after independent internal review. Its symbols describe Lean verification. Journal peer review is a separate process.

**Lean proofs of the 4 ranked results:** ✅ 3 verified · 🟡🟢 1 partial · ⬜ 0 none

## Results

| Problem | Lean verification status | Problem | Lean verification status |
| :--- | :---: | :--- | :---: |
| **1.** [The maximum number of induced paws](results/paw-inducibility/) | 🟢 | **3.** [Kahle–Oelbermann–Schwabe redundancy](results/kahle-poisson-redundancy/) | ✅ |
| **2.** [Simultaneous violations of Wigner and quadrature entropy bounds](results/joint-entropy/) | ✅ | **4.** [Samberg’s grid walk](results/samberg-grid-walk/) | ✅ |
