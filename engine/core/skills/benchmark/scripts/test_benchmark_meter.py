import json
from pathlib import Path
import runpy
import tempfile
import unittest
from unittest.mock import patch

from benchmark_meter import measure

runner = runpy.run_path(str(Path(__file__).with_name("results-benchmark.py")))
usage = dict(input_tokens=100, cached_input_tokens=80, output_tokens=20, reasoning_output_tokens=5)
turn = dict(type="turn.completed", usage=usage)


def snapshot(n):
    return dict(type="event_msg", payload=dict(type="token_count", info=dict(
        total_token_usage={k: v * n for k, v in usage.items()})))


class MeterTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.arm = runner["ARMS"][0]
        self.path = self.root / (self.arm + "-events.jsonl")

    def trace(self, *rows):
        self.path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf8")
        return self.path

    def test_suite_setup(self):
        setup = runner["WindowsSetup"](self.root)
        for index in range(12):
            home = self.root / str(index // 2) / str(index)
            home.mkdir(parents=True)
            setup.activate(home)
            if index == 0:
                (home / ".sandbox").mkdir()
                (home / ".sandbox" / "setup_marker.json").write_text("{}")
                (home / ".sandbox-secrets").mkdir()
                (home / "AGENTS.md").write_text("fixture")
            else:
                self.assertFalse((home / "AGENTS.md").exists())
                self.assertTrue((home / ".sandbox" / "setup_marker.json").exists())
                self.assertTrue((home / ".sandbox-secrets").is_dir())

    def test_cancel_stops_suite(self):
        run = runner["run_suite"]
        base = self.root / "suite"
        (base / "project").mkdir(parents=True)
        pairs = []
        for n, level in enumerate(["low", "mid", "hard"]):
            for i in range(2):
                directory = base / f"{n}-{i}"
                directory.mkdir()
                (directory / "prompt.txt").write_text(level)
                pairs.append(dict(directory=directory.name, difficulty=level))
        manifest = base / "suite.json"
        manifest.write_text(json.dumps(dict(pairs=pairs, model="fixture", reasoning_level="low",
                                            windows_sandbox="elevated", timeout_seconds=30)))
        calls = []

        def cancel(*args):
            calls.append(args[0])
            raise ValueError("Canceled")

        with patch.dict(run.__globals__, EXECUTION=self.root, run_pair=cancel):
            self.assertRaisesRegex(ValueError, "Canceled", run, manifest)
        self.assertEqual(len(calls), 1)
        self.assertFalse((self.root / ".measurement.lock").exists())

    def test_subsets(self):
        values = measure(self.trace(turn))["usage"]
        self.assertEqual((values["total"], values["uncached_total"]), (120, 40))
        self.assertIsNone(values["cache_write"])

    def test_snapshot(self):
        result = measure(self.trace(snapshot(2), snapshot(2), snapshot(3)))
        self.assertEqual(result["repeated_snapshots"], 1)
        self.assertEqual(result["usage"]["total"], 360)
        self.assertEqual(measure(self.path, 2)["usage"]["total"], 120)
        self.assertRaises(ValueError, measure, self.path, 3)

    def test_invalid(self):
        for rows in [[], [turn, turn], [snapshot(2), snapshot(1)], [turn, snapshot(1)],
                     [dict(turn, usage=dict(usage, cached_input_tokens=101))],
                     [dict(turn, usage=dict(usage, total_tokens=125))]]:
            self.assertRaises(ValueError, measure, self.trace(*rows))

    def test_receipt(self):
        evidence = runner["session_evidence"](self.trace(dict(type="thread.started", thread_id="test"), turn))
        path = self.root / (self.arm + "-run.json")
        path.write_text(json.dumps(evidence), encoding="utf8")
        record = dict(arm=self.arm, session_ref=dict(id="test", receipt=path.name))
        read = runner["with_receipt"]
        with patch.dict(read.__globals__, ROOT=self.root, EXECUTION=self.root):
            self.assertEqual(read(record)["usage"]["total"], 120)
            self.assertRaises(ValueError, read, dict(record, usage=dict(total=999)))
            self.trace(turn)
            self.assertRaises(ValueError, read, record)


if __name__ == "__main__":
    unittest.main()
