import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from arcloom import Profile, ToolAccess
from arcloom.contracts import Reply, Task, Tool, ToolCall, ToolSpec
from arcloom_json_state import JsonState, JsonStateStore


class Read:
    name = "read"

    def run(self, session):
        session.call_tool(ToolCall("read", {}))
        return Reply("done")


class Records(unittest.TestCase):
    def test_rejected_call_survives_reopen_and_old_history_has_no_inferred_records(self):
        with TemporaryDirectory() as folder:
            profile = Profile("app", loop=Read(), access=ToolAccess(allow=()),
                              tools=(Tool(ToolSpec("read", "", ()), "1", lambda a, i: self.fail()),),
                              state_store=JsonStateStore(Path(folder)))
            result = profile.build().run(Task("t", "x"))
            path = Path(folder) / (result.run_id + ".json")
            state = JsonState(path).load()
            fact, = state.records
            self.assertEqual(fact.run_id, result.run_id)
            self.assertEqual((fact.failure_code, fact.attempts), ("tool_forbidden", 0))
            payload = json.loads(path.read_text(encoding="utf-8"))
            del payload["records"]
            path.write_text(json.dumps(payload), encoding="utf-8")
            old = JsonState(path).load()
            self.assertEqual(old.records, ())
            self.assertEqual(old.history, state.history)
