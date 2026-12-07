# Intelligent Contracts submission — EvidenceCourt
Title: EvidenceCourt — AI adjudication with validator agreement
Description: Intelligent Contract adjudicating delivery disputes from a plain-language promise and two-sided evidence. Uses pinned py-genlayer runner, TreeMap storage, gl.nondet.exec_prompt inside a nondet block, and a custom leader/validator pair via gl.vm.run_nondet_unsafe requiring the same verdict label and split_buyer_pct within 10 points. Storage writes happen after consensus. Verdict/split consistency is enforced (release=0, refund=100, insufficient_evidence=50).
Source contract: contracts/evidence_court.py in https://github.com/Prawira97/evidence-court-genlayer
Evidence URL: https://explorer-studio-dev.genlayer.com/address/0xA36E1E022fcA429968Ec0B2e7Eb74addE3A30A75 (deploy tx 0xe42a66ca8c32c1894a97c3875f5924031f3c2ceb04c5abd4c716162f5d6ae2e4; create_case tx 0x2604125c9c4155a1942d503c2224bf498722fddb1dfb2b367086e7a6bbcf0cd6)
