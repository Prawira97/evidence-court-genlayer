"""Adapter tests. Run: python3 tests/test_adapter.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from adapter import build_taskmarket_payload, settlement_instruction  # noqa: E402
from adapter.taskmarket_adapter import INTERNET_COURT_EVALUATOR  # noqa: E402

HERE = Path(__file__).resolve().parents[1]
task = json.loads((HERE / "data/sample_task.json").read_text())
verdict = json.loads((HERE / "data/sample_verdict.json").read_text())


def expect_error(fn, label):
    try:
        fn()
    except ValueError:
        return
    raise AssertionError(f"expected ValueError: {label}")


# recorded evidence: release pays the worker the full 1 OUSD escrow
out = settlement_instruction(task, verdict)
assert out["worker_units"] == 1_000_000, out
assert out["requester_refund_units"] == 0, out
assert out["evaluator"] == INTERNET_COURT_EVALUATOR
# idempotent: same inputs, same key
assert settlement_instruction(task, verdict)["idempotency_key"] == \
    out["idempotency_key"]

# refund / split / insufficient math, dust sums to escrow
for label, split, worker in [("refund", 100, 0), ("split", 30, 700_000),
                             ("insufficient_evidence", 50, 500_000)]:
    o = settlement_instruction(task, {"verdict": label,
                                      "split_buyer_pct": split})
    assert o["worker_units"] == worker, o
    assert o["worker_units"] + o["requester_refund_units"] == 1_000_000

odd = dict(task, escrow_units=999_999)
o = settlement_instruction(odd, {"verdict": "split", "split_buyer_pct": 33})
assert o["worker_units"] + o["requester_refund_units"] == 999_999

# guards: wrong evaluator, inconsistent verdict, bad escrow/id
expect_error(lambda: settlement_instruction(
    dict(task, evaluator="0x" + "0" * 40), verdict), "wrong evaluator")
expect_error(lambda: settlement_instruction(
    task, {"verdict": "release", "split_buyer_pct": 40}), "inconsistent")
expect_error(lambda: settlement_instruction(
    dict(task, escrow_units=0), verdict), "zero escrow")
expect_error(lambda: settlement_instruction(
    dict(task, task_id="TSK-6NW7KHXT"), verdict), "bad task id")

# dry-run payload shape matches genlayer-taskmarket/v1
p = build_taskmarket_payload("Deliver the report.", 1)
assert p["version"] == "genlayer-taskmarket/v1"
assert p["rewardUnits"] == "1000000"
assert p["evaluator"] == INTERNET_COURT_EVALUATOR
assert p["milestones"][0]["awardUnits"] == "1000000"
expect_error(lambda: build_taskmarket_payload("", 1), "empty promise")
expect_error(lambda: build_taskmarket_payload("x", 0), "zero reward")

print("ALL ADAPTER TESTS PASSED")
