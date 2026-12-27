# Revision record

A separate Codex agent received the problem statement, the candidate paper and a request to find errors. It did not receive the research conversation or an assessment of the result. The agent produced a [report](referee-1.md), an [integer checker](referee-1-check.py) and a [follow-up](referee-1-followup.md). This was internal adversarial testing by an AI agent. There has been no human peer review.

| Issue | Change in the [revised source](../paper/rainbow.tex) |
| --- | --- |
| Ambiguous equation references | Number all five displays automatically. Lemma 4 now cites the projection identity and the correct norm estimate. |
| Scope | Require a monochromatic perfect matching in the example. Spell out the palette and the size of each side in the bipartite case. Distinguish the total order of an ordinary graph from the order of one side. |
| Bibliographic details | Give the relevant pages of the 1989 paper, add the fixed-density hypothesis to the description of Sárközy and Selkow, and complete the 2026 citation. |
| Equal-sized colour classes | Derive the new coefficient and compare with Theorem 2.2 of Gyárfás and Sárközy, including both endpoints. |
| What remains open | State what the one-part test fails to show. A positive construction must work for all sufficiently large orders. |

The reviewer closed all objections. The report identifies the original TeX file, preserved [here](versions/referee-1-input.tex), by SHA-256. It predates the final byline. The follow-up identifies the revised TeX source and the PDF from LaTeX before running headers and footers were added. The distributed [PDF](../paper/rainbow.pdf) includes that last formatting step. Its hash is consequently different. The reviewer did not certify the Lean files. For the formal checks see [lean/README.md](../lean/README.md).
