"""Check the upstream policy, active registry and the new documentation tree."""
from pathlib import Path
import subprocess
from audit_lean_all_owned import accepted_spec
from check_lean_docs import ROOT, check_document

def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()

def main():
    pinned = {"AGENTS.md": "a031536a298bfe70b3f159e91b803261beb5b610",
              "CLAUDE.md": "43c994c2d3617f947bcb5adf1933e21dabe46bb5"}
    for path, digest in pinned.items():
        if git("hash-object", "--no-filters", path) != digest:
            raise SystemExit(f"Upstream instructions changed in {path}")
    spec = accepted_spec(ROOT)
    expected = set(spec["modules"]) | {"ProofAudit"}
    actual = {name[5:-5].replace("/", ".") for name in git("ls-files", "lean/*.lean").splitlines()}
    if expected != actual:
        raise SystemExit(f"Check Lean imports and registry: {sorted(expected ^ actual)}")
    errors = []
    docs = git("ls-files", "*.md", "*.mdx", "*.markdown", ":(exclude)erdos/**").splitlines()
    for path in docs:
        source = (ROOT / path).read_text(encoding="utf-8")
        for line, message in check_document(ROOT, Path(path), source):
            errors.append(f"{path}:{line}: {message}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {len(docs)} shared documents, both instruction hashes and {len(actual)} Lean files.")

if __name__ == "__main__":
    main()
