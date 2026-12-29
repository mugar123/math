# Source and priority check for A387494

The question is the maximum over walks of *any* length satisfying the rule, in all positive dimensions and side lengths. The proposed value, for side length greater than one, is

```math
2n^k-kn+\lfloor k/n\rfloor-[k=1]-[n=2,\ k=2].
```

Brackets are indicators. At side length one the general proposal gives zero. The separate proposal in dimension three is

```math
2n^3-3n+\lfloor3/n\rfloor.
```

## What the sources establish

- [OEIS A387494, revision 68](https://oeis.org/history/view?seq=A387494&v=68) of 18 September 2025 gives the rules, table, examples and both conjectures. [The discussion](https://oeis.org/history?seq=A387494) distinguishes counting steps from counting the initial cell. The examples use face neighbors, allow further returns to a vertex and finish on discoveries. Andrew Howroyd supplied the entries for (2,4) and (3,3). His objection to a previous formula predates revision 68.
- In [revision 41](https://oeis.org/history/view?seq=A387494&v=41) of 2 September 2025, Ben Samberg had already suggested the correct expression in dimension three. The paper proves this expression as a special case.
- [LODA’s program](https://github.com/loda-lang/loda-programs/blob/main/oeis/387/A387494.asm) includes the known prefix. It gives no proof of optimality for the grid walk. The previously tabulated values agree with both the general conjecture and the theorem.
- [Ruskey and Savage](https://doi.org/10.1006/eujc.1996.0043) give background on Gray codes for combinations of a multiset. The paper here proves the order and the **simultaneous endpoint conditions** it needs. It then uses the order to realize an extremal walk. No novelty is claimed for reflected enumeration itself.

## Search record

The pre-proof screen concluded on **29 December 2026 at 00:04 UTC**. A second screen before publication covered recent claims, additional formal libraries and the repository inventory. No earlier resolution surfaced. These bounded searches leave priority uncertain.

1. **OEIS.** Read the current [entry](https://oeis.org/A387494) and the earlier changes and discussion. Searched the identifier, the full 15-term prefix, `1,4,11,26`, `unvisited visited step grid`, `cuboid maximum steps` and the author. Checked [A046092](https://oeis.org/A046092), the two-dimensional cross-reference. Searched an [oeisdata](https://github.com/oeis/oeisdata) archive of 403,234 records for incoming references and alternative descriptions using cells, neighbors, visits and cuboids.
2. **GitHub.** Searched code, repository names and descriptions, issues, pull requests and commits by identifier. Combined Samberg, Howroyd, OEIS, cuboid, conjecture, walk, steps, Lean and counterexample. Also checked the term list, `neighboring visited cuboids` and variants of the three-dimensional expression. Checked both branches and the full issue and PR inventory here. The other investigations concern Erdős 688 and 810.
3. **Mathematical literature.** Queried [arXiv](https://arxiv.org/search/?query=A387494&searchtype=all), [zbMATH Open](https://api.zbmath.org/v1/document/_search?search_string=A387494), [Crossref](https://api.crossref.org/works?query.bibliographic=A387494), [DataCite](https://api.datacite.org/dois?query=A387494) and [OpenAlex](https://api.openalex.org/works?search=%22A387494%22). Besides the identifier and author, topics included longest grid and hypercube walks, revisits, previously visited vertices, unvisited neighbors and self-avoiding lattice walks. For broad Crossref searches the first 25 results per query were screened. Related hits included [hypercube random walks](https://arxiv.org/abs/1907.00018) and [least-frequently-visited walks](https://doi.org/10.5281/zenodo.25390431), which have different transition rules. Also searched MathOverflow, Mathematics Stack Exchange and Puzzling.
4. **Formal proofs and other claims.** Checks included the shared package, [pinned Mathlib](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679), [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures), [Formalpedia](https://prove2.me/formalpedia?q=A387494), [Open Math Agents](https://github.com/lefttosolve2/open-math-agents), [Principia Math](https://github.com/PrincipiaMathOrg/math-solutions), [Omega](https://github.com/the-omega-institute/trureturing/tree/dev/Problems), [OpenAI](https://github.com/openai/math), [Open Math Results](https://github.com/kolinhuang0427/open-math-results), Infinilux, Lee Marshall’s catalogue and graph-conjecture repositories. A second agent searched repository snapshots independently. The [venue guide](../../../docs/prior-art-venues.md) describes the wider search.

GitHub indexing, truncated listings and ranked results limit coverage. Some arXiv API requests timed out, so the web interface supplied additional searches. OpenAlex rate-limited some supplementary requests. Several secondary sites were inaccessible. The original Kiwi repository returned 404. The reviewer searched 14,897 Lean files in its [archived snapshot](https://github.com/ricfulop/mit-cba-gigalean-corpus/blob/6ee8cfeeebd3ce7b877fc3e1e8245dfe709bac06/bundles/aadrianvv__kiwi-math-slopdrop.tar.gz) from 27 December. That copy lacks the prose catalogue and other branches. None of these searches can rule out an unindexed proof or a result under different terminology.
