"""Populate the Mathlib cache for direct imports and their transitive dependencies."""
from pathlib import Path
import subprocess
from replay_lean import imports_of

lean = Path(__file__).resolve().parents[1] / "lean"
modules = {m for path in lean.rglob("*.lean") if ".lake" not in path.parts
           for m in imports_of(path) if m == "Mathlib" or m.startswith("Mathlib.")}
if modules:
    subprocess.run(["lake", "exe", "cache", "get", *sorted(modules)], cwd=lean, check=True)
