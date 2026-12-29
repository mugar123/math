import unittest
from check_readme_verification import parse_results, check_counts, status_line

HEADER = """\n## Results\n
| Problem | Field | Result status | Lean verification status |
| :--- | :--- | :--- | :---: |
"""
ROWS = [
    "| **1.** [A](results/a/) | Graph theory | Resolved | ✅ |",
    "| **2.** [B](results/b/) | Number theory | Resolved | 🟢 |",
    "| [Erdős 688](erdos/688/) | Number theory | Open · partial results | 🟡 |",
]
def sample(rows):
    return HEADER + "\n".join(rows) + "\n"

class CatalogueTests(unittest.TestCase):
    def test_open_projects_excluded_from_rank_and_counts(self):
        items = parse_results(sample(ROWS))
        self.assertEqual(items, [(1, "a", "✅"), (2, "b", "🟢")])
        check_counts(status_line(items) + sample(ROWS), items)
    def test_tied_rank_rejected(self):
        with self.assertRaises(ValueError):
            parse_results(sample([ROWS[0], ROWS[1].replace("**2.**", "**1.**")]))
    def test_blank_field_rejected(self):
        with self.assertRaises(ValueError):
            parse_results(sample([ROWS[0].replace("Graph theory", "")]))
    def test_open_not_counted_as_resolved(self):
        for row in (ROWS[2].replace("Open · partial results", "Resolved"), ROWS[2].replace("🟡", "✅"), ROWS[2].replace("[Erdős", "**3.** [Erdős")):
            with self.assertRaises(ValueError):
                parse_results(sample(ROWS[:2] + [row]))
    def test_open_rows_follow_ranked(self):
        with self.assertRaises(ValueError):
            parse_results(sample([ROWS[0], ROWS[2], ROWS[1]]))
    def test_duplicate_open_rejected(self):
        with self.assertRaises(ValueError):
            parse_results(sample(ROWS + [ROWS[2]]))
    def test_wrong_count_rejected(self):
        with self.assertRaises(ValueError):
            check_counts("**Lean proofs of the 3 ranked results:** ✅ 1 verified · 🟡🟢 2 partial · ⬜ 0 none" + sample(ROWS),parse_results(sample(ROWS)))

if __name__ == "__main__":
    unittest.main()
