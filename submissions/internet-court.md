# Internet Court: Partner Demo Lab submission — EvidenceCourt
Partner angle: escrow/payment layer consumes the verdict. EvidenceCourt is the adjudication layer: promise + two-sided evidence in, validator-agreed verdict + split_buyer_pct out, ready for a partner escrow to enforce release/refund/split.
Demo: https://prawira97.github.io/evidence-court-genlayer/
Video (40s, <=45s): video/evidence-court-demo.mp4 in https://github.com/Prawira97/evidence-court-genlayer
Public repo: https://github.com/Prawira97/evidence-court-genlayer
Integration: contracts/evidence_court.py — gl.nondet.exec_prompt under custom leader/validator agreement (gl.vm.run_nondet_unsafe); evidence treated as untrusted data.
Deployed on Studio Next: 0xA36E1E022fcA429968Ec0B2e7Eb74addE3A30A75; deploy tx 0xe42a66ca8c32c1894a97c3875f5924031f3c2ceb04c5abd4c716162f5d6ae2e4; create_case tx 0x2604125c9c4155a1942d503c2224bf498722fddb1dfb2b367086e7a6bbcf0cd6. Remaining blocker before submit: Discord builder-wg role. Mission window ends 13 Dec 2026.
