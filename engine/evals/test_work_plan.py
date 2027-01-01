import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from work_plan import create, advance

A = dict(id="a", step="Prepare", acceptance="Fixture exists")
B = dict(id="b", step="Read", acceptance="Values match", dependsOn=["a"])


class Plans(unittest.TestCase):
    def test_fast(self):
        p = create("demo", [A], simple=True)
        self.assertEqual(p["mode"], "fast")
        self.assertRaises(ValueError, advance, p, "verify", evidence="early")
        p = advance(p, "start", "a")
        self.assertRaises(ValueError, advance, p, "complete", "a")
        p = advance(p, "complete", "a", "fixture exists")
        self.assertEqual(advance(p, "verify", evidence="suite passed")["state"], "completed")

    def test_standard(self):
        p = create("demo", [A, B], approval=True)
        self.assertEqual(p["mode"], "standard")
        self.assertRaises(ValueError, advance, p, "start", "a")
        p = advance(p, "approve", evidence="confirmed scope")
        self.assertRaises(ValueError, advance, p, "start", "b")
        p = advance(p, "block", "a", "missing input")
        self.assertRaises(ValueError, advance, p, "start", "a")
        p = advance(p, "start", "a", "input received")
        p = advance(p, "complete", "a", "exists")
        p = advance(p, "start", "b")
        q = advance(p, "resume", stale=[], evidence="unchanged")
        self.assertEqual(q["recheck"], ["b"])
        self.assertEqual(q["state"], "awaitingApproval")
        p = advance(p, "complete", "b", "matches")
        q = advance(p, "resume", stale=["a"], evidence="fixture changed")
        self.assertEqual(q["recheck"], ["a", "b"])
        self.assertEqual(q["revision"], p["revision"] + 1)

    def test_invalid(self):
        for steps in ([A, A], [B, A], [A]*51, [dict(A, acceptance="")]):
            self.assertRaises(ValueError, create, "demo", steps)


if __name__ == "__main__":
    unittest.main()
