# EvidenceCourt — GenLayer × Internet Court

**One-liner:** Plain-language promises and two-sided evidence go in;
GenLayer AI validators reach consensus on a verdict and buyer-share
percentage that a partner escrow/payment layer can enforce.

Built by **Prawira97** for the GenLayer Builder program and the
Internet Court: Partner Demo Lab mission.

## Why GenLayer

Delivery disputes are subjective: "the report never arrived" versus
"here is the download link" cannot be settled by deterministic code.
EvidenceCourt puts the judgment inside an Intelligent Contract.
Validators independently run an LLM over the promise and both sides'
evidence and must agree on the verdict label and, within 10 points,
the `split_buyer_pct` before anything is stored.

## What is real, and what is not claimed

- `contracts/evidence_court.py` is a complete GenLayer Intelligent
  Contract (pinned `py-genlayer` runner, `TreeMap` storage,
  `gl.nondet.exec_prompt`, custom leader/validator agreement via
  `gl.vm.run_nondet_unsafe`, storage writes outside the nondet block).
- `demo/index.html` is a static local preview. Its keyword heuristic
  mirrors the flow for presentation only; it is **not** the court.
- Local tests stub the SDK and mock the LLM. They verify logic, not
  live consensus.
- EvidenceCourt has **not yet been deployed**; no on-chain claim is
  made for it until its own Studio Next/Bradbury deploy transaction
  and an adjudication transaction exist.
- Prior evidence, separate from this project: a hello-world contract
  was deployed on Studio Next, contract
  `0x43751bcdf033FB7784A8fEbeA4d934899DaC7B80`, tx
  `0x94fb7c966026c548ba1a2a01d66d30989071280eb900d4c459677a432b262838`.
  That is not EvidenceCourt.

## Contract API

| Method | Type | Purpose |
|---|---|---|
| `create_case(promise, claimant_evidence, respondent_evidence)` | write | Store a case, return its id |
| `adjudicate(case_id)` | write | LLM adjudication under validator agreement; stores verdict |
| `get_case(case_id)` | view | JSON case record |
| `case_count()` | view | Number of cases |

Verdicts: `release` (split 0), `refund` (split 100), `split` (1–99),
`insufficient_evidence` (split 50). Inconsistent verdict/split pairs
are rejected, so the percentage a partner escrow would enforce is
always the one validators agreed on. Evidence is treated as untrusted
data; embedded instructions are explicitly ignored. No funds are held
or moved by this contract.

## Reproduce

```bash
cd genlayer-builder
python3 -m py_compile contracts/evidence_court.py
python3 tests/test_evidence_court.py
python3 -m http.server 8000 --directory demo
# open http://localhost:8000
ffprobe -v error -show_entries format=duration \
  -of csv=p=0 video/evidence-court-demo.mp4
```

Optional, when available: `genvm-lint check contracts/evidence_court.py`.

## Expected outcome

1. Tests print `ALL LOCAL TESTS PASSED`.
2. Demo page loads; **Run demo adjudication** shows a local-preview
   `refund` verdict with `split_buyer_pct: 100` for the default case.
3. Video duration is 40 seconds (≤45s mission limit).
4. After a future testnet deploy: `create_case` then `adjudicate`
   stores a verdict readable via `get_case`.

## Video

`video/evidence-court-demo.mp4` — 40s, 1280×720, silent, showing the
case → validator judgment → agreement → verdict flow. Regenerate with
`python3 video/make_video.py` (requires Pillow + ffmpeg).

## Submission texts

Ready-to-paste drafts for Projects, Intelligent Contracts, Milestones
and Internet Court are in `submissions/`. They contain placeholders
for the public repo URL, website URL, deploy tx and Discord
`builder-wg` role, which must exist before submitting.

## References

- GenLayer docs, Your First Contract:
  https://docs.genlayer.com/developers/intelligent-contracts/first-contract
- Equivalence Principle:
  https://docs.genlayer.com/developers/intelligent-contracts/equivalence-principle
- Non-determinism:
  https://docs.genlayer.com/developers/intelligent-contracts/features/non-determinism
- Collection types:
  https://docs.genlayer.com/developers/intelligent-contracts/types/collections
