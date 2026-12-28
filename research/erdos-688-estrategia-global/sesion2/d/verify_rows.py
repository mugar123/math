"""Check the finite-transfer lemmas with the 688 project's pinned toolchain."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parents[2] / "erdos-688-dos-franjas/d/verify_lean.py"


def main():
    spec = importlib.util.spec_from_file_location("lemmas688", SCRIPT)
    check = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(check)
    check.HERE = HERE
    check.MODULES = ("PhaseRows",)
    check.PREFIX = "Erdos688.PhaseRows."
    check.REQUIRED = {"PhaseRows": {"sine_lower", "owner_point", "row_remainder", "global_remainder", "phase_row_bias"}}
    check.main()


if __name__ == "__main__":
    main()
