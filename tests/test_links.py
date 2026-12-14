import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from arcloom.contracts import Task, State, LinkedObservation
from arcloom_json_state import JsonStateStore


class Links(unittest.TestCase):
    def test_keep_call_and_arguments(self):
        with TemporaryDirectory() as folder:
            task = Task("x","hello")
            store = JsonStateStore(Path(folder))("r",task)
            row = LinkedObservation("get",{"ok":True},None,"test","get",{"key":"a"})
            store.save(State(task,(row,)))
            self.assertEqual(store.load().history, (row,))
