# Independent checks of finite paw inducibility

[Result](../README.md) · [Paper](../paper/paw.pdf) · [Sources](sources.md) · [Tracking issue](https://github.com/mugar123/math/issues/6)

## Mathematical review on 29 December 2026 UTC

Three parallel Codex agents explored integer optimization and local inequalities, finite flag inequalities, and structural arguments. The coordinating agent developed the certificate conditioning on a marked triangle and combined it with the induced-matching comparison and integer estimates. Separate Codex agents performed the following internal reviews.

| Review | What was challenged | Outcome |
| --- | --- | --- |
| Integer and edge arguments | End effects in the parity calculation, degree differences, induced path multiplicities and strictness at equality | Recomputed the estimates, including small degrees and both choices of end of a path. Accepted the triangle-free comparison. |
| Formal correspondence | Could equal totals, unbalanced pairs or zero parts produce a false tie in the Lean statement? | Verified that every winning total is at least three and each split is balanced. Exchanging equal winning totals therefore cannot create a second tuple. |
| Triangle certificate | Repeated vertices in samples, bit convention, matrix projections and cancellation of repeated leaves | Reimplemented the rational check. In the compressed third-root vector for mask 3 the fifth coordinate contributes to both the first and third entries. The paper displays the resulting vector explicitly. |
| Complete proof | Do the sampling laws have the right weights, and does the equality proof exclude every other graph? | Checked the two transfers, including deletion of the distinguished position in the second. Derived the strict rounding bound, checked all local cases, and independently verified arbitrary hosts through order 12 by extension. |
| Manuscript, Sections 1–3 | Are the written indices, formulas and bounds precisely the ones certified? | Recomputed coefficients by rational forward differences on a second interpolation grid. Confirmed the stated minima and compared the split rule with direct maximization through order 1,000. |
| Manuscript, Sections 4–5 | Could the sign estimates or enumeration lose equality cases? | Independently derived the comparison, checked all local inequalities and equality conditions, and recovered every printed value and tuple. |

The reviewers found no unresolved mathematical gap. The finite numerical comparisons supplement the all-orders reasoning. The [prior-work search](sources.md) separately addresses attribution.

## Local verification

[The first checker](../certificates/check.py) uses symmetric elimination and direct multiplication of Bernstein polynomials. [The independent checker](../certificates/verify.py) uses traces of powers, Newton identities and interpolation. They share only the rational input files. Both passed all 36 matrix checks and 4,128 residual entries. Each file covers 34 unmarked, 90 singly marked and 220 triangle-marked types. The order-13 file applies to every order at least 13.

| Orders | Positive definite matrices | Entries | Minimum among required strict entries |
| --- | --- | --- | --- |
| [11](../certificates/tri11.json) | 8 | 344 | 127453487785777 / 2143588810000000000 |
| [12](../certificates/tri12.json) | 8 | 344 | 181066775269 / 2949120000000000 |
| [13 and above](../certificates/tri13.json) | 20 | 3,440 | 30110687059 / 87609600000000000 |

Only the first two Bernstein indices in the last row permit zeros. The numbers of zeros there are 325 and 263. Every coefficient at index nine is strictly positive, which ensures strictness even at the upper parameter endpoint. No rounding tolerance enters the checks.

The [unrestricted check](../small.py) produced 1, 2, 5, 13, 16, 56, 152, 144 and 144 retained labeled extensions, with repeats, at orders 4 through 12. Each maximum and complete set of winning isomorphism classes agrees with the source. The [tuple check](../table.py) includes unbalanced and empty parts and matches all the conjectural rows from 13 through 50.

## Partial formalization

[Odd](../../../lean/Conjectures/Paw/PawOdd.lean) and [Even](../../../lean/Conjectures/Paw/PawEven.lean) treat the two parities. [Family](../../../lean/Conjectures/Paw/PawFamily.lean) combines them and excludes small totals. [Tuples](../../../lean/Conjectures/Paw/PawTuples.lean) compares all normalized choices. A triple of integers $`(s,a,c)`$ represents the four sizes $`(a,s-a,c,n-s-c)`$. The formal objective is eight times the count. For every integer order above ten, `Paw.family_iff` proves that two distinct maximizing tuples exist exactly at the predicted orders.

On 29 December 2026, Lean 4.35.0 with Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679` passed the [shared build and kernel replay](../../../scripts/verify_lean.sh) on all eight project proof modules. The [audit](../../../lean/ProofAudit.lean) required seven paw lemmas. Across the project, 364 theorem declarations and 164 others used only `propext`, `Classical.choice` and `Quot.sound`. The standalone four-module audit had 164 theorem declarations including generated lemmas and 31 others. The graph counting interpretation, classification, global bound and rational checkers are outside Lean.

## Hosted verification

All six checks passed on the [mathematical revision a2138be](https://github.com/mugar123/math/commit/a2138bebeb7f93825dd04c23d32c119e8ffa8c51/checks). See [Lean](https://github.com/mugar123/math/actions/runs/52452951787), [exact verification](https://github.com/mugar123/math/actions/runs/52452951844) and [documentation, ranking and catalogue](https://github.com/mugar123/math/actions/runs/52452951808). The [catalogue artifact](https://github.com/mugar123/math/actions/runs/52452951808/artifacts/18115574910) had SHA-256 `45294cf2a880c0d14384332bf8d26cfe40dcd2a28c83bb039b87e7aa877fb568`. Its manifests and HTML identified the paw theorem at rank one with partial formalization and computation. The proof files identified below are unchanged.

The [tracking issue](https://github.com/mugar123/math/issues/6) records the publication revision, PR and run links. The [exact checks](../../../.github/workflows/verify.yml) run both rational verifiers and the table computation. The [Lean workflow](../../../.github/workflows/lean.yml) runs the shared package.

## SHA-256 digests

Paths are relative to the repository root. The PDF uses pdfLaTeX with shell escape disabled, `TZ=UTC`, `SOURCE_DATE_EPOCH=1798502400` and `FORCE_SOURCE_DATE=1`. PDF bytes can depend on the TeX installation.

```text
ecd81fb602ed8455ed61cdb6f37fe4be30ad5c06304ebab37b7afa140c73ed5a  results/paw-inducibility/paper/paw.pdf
4b93213086805f0fb5612b5cb6f9e57cf2f1c44a0f5e8cfb3be34c0b102c6026  results/paw-inducibility/paper/paw.tex
8f2fa81e89bea30399493a6bbc6827d6087be2df760f47f46749fa344db21716  results/paw-inducibility/certificates/check.py
0da8b0367579726967017d9939d075c94f0a52ae48c8cdbf07200536f90f77b6  results/paw-inducibility/certificates/tri11.json
13ce42b0c5af8c513853375af0eda1907c9d44e0cd8ff23cdb4646132b83a855  results/paw-inducibility/certificates/tri12.json
e9cea45b2ffac8b70328e8ae4cfc699a1cb05d83fe50f3acd503e2fb6220e9cc  results/paw-inducibility/certificates/tri13.json
865e4f7ac5dd055e38026a43fb2c6ecedb7e0ae992825e06e46a15f46fb851d5  results/paw-inducibility/certificates/verify.py
d4c60eebfd56323e43cea9d1c91c8ea67a15b7275c6cfbfc7fdd99251187c39c  results/paw-inducibility/small.py
d11ceac3207aefc3446aaf9ee5b61821555ae086f463938895b06bcc7305eb8a  results/paw-inducibility/table.py
95d02a9c0f1e1a256ad78b3c3a144257133448ae833dbd0c8636eb2f52152ef6  lean/Conjectures/Paw/PawEven.lean
ab1719a3596389588d362d580e1ce3222e5cb8b27976017a555df46d326430a5  lean/Conjectures/Paw/PawFamily.lean
c8eeb4b328ef83179f2411981ec9de2dac18936af13ff3cf0033e87f516f71c6  lean/Conjectures/Paw/PawOdd.lean
228ccc30d2d232e395b67120b22d6969f9dd0eee004a6866a750dfe099b93fe3  lean/Conjectures/Paw/PawTuples.lean
```
