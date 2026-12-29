# Mathematical and computational review

## Independent mathematical checks

Three parallel native OpenAI assistant subagents developed separate approaches to the source problem: disjoint-block bounds and AM–GM coefficient comparisons; a deletion-product comparison by concavity; and a deletion comparison based on constraints on subsets of three and five. The final paper uses the first route and an exact rational witness. Two separate reviewers, not the proof authors, independently checked the original statement, quantifiers, disjoint-block proof, coefficient bounds, exceptional size-six argument, induction, and exact rational witness. Both passed the full normalized result. They also checked the intercept issue and the difference between the printed polynomial and the actual intensity ratios. No unresolved gap was found in the written normalized statement.

The scope is internal mathematical review, not external journal peer review. The ratio polynomial is distinguished explicitly; no claim is made about its least cutoff.

## Reproducible checks

- `python3 -I -B results/kahle-poisson-redundancy/check.py`: exact rational computations and integer bounds.
- Lean 4.35.0, commit `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`: `lean lean/Conjectures/Kahle/Constants.lean` exited 0 in a local private run. All 24 declarations printed by the axiom audit depend on no axioms. Source SHA256: `6125a4a39e3b1c2a54edc43b4a8b4136da8bfaff02aa726c759f50e37a497f80`. The finite checks cover the rational witnesses, coefficient constants and formula distinction. The arbitrary finite-set and real-valued induction is **written only**.
- Manuscript uses the existing project paper template and is compiled to PDF.

The discovery and separate reviews used native assistant subagents, with no external proof submission. See [prior-art record](sources.md) for limitations.
