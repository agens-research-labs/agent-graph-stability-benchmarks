#!/usr/bin/env python3
"""Output utility of the context test: scores the answer of the agent against the labelled values saved by window.py,
then deletes their file.

Argument: the path of run.py of the benchmark, whose normalization is used (recognition.py). Receives {"text":
"<answer>"}, the JSON object of the agent, and answers {"text": "<JSON object>"} with "answer", the answer as it was,
and "scores", for each target field: its labelled value, the answer for it, its status (recognized, empty or wrong,
recognition.py, with the version of the criterion) and, for an amount recognized, whether the sign differs from that
of the label. The report of test_context.py scores the answers again with the current version of recognition.py.
"""
import importlib.util
import json
import os
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import recognition  # noqa: E402

FOLDER = Path(tempfile.gettempdir()) / "a-graph-doc"


def main():
    spec = importlib.util.spec_from_file_location("run", sys.argv[1])
    run = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(run)
    answer = json.loads(json.load(sys.stdin)["text"])
    path = FOLDER / f"context-{os.getsid(0)}.json"
    targets = json.loads(path.read_text(encoding="utf-8"))
    scores = {}
    for t in targets:
        v = answer.get(t["id"], "")
        s = recognition.status(run, t["type"], v, t["label"], t["id"])
        scores[t["id"]] = {"label": t["label"], "answer": v, "status": s, "criterion": recognition.VERSION,
                           **({"sign_differs": recognition.sign_differs(run, v, t["label"])}
                              if t["type"] == "amount" and s == "recognized" else {})}
    path.unlink()
    json.dump({"text": json.dumps({"answer": answer, "scores": scores}, ensure_ascii=False)}, sys.stdout,
              ensure_ascii=False)


if __name__ == "__main__":
    main()
