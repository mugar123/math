"""Regression tests. All scheduling changes stay inside fresh in-memory copies."""
import copy
import random
import unittest

from choose_research_task import choose, finish, fresh, reserve
from find_overlap import ROOT, digest, key, overlaps, snapshot, validate


class TestCoordination(unittest.TestCase):
    def setUp(self):
        def card(index):
            return dict(id=str(index), weight=1, question="¿Pregunta " + str(index) + "?",
                        domain="Todos los residuos", author="autor", first="Ejemplo inicial",
                        family="general", method="A", effect="W", stop="Umbral", falsification="Caso adverso",
                        status="open", existing_checks=[],
                        sources={"AGENTS.md": digest((ROOT / "AGENTS.md").read_bytes())})
        self.data = dict(cards=[card(i) for i in range(5)], claims=[], handoffs=[],
                         state_version=1, priority_revision=1, catalogue_revision=1)
        self.cards = self.data["cards"]
        self.cards[3]["status"] = "held"
        self.cards[4]["status"] = "completed"
        self.snap = snapshot(self.data)

    def test_explicit_and_random(self):
        picks = choose(self.data, 3, ["1:producer"], random.Random(1))
        self.assertEqual(picks[0]["id"], "1")
        self.assertEqual({p["id"] for p in picks}, {"0", "1", "2"})
        self.assertRaises(ValueError, choose, self.data, 4, [])

    def test_new_method_not_new_question(self):
        self.cards[1].update(question=self.cards[0]["question"].upper(), method="B")
        self.assertEqual(key(self.cards[0]), key(self.cards[1]))
        self.assertEqual(overlaps(self.data, "0")[0]["same_scope"], ["1"])
        self.assertRaises(ValueError, choose, self.data, 2, ["0:producer", "1:producer"])
        self.assertRaises(ValueError, choose, self.data, 3, [])

    def test_deliberate_audit(self):
        picks = choose(self.data, 2, ["1:producer", "1:reviewer"])
        self.assertEqual(picks[0]["key"], picks[1]["key"])
        self.assertRaises(ValueError, reserve, self.data, picks, ["p", "p"], self.snap)
        self.assertEqual(self.data["claims"], [])
        reserve(self.data, picks, ["p", "r"], self.snap)
        self.assertRaises(ValueError, choose, self.data, 1, ["1:reviewer"])
        self.assertEqual(choose(self.data, 1, ["4:reviewer"])[0]["status"], "completed")
        self.assertRaises(ValueError, choose, self.data, 1, ["4:producer"])
        self.assertRaises(ValueError, choose, self.data, 1, ["3:reviewer"])

    def test_conflict(self):
        picks = choose(self.data, 1, ["4:reviewer"])
        self.assertRaises(ValueError, reserve, self.data, picks, [" AUTOR  "], self.snap)
        self.assertFalse(self.data["claims"])

    def test_handoff(self):
        reserve(self.data, choose(self.data, 1, ["0:producer"]), ["p"], self.snap)
        self.assertRaises(ValueError, finish, self.data, "0:producer", "r", "completed",
                          ["AGENTS.md"], "Paso")
        finish(self.data, "0:producer", "p", "completed", ["AGENTS.md"], "Paso")
        self.assertEqual(self.data["state_version"], 1)
        self.assertEqual(self.cards[0]["status"], "completed")
        self.assertFalse(self.data["claims"])
        self.assertRaises(ValueError, reserve, self.data, choose(self.data, 1, ["0:reviewer"]),
                          ["p"], self.snap)
        self.assertRaises(ValueError, fresh, snapshot(self.data), self.snap)

    def test_audit_does_not_promote(self):
        reserve(self.data, choose(self.data, 1, ["4:reviewer"]), ["r"], self.snap)
        finish(self.data, "4:reviewer", "r", "completed", ["AGENTS.md"], "Paso")
        self.assertEqual(self.data["state_version"], 1)
        self.assertEqual(self.data["catalogue_revision"], 1)
        self.assertRaises(ValueError, choose, self.data, 1, ["4:reviewer"])

    def test_changed_input(self):
        self.cards[2]["sources"]["AGENTS.md"] = "0"*64
        self.assertRaises(ValueError, validate, self.data)

    def test_changed_catalogue(self):
        for name in ("state_version", "priority_revision", "catalogue_revision"):
            other = copy.deepcopy(self.data)
            other[name] += 1
            self.assertRaises(ValueError, fresh, snapshot(other), self.snap)
        self.assertEqual(overlaps(self.data, "0")[0]["existing_checks"], "desconocidos")


if __name__ == "__main__":
    unittest.main()
