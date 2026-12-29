"""Check the public README's unified ranked results and open-project catalogue."""

from collections import Counter
from pathlib import Path
import re
import sys


HEADINGS = ["Problem", "Field", "Result status", "Lean verification status"]
DIVIDER = re.compile(r":?-+:?")
PROBLEM = re.compile(
    r"\*\*([1-9][0-9]*)\.\*\*\s+\[(?:\\\||[^|])+\]\("
    r"(?:results/([^/|\s]+)/|"
    r"https://github\.com/mugar123/math/blob/main/results/([a-z0-9-]+)/README\.md)\)"
)
STATUS = {"✅", "🟢", "🟡", "⬜"}
OPEN_PROBLEM = re.compile(r"\[(?:\\\||[^|])+\]\((erdos/[1-9][0-9]*/|research/[a-z0-9-]+/)\)")


def cells(line: str) -> list[str]:
    parts = re.split(r"(?<!\\)\|", line.strip())
    if len(parts) != 6 or parts[0] or parts[-1]:
        raise ValueError(f"Expected four cells: {line}")
    return [part.strip() for part in parts[1:-1]]


VISIBLE = 50


def parse_results(readme: str) -> list[tuple[int, str, str]]:
    """Return (rank, slug, emoji) for resolved entries only, in rank order.

    Open campaigns follow the resolved results, without ranks; their partial
    checks do not contribute to the resolved-result verification totals.
    """
    if re.search(r"^ {0,3}#{1,6}[ \t]+Selected[ \t]+results[ \t#]*$", readme, re.I | re.M):
        raise ValueError("Keep results in the ranked table. Do not restore the Selected results section.")
    _, heading, section = readme.partition("\n## Results\n")
    section = section.split("\n## ", 1)[0]
    blocks = []
    lines = section.splitlines()
    index = 0
    while index < len(lines):
        if lines[index].startswith("| "):
            start = index
            while index < len(lines) and lines[index].startswith("|"):
                index += 1
            blocks.append((start, lines[start:index]))
        else:
            index += 1
    if not heading or not blocks or len(blocks) > 2:
        raise ValueError("README.md needs the unified four-column Results catalogue, optionally followed by one dropdown after 50 ranked results.")

    entries = []
    seen = set()
    sizes = []
    seen_open = set()
    open_started = False
    for _, table in blocks:
        if (
            len(table) < (2 if len(blocks) == 1 else 3)
            or cells(table[0]) != HEADINGS
            or not all(DIVIDER.fullmatch(cell) for cell in cells(table[1]))
        ):
            raise ValueError("README.md needs Problem, Field, Result status and Lean verification status columns.")
        rows = [cells(row) for row in table[2:]]
        before = len(entries)
        for row_index, row in enumerate(rows):
            problem, field, result, status = row
            if not field or field in {"—", "-", "TBD"} or status not in STATUS:
                raise ValueError(f"Every entry needs a mathematical field and one verification emoji: {table[row_index + 2]}")
            if result == "Open · partial results" or result == "Open":
                match = OPEN_PROBLEM.fullmatch(problem)
                if not match or status == "✅":
                    raise ValueError(f"Open campaigns need an unranked research link and non-complete verification status: {table[row_index + 2]}")
                path = match[1]
                if path in seen_open:
                    raise ValueError(f"Duplicate open project: {path}")
                seen_open.add(path)
                open_started = True
                continue
            if result != "Resolved" or open_started:
                raise ValueError("Ranked resolutions must precede all unranked open campaigns.")
            match = PROBLEM.fullmatch(problem)
            if not match:
                raise ValueError(f"Each resolution needs a bold rank and result link: {table[row_index + 2]}")
            rank, slug = int(match[1]), match[2] or match[3]
            if slug in seen:
                raise ValueError(f"Duplicate README result: {slug}")
            if rank != len(entries) + 1:
                raise ValueError(f"Invalid rank {rank} for {slug} at position {len(entries) + 1}; ties are not allowed")
            seen.add(slug)
            entries.append((rank, slug, status))
        sizes.append(len(entries) - before)

    expected = min(VISIBLE, len(entries))
    if sizes[0] != expected:
        raise ValueError(f"The visible Results table must hold the first {expected} entries, not {sizes[0]}")
    if (len(blocks) == 2) != (expected < len(entries)):
        raise ValueError("Put every entry after the visible table in one dropdown table")
    if len(blocks) == 2:
        between = "\n".join(lines[blocks[0][0] + len(blocks[0][1]):blocks[1][0]])
        after = "\n".join(lines[blocks[1][0] + len(blocks[1][1]):])
        if "<details>" not in between or "<summary>" not in between or "</details>" not in after:
            raise ValueError("The second Results table belongs inside a <details> dropdown")
    return entries


def status_line(entries: list[tuple[int, str, str]]) -> str:
    """Return the count line that stands above the Results heading."""
    count = Counter(status for _, _, status in entries)
    return (f"**Lean proofs of the {len(entries)} ranked results:** ✅ {count['✅']} verified · "
            f"🟡🟢 {count['🟡'] + count['🟢']} partial · ⬜ {count['⬜']} none")


def check_counts(readme: str, entries: list[tuple[int, str, str]]) -> None:
    expected = status_line(entries)
    if readme.partition("\n## Results\n")[0].splitlines().count(expected) != 1:
        raise ValueError(f"Update the Lean count line above the Results heading to:\n{expected}")


def main() -> int:
    path = Path(__file__).resolve().parents[1] / "README.md"
    try:
        readme = path.read_text(encoding="utf-8")
        entries = parse_results(readme)
        check_counts(readme, entries)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1
    print(f"Checked {len(entries)} README importance ranks and verification emojis.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
