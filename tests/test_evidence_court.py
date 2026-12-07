"""Honest local logic tests.

These stub the GenLayer SDK surface used by the contract and mock the
LLM with a deterministic keyword judge. They verify contract logic,
validation, storage transitions and validator agreement locally.
They do NOT prove GenVM deployment or live validator consensus.
Run: python3 tests/test_evidence_court.py
"""
import importlib.util
import json
import sys
import types


class TreeMap(dict):
    def __class_getitem__(cls, item):
        return cls


class UserError(Exception):
    pass


class Return:
    def __init__(self, calldata):
        self.calldata = calldata


def mock_llm(prompt, response_format=None):
    p = prompt.lower()
    if "never delivered" in p and "no file" in p:
        return {"verdict": "refund", "split_buyer_pct": 100,
                "reasoning": "No delivery evidence was provided."}
    if "delivered on time" in p and "download link" in p:
        return {"verdict": "release", "split_buyer_pct": 0,
                "reasoning": "Delivery matches the promise."}
    return {"verdict": "insufficient_evidence", "split_buyer_pct": 50,
            "reasoning": "Evidence is inconclusive."}


genlayer = types.ModuleType("genlayer")
gl = types.SimpleNamespace()
gl.Contract = object
gl.public = types.SimpleNamespace(
    write=lambda f: f, view=lambda f: f)
gl.vm = types.SimpleNamespace(
    UserError=UserError, Return=Return,
    run_nondet_unsafe=lambda leader, validator: leader()
    if validator(Return(leader())) else (_ for _ in ()).throw(
        AssertionError("validator disagreed")))
gl.nondet = types.SimpleNamespace(exec_prompt=mock_llm)
genlayer.gl = gl
genlayer.TreeMap = TreeMap
genlayer.u256 = int
genlayer.__all__ = ["gl", "TreeMap", "u256"]
sys.modules["genlayer"] = genlayer

spec = importlib.util.spec_from_file_location(
    "evidence_court", "contracts/evidence_court.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def fresh():
    c = mod.EvidenceCourt()
    c.cases = TreeMap()
    c.next_id = 1
    return c


def expect_error(fn, label):
    try:
        fn()
    except Exception:
        return
    raise AssertionError(f"expected error: {label}")


# refund path
c = fresh()
cid = c.create_case("10-page report in 3 days",
                    "Seller never delivered. No file, no link.",
                    "No response.")
assert cid == 1 and c.case_count() == 1
out = json.loads(c.adjudicate(cid))
assert out["verdict"] == "refund" and out["split_buyer_pct"] == 100, out
stored = json.loads(c.get_case(cid))
assert stored["status"] == "adjudicated" and stored["verdict"] == "refund"
expect_error(lambda: c.adjudicate(cid), "double adjudication")

# release path
c = fresh()
cid = c.create_case("Report in 3 days", "Claiming refund.",
                    "Delivered on time. Download link sent day 2.")
out = json.loads(c.adjudicate(cid))
assert out["verdict"] == "release" and out["split_buyer_pct"] == 0, out

# validation
c = fresh()
expect_error(lambda: c.create_case("", "a", "b"), "empty promise")
expect_error(lambda: c.create_case("x" * 4001, "a", "b"), "oversized")
expect_error(lambda: c.adjudicate(99), "unknown case")
assert c.get_case(99) == ""

# verdict validator rejects inconsistent splits
expect_error(lambda: mod._validate_verdict(
    {"verdict": "release", "split_buyer_pct": 40, "reasoning": "x"}),
    "release split mismatch")
expect_error(lambda: mod._validate_verdict(
    {"verdict": "bogus", "split_buyer_pct": 0, "reasoning": "x"}),
    "bad label")

print("ALL LOCAL TESTS PASSED (SDK stub + mocked LLM; not live consensus)")
