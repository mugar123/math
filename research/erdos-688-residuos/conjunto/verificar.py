"""Replay the finite small-coefficient lemma with the matching 688 build."""
import hashlib
import importlib.util
from pathlib import Path
import sys
import argparse

HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parents[1]
SCRIPT = RESEARCH / "erdos-688-dos-franjas/d/verify_lean.py"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=RESEARCH.parent / "erdos/688")
    base = parser.parse_args().project.resolve()
    spec = importlib.util.spec_from_file_location("lemmas688", SCRIPT)
    check = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(check)
    check.HERE = HERE
    check.MODULES = ("SoftRows",)
    check.PREFIX = "Erdos688.SoftRows."
    check.REQUIRED = {"SoftRows": {
        "point_defect", "outside_charge", "small_point", "sparse_charge_bound",
        "mixture_rounding", "forced_waste",
    }}
    dependency = "WeightedRows.lean"
    source = (base / dependency).read_bytes()
    check.require(source == (check.PROJECT / dependency).read_bytes(), dependency)
    check.require((base / ".lake/build/lib/lean/WeightedRows.olean").is_file(),
                  "Build WeightedRows in the selected project")
    print(dependency, hashlib.sha256(source).hexdigest(), flush=True)
    sys.argv = [sys.argv[0], "--project", str(base)]
    check.main()


if __name__ == "__main__":
    main()
