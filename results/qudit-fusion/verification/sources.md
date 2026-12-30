# Sources and prior work on the qudit-fusion bound

[Result](../) · [Paper](../paper/fusion.pdf) · [Verification and independent reviews](review.md)

## Exact question

Gözde Üstün and Michael J. Gullans, [*Limits on Linear-Optical Qudit Fusion with Minimal Ancillas*](https://arxiv.org/abs/2612.43102v1), submitted 27 December 2026, Theorem 1 and the conclusion across [pp. 5–6](https://arxiv.org/pdf/2612.43102v1#page=5), state “We emphasize that this is an upper bound whose attainability has not been established.” This is an open sharpness question. The authors make no conjecture of equality.

Equations (2)–(4) specify the two entangled pairs, the amplitudes and the maximally entangled target. The residual estimate appears in (15)–(18) and the End Matter (19)–(22). Equation (23) uses the least singular value to bound success with extra-dimensional corrections. We allow optimal conditional local filtering on the surviving pair. Every restricted implementation is bounded by that optimum.

We settle whether $`1/d`$ is sharp with $`d-2`$ independent auxiliary photons, also in the limit of arbitrarily many vacuum ports. The word *independent* refers to independence from the two pairs. The auxiliary photons can be entangled with each other. Optimizing the exact value at all dimensions and budgets is a broader problem.

## Closest results

| Source | Comparison |
| --- | --- |
| [Calsamiglia, note 22](https://arxiv.org/abs/quant-ph/0108108v1) and [Rimock and Oz, Theorems 4–5](https://arxiv.org/abs/2510.16623v2) | The rank obstruction explains the minimum photon count. It leaves the probability at the threshold undetermined. |
| [Vidal, Eqs. (1)–(3)](https://arxiv.org/abs/quant-ph/9902033v2) | The pure-state conversion formula for a uniform target reduces to the last Schmidt tail. Üstün and Gullans already apply it. Section 2 includes a direct proof. |
| [Bharos, Markovich and Borregaard, Supplement B (15)–(21)](https://arxiv.org/abs/2401.15066v3) | The even-dimensional protocol realizes $`2/d^2`$ at the stated budget. |
| [Üstün, Rieffel, Devitt and Saied, Table I, Protocol III.3, Theorem III.4](https://arxiv.org/abs/2505.16816v2) | The odd-dimensional embedding uses $`D=d+1`$ and hence $`D-2=d-1`$ auxiliary photons for $`2/[d(d+1)]`$. See the [upheld resource-count challenge](https://github.com/OpenRSI-Foundation/physics-commons/issues/11393). |
| [Qingyun Qian, PC-15936](https://github.com/OpenRSI-Foundation/physics-commons/issues/6941), [PC-15463](https://github.com/OpenRSI-Foundation/physics-commons/issues/7405), [proof at 88acf2e](https://github.com/QingyunQian/OpenProblemHunter/blob/88acf2e98ee99ebb73b04f6c58bae908d70ef1ed/problems/PC-015463-result/proof.md) | These public submissions give $`2/d^2`$ with $`d-2`$ photons for odd $`d\ge5`$. Applying teleportation to half a maximally entangled pair gives the fusion experiment. The converse in the second submission assumes mixing within bins. We allow arbitrary passive mixing. |

The improvement here is a quantitative loss from the completion inequalities at every fixed dimension above two. Even after correction, extra vacuum modes cannot remove it. The gap in asymptotic order between the known constructions and upper bound remains.

## Other comparisons

[Subdimensional fusion](https://arxiv.org/abs/2610.03408) changes the target rank. [Auxiliary Schmidt rank](https://arxiv.org/abs/2606.24591v2) measures a different resource. [Squeezing](https://arxiv.org/abs/2606.29432) is active. [Photon-number encoding](https://arxiv.org/abs/2507.04322) changes the input. [Hyperentanglement](https://arxiv.org/abs/1901.01373) supplies additional degrees of freedom on the signal photons. [Discriminating Bell labels](https://arxiv.org/abs/quant-ph/0107119) imposes a different success test.

[He, WRS-P006483, Theorem 1](https://worldresearchstate.com/research/papers/WRS-P006483/v/1/) also gives a bound independent of the number of vacuum modes. His observable is an unconditional CHSH score for product Fock inputs and binary local measurements. Our objective is a heralded entanglement probability with an arbitrary auxiliary state. [He, WRS-P000241](https://worldresearchstate.com/research/papers/WRS-P000241/v/1/) assumes a cyclic Bell measurement and bounds average entanglement after swapping.

## Search record and limits

The initial screen preceded the proof work on 29 December 2026. We repeated the eligibility and duplicate checks after the proof and again on 30 December. We found no earlier resolution for arbitrary passive mixing under the same resource and success conditions. That finding is bounded by the searches below. The primary paper was only a few days old.

* **Literature.** Queries included the source title, identifier and authors, “qudit fusion”, “qutrit fusion”, “extra-dimensional corrections”, “minimal ancillas”, “ancillary photons”, “Bell measurement”, “high-dimensional teleportation”, “entanglement swapping” and “linear optics”. Three combined arXiv searches returned 21, 92 and 107 records, 207 distinct in total. The refresh yielded the same records and the same primary PDF, SHA-256 `9fba40db47920cebb18ccb5fb65fc8f48d7c70f03f7a2e9201595f0fa03b58a2`. We checked the source version, author pages, related protocols, reviews and forward citations. INSPIRE record 3248559 and one Semantic Scholar response showed no citing papers. OpenAlex lacked a record for the new paper. OpenAlex did return 10 citing works for the 2025 fusion protocol, 17 for the even-dimensional scheme and 31 for the earlier discrimination paper.
* **Deposits and catalogues.** Searches covered Crossref, OpenAlex, zbMATH, DataCite including Zenodo, figshare and ResearchGate, Zenodo directly, Hexagon, Palomar, WRS, Valency Hub, MathDiscoveries, MathPreprints, AIxiv and the Physics Commons records. The WRS index contained 13,749 items through 28 December. We checked related abstracts and selected primary papers. We also checked Physics and Quantum Computing Stack Exchange and MathOverflow.
* **GitHub and formal sources.** We searched code, issues, PRs, commits and repositories using the source identifier, author names, PC-15463 and PC-15936, the title terms, photon counts and variants with “attainability”, “upper bound” and “bin-preserving”. The [venue list](../../../docs/prior-art-venues.md) guided checks of Omega, Principia, Infinilux, Lee Marshall, OpenAI math, Formal Conjectures, personal and graph projects, Open Math Agents, Prove2Me, Formalpedia and Justin Sun submissions. We checked both repository catalogues and the open and closed issues and PRs for the same target. [Lean reuse](review.md#lean-scope) was checked separately.
* **OEIS.** Names and full-text queries included the authors, source number, qudit and photonic fusion, Bell photons and ancillas. The reciprocal protocol counts meet [A093005](https://oeis.org/A093005) and [A001105](https://oeis.org/A001105). These are elementary numerical coincidences. The searches gave no optical converse.
* **Limits.** Search rankings and GitHub result caps can hide matches. Some citation services throttled requests. DataCite timeouts were retried with shorter result lists. Kiwi and an author-account search were unavailable. Conjectures.io, X, Wikipedia and the direct Erdős search had access failures. We had only abstract and secondary-source coverage of [Zeng](https://doi.org/10.1364/OL.476425). These checks cannot establish absolute priority or rule out a simultaneous result.
