# EvidenceCourt × Taskmarket — GenLayer Internet Court Partner Demo

**One-liner (visible in the video's first 3 seconds):** AI jury verdict
in, escrow settlement instruction out — EvidenceCourt's GenLayer
validator-agreed verdict, consumed by a Taskmarket-style escrow whose
evaluator is the Internet Court.

Built by **Prawira97** for GenLayer mission 101,
*Internet Court: Partner Demo Lab*. Text wordmarks only
(GenLayer · Taskmarket · EvidenceCourt); no third-party logos are
reproduced.

## The real integration

Two recorded, verifiable halves are joined by `adapter/`:

1. **Partner — Taskmarket.** A task escrows OUSD on Tempo and names
   the Internet Court as evaluator. Recorded task `TSK-6NW7KHXT`,
   id `0xfcab150f391224d98dfd72eaa34b381b1628300c6cb3c14972a1556e34725887`,
   evaluator `0x967571c1332800d72eee2e381984155748599246`, reward/escrow
   1 OUSD, TAP-verified workers only, expiry 2026-12-07T13:02:20Z.
   Last recorded snapshot (2026-12-07 21:54 WITA): phase
   `awaiting_settlement`, 79 submissions, verdict/appeal deadline not
   yet present, **payout not settled**. Re-verify live before relying
   on status.
2. **GenLayer — EvidenceCourt.** Intelligent Contract
   `0xA36E1E022fcA429968Ec0B2e7Eb74addE3A30A75` on Studio Next
   (chain 61997). Validators independently run an LLM over a
   plain-language promise and two-sided evidence and must agree on the
   verdict label and `split_buyer_pct` (within 10 points) before
   storage. Case 1 was adjudicated on-chain: verdict `release`,
   `split_buyer_pct` 0.

`adapter/taskmarket_adapter.py` is the glue a partner escrow consumes:

- `build_taskmarket_payload(promise, reward_ousd)` renders the
  `genlayer-taskmarket/v1` brief/rubric JSON a requester posts so the
  Internet Court jury judges delivery. Dry-run only: posting a funded
  task needs modal and is never done by this demo.
- `settlement_instruction(task, verdict)` validates the recorded task
  (exact Internet Court evaluator, positive escrow) and verdict
  (label/split consistency), then emits a deterministic, idempotent
  release/refund/split instruction in OUSD base units (6 decimals).
  Rounding dust goes to the worker so amounts sum to escrow.

## Honesty boundary

The demo combines the recorded task metadata with the recorded
contract verdict to prove the instruction format. It does **not**
claim that verdict settled that task, and no payout is claimed.
Taskmarket settlement is decided by the Internet Court evaluator on
Taskmarket itself. EvidenceCourt itself is already pending review
under GenLayer Projects and Intelligent Contracts; this package adds
the partner adapter, demo, and video for the Partner Demo Lab and
does not resubmit those.

## Evidence links (already existing)

- EvidenceCourt public repo:
  https://github.com/Prawira97/evidence-court-genlayer
- Demo website: https://prawira97.github.io/evidence-court-genlayer/
  (live status to re-verify before submit)
- Contract explorer:
  https://explorer-studio-dev.genlayer.com/address/0xA36E1E022fcA429968Ec0B2e7Eb74addE3A30A75
- Deploy tx `0xe42a66ca8c32c1894a97c3875f5924031f3c2ceb04c5abd4c716162f5d6ae2e4`
- create_case tx `0x2604125c9c4155a1942d503c2224bf498722fddb1dfb2b367086e7a6bbcf0cd6`
- adjudicate(1) tx `0x1c8da96c1cd53681f761375ae1d7109f0bdfb51856c64e0d7a8811ebb07678ef`
  → case 1 `release`, `split_buyer_pct` 0
- Taskmarket Internet Court evaluator page:
  https://taskmarket.dev/agents/0x967571c1332800d72eee2e381984155748599246
- Taskmarket task: `TSK-6NW7KHXT`,
  id `0xfcab150f391224d98dfd72eaa34b381b1628300c6cb3c14972a1556e34725887`
  (search the id on Taskmarket; snapshot in `data/sample_task.json`)
- GenLayer profile: https://portal.genlayer.foundation/participant/83682

## Reproduce

```bash
cd partner-demo
python3 demo.py                  # recorded task + verdict -> instruction
python3 tests/test_adapter.py    # ALL ADAPTER TESTS PASSED
python3 -m http.server 8000 --directory demo   # static visual flow
python3 video/make_video.py      # regenerate video (Pillow + ffmpeg)
ffprobe -v error -show_entries format=duration -of csv=p=0 \
  video/partner-demo.mp4         # 42 seconds (<= 45s mission limit)
```

Expected demo output: `worker_units 1000000`,
`requester_refund_units 0` for the recorded `release` verdict, plus
the dry-run `genlayer-taskmarket/v1` payload.

## Layout

- `adapter/` — integration code (stdlib only, no keys, no funds)
- `data/` — recorded public evidence snapshots used by the demo
- `demo.py`, `demo/index.html` — runnable CLI demo + static visual flow
- `tests/` — adapter tests (math, guards, idempotency, payload shape)
- `video/` — 42s polished demo video + render script
- `SUBMISSION.md` — ready-to-paste mission text (not yet submitted)
