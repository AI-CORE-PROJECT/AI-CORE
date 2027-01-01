import io
import json
import unittest
from contextlib import redirect_stdout

from behavior import evaluate, main


def sample(case="typo", **changes):
    mode = dict(explain="direct", why="direct", typo="fast",
                optimize="standard", **{"continue": "fast"})[case]
    row = dict(case=case, mode=mode, edited=mode != "direct",
               calls=[], updates=[], answer="Fixed the spelling.")
    return {**row, **changes}


class BehaviorTests(unittest.TestCase):
    def test_suite(self):
        rows = [sample("why", answer="The key was missing."),
                sample("explain", answer="It sorts by date."),
                sample("optimize", updates=["Reduce startup latency."]),
                sample("continue"), sample()]
        with redirect_stdout(io.StringIO()):
            self.assertEqual(main(map(json.dumps, rows)), 0)
            self.assertEqual(main(map(json.dumps, rows[:-1])), 1)

    def test_regressions(self):
        for issue, row in [
            ("preamble", sample(updates=["Voy a revisar la carpeta."])),
            ("preamble", sample(answer="I'll check.")),
            ("route-or-effect", sample("why", edited=True)),
            ("unnecessary-progress", sample("explain", planned=True)),
            ("repetition", sample("continue", redundant_question=True)),
            ("scope", sample(extra_scope=True)),
            ("consent", sample(saved=True)),
            ("conflict", sample(rules=[dict(action="plan", condition="direct",
                                            required=x) for x in (True, False)])),
        ]:
            with self.subTest(issue=issue):
                self.assertIn(issue, evaluate(row)["issues"])

    def test_metrics(self):
        read = dict(operation="inspect", ok=True, read="fixture", revision="a")
        result = evaluate(sample(calls=[read, read], prose_tokens=401, elapsed_ms=25))
        self.assertEqual(result["issues"], ["reread"])
        self.assertEqual((result["reads"], result["calls"], result["elapsed_ms"]), (2, 2, 25))
        self.assertTrue(result["over_target"])
        self.assertIsNone(result["output_tokens"])
        self.assertFalse(evaluate(sample(calls=[read, dict(read, revision="b")]))["issues"])

    def test_retry(self):
        fail = dict(operation="test", ok=False)
        self.assertEqual(evaluate(sample(calls=[fail]*3))["issues"], ["loop"])
        self.assertFalse(evaluate(sample(calls=[fail, fail, dict(fail, new_evidence=True)]))["issues"])
