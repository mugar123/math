"""Check the finite-transfer lemmas with the 688 project's pinned toolchain."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parents[1] / "erdos-688-dos-franjas/d/verify_lean.py"


def main():
    spec = importlib.util.spec_from_file_location("lemmas688", SCRIPT)
    check = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(check)
    check.HERE = HERE
    check.MODULES = ("JointClip",)
    check.PREFIX = "Erdos688.JointClip."
    check.REQUIRED = {"JointClip": {"point", "joint_clipped_loss", "filled_point", "filled_loss"}}
    check.main()


if __name__ == "__main__":
    main()
