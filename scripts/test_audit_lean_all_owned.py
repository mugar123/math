"""The name parser and the generated Lean audit must agree on required names."""
import unittest

import audit_lean_all_owned as audit


class RequiredNames(unittest.TestCase):
    def test_subscripted_names_survive_both_stages(self):
        names = ["JointEntropy.Physical.B₃_pos", "JointEntropy.Physical.B₃_le_B",
                 "A.b₀₉'", "A.a''", "A.b3", "A.b₃"]
        body = ", ".join(chr(96) + name for name in names)
        self.assertEqual(audit._names(body), names)
        self.assertIn(f"#[{body}]", audit.audit_source(["Conjectures.Smoke"], names, []))

    def test_invalid_or_repeated_names_still_fail(self):
        for body in ["`A.B₃, `A.B₃", "`A..C", "`A.B₃ + 1", "`A.₃", "`A.B₃]"]:
            with self.subTest(body=body), self.assertRaises(ValueError):
                audit._names(body)
        with self.assertRaises(ValueError):
            audit.audit_source([], ["A.B₃", "A.B₃"], [])
        with self.assertRaises(ValueError):
            audit.audit_source(["Conjectures.B₃"], [], [])
        with self.assertRaises(ValueError):
            audit.audit_source([], [], [], allowed=["Quot.soun₃d"])
