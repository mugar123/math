#!/usr/bin/env python3
"""Verify pinned inputs using the original bytes of the v173 research procedure."""
import argparse
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = Path("research/historial/procedimiento-v173")
OLD_INPUTS = {
    "AGENTS.md": "2dd257c92498826989efdf4559c9668b670f3278cb078ab74de8011dd2a8c8ae",
    "autoresearch.md": "eac88c06f9ac4b227fab1d6b950d2f2dfb14af619fd30d8c8e989ff337be67ed",
    "docs/research/agent-procedure.md": "dfefc8f5daad1c91e8c29ed78535d1032e1dc96ebe6024f30eb7f3a84c119d2c",
}


def pinned(line):
    checksum, separator, name = line.partition("  ")
    if separator and OLD_INPUTS.get(name) == checksum:
        return checksum + separator + str(ARCHIVE / (Path(name).stem + ".txt"))
    return line


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, nargs="+")
    for path in parser.parse_args().manifest:
        lines = (ROOT / path).read_text().splitlines()
        data = "".join(pinned(line) + "\n" for line in lines)
        subprocess.run(["sha256sum", "--check", "--strict", "-"], cwd=ROOT, text=True,
                       input=data, check=True)


if __name__ == "__main__":
    main()
