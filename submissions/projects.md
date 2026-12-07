# Projects submission — EvidenceCourt
Name: EvidenceCourt
Tag: Internet Court / AI adjudication
One-liner: Plain-language promises and two-sided evidence go in; GenLayer AI validators reach consensus on a verdict and buyer-share percentage a partner escrow can enforce.
Description: EvidenceCourt is a GenLayer Intelligent Contract plus static demo. A claimant files a promise and both sides' evidence; validators independently run an LLM and must agree on verdict (release/refund/split/insufficient_evidence) and split_buyer_pct within 10 points before the result is stored. Evidence is untrusted data; inconsistent verdict/split pairs are rejected. No funds are held by the contract.
Instructions: Open the demo, run the default case, then read contracts/evidence_court.py and run python3 tests/test_evidence_court.py.
Expected outcome: Local preview shows refund/100 for the default case; tests pass; after testnet deploy, create_case + adjudicate stores a verdict readable via get_case.
Website: https://prawira97.github.io/evidence-court-genlayer/
Evidence (GitHub repository): https://github.com/Prawira97/evidence-court-genlayer
