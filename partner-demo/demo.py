"""Runnable partner demo: recorded Taskmarket task + recorded
EvidenceCourt verdict -> deterministic escrow settlement instruction.

Run: python3 demo.py
No funds move, no keys are read, nothing is posted.
"""
import json
from pathlib import Path

from adapter import build_taskmarket_payload, settlement_instruction

HERE = Path(__file__).resolve().parent


def main() -> None:
    task = json.loads((HERE / "data/sample_task.json").read_text())
    verdict = json.loads((HERE / "data/sample_verdict.json").read_text())
    print("== Recorded partner task (Taskmarket) ==")
    print(f"{task['task_ref']}  {task['task_id']}")
    print(f"evaluator {task['evaluator_name']} {task['evaluator']}")
    print(f"escrow {task['escrow_display']}  expiry {task['expiry_utc']}")
    print(f"snapshot: {task['recorded_snapshot']}")
    print("\n== Recorded GenLayer verdict (EvidenceCourt case 1) ==")
    print(f"contract {verdict['contract']}  {verdict['chain']}")
    print(f"verdict {verdict['verdict']}  split_buyer_pct "
          f"{verdict['split_buyer_pct']}  adjudicate tx {verdict['adjudicate_tx']}")
    print("\n== Settlement instruction the escrow would consume ==")
    print(json.dumps(settlement_instruction(task, verdict), indent=2))
    print("\n== Dry-run payload for a new Internet-Court-judged task ==")
    print(json.dumps(build_taskmarket_payload(
        "Deliver a 10-page report file within 3 days.", 1), indent=2))
    print("\nDEMO OK (format proof from recorded evidence; "
          "no payout claimed, nothing posted)")


if __name__ == "__main__":
    main()
