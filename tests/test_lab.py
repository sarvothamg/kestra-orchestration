import json, unittest
from pathlib import Path
from lab import *
from demo import run
DATA=json.loads(Path("examples/fictional_input.json").read_text())
class TestLab(unittest.TestCase):
    def test_blocked(self):
        o=orchestrate(["inventory_valid","network_ready","approval_recorded"],DATA["gates"])
        self.assertEqual(o["status"],"BLOCKED");self.assertEqual(o["execution"],"none")
    def test_ready(self):
        o=orchestrate(["inventory_valid","network_ready","approval_recorded"],dict(DATA["gates"],approval_recorded=True))
        self.assertEqual(o["status"],"READY_FOR_REVIEW")
    def test_fail_closed(self):
        self.assertEqual(len(orchestrate(["inventory_valid","network_ready","approval_recorded"],{})["trace"]),1)
    def test_demo(self):
        before=json.dumps(DATA,sort_keys=True)
        self.assertIsNotNone(run(DATA))
        self.assertEqual(json.dumps(DATA,sort_keys=True),before)
