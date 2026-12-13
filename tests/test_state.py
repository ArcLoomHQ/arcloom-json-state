import tempfile
import unittest
from pathlib import Path

from arcloom.contracts import Failure, Feedback, Observation, State, Task
from arcloom_json_state import JsonState, JsonStateStore


class SnapshotTests(unittest.TestCase):
    def test_roundtrip_and_run_isolation(self):
        task = Task("id", "Lookup")
        history = (Observation("lookup", failure=Failure("timeout", True)), Feedback("Retry"))
        with tempfile.TemporaryDirectory() as directory:
            factory = JsonStateStore(Path(directory))
            store = factory("first", task)
            store.save(State(task, history))
            self.assertEqual(factory("second", task).load(), State(task))
            self.assertEqual(JsonState(Path(directory) / "first.json").load(), State(task, history))
