# Upstream reference

The archived [verification script](scripts/verify_lean.sh) lists over 11,000 modules. The [candidate script](scripts/verify_lean_candidate.py) names specific projects in the source collection. They are exact reference files for comparing or updating the port and require the original checkout to run. Use [the local verifier](../scripts/verify_lean.sh) here.

Source revision [1bd45cf](https://github.com/1337isnot1337/solved-conjectures/tree/1bd45cfaf4303a400273f7f3372e959df70439a0), [MIT notice](../LICENSES/solved-conjectures.txt). The notice applies to imported material and its derivatives.

The shared Lake manifest, toolchain, package configuration, planning scripts, Lean replay tools, target verifier, declaration audit, Markdown and math checkers, step selector, and two bibliographic guides come from that revision. The source-build helper also supports Linux without task children files. The audit and verifier use a local registry and a single replay group. The catalogue accepts a header-only table when empty and uses this repository's URLs. The local site builder reuses the upstream Pandoc reader. Workflow jobs, local launchers and guides are specific to this repository. Historical prior-art records in docs concern the source collection only.
