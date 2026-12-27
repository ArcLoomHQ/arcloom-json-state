"""An interchangeable state store backed by one local snapshot per run."""

import json
from dataclasses import asdict
from pathlib import Path

from arcloom.contracts import Failure, Feedback, LinkedObservation, Observation, State, Task
from arcloom.observability import ExecutionRecord
from arcloom.services import StateStore


class JsonState:
    def __init__(self, path: Path) -> None:
        self.path = path

    def load(self) -> State:
        data = json.loads(self.path.read_text(encoding="utf-8"))
        history = []
        for record in data["history"]:
            entry = record["entry"]
            if record["kind"] == "feedback":
                history.append(Feedback(entry["message"]))
            else:
                failure = Failure(**entry["failure"]) if entry["failure"] is not None else None
                kind = LinkedObservation if "call_id" in entry else Observation
                history.append(kind(**{**entry, "failure":failure}))
        records = tuple(ExecutionRecord(**{**row, "hooks": tuple(row["hooks"])})
                        for row in data.get("records", ()))
        return State(Task(**data["task"]), tuple(history), records)

    def save(self, state: State) -> None:
        history = [
            {"kind": "feedback" if isinstance(entry, Feedback) else "observation", "entry": asdict(entry)}
            for entry in state.history
        ]
        payload = {"task": asdict(state.task), "history": history,
                   "records": [asdict(record) for record in state.records]}
        temporary = self.path.with_suffix(".tmp")
        temporary.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        temporary.replace(self.path)


class JsonStateStore:
    name = "json-snapshot@1"

    def __init__(self, directory: Path) -> None:
        self.directory = directory
        self.directory.mkdir(parents=True, exist_ok=True)

    def __call__(self, run_id: str, task: Task) -> StateStore:
        store = JsonState(self.directory / f"{run_id}.json")
        store.save(State(task))
        return store
