import sys
from pathlib import Path

import z3

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from study import minimize
from validate import exhaustive, native_witness


def test_numeric_minimum_and_output_orientation():
    case = {"expression": ["add", "x", "y"], "variant": "missing_else"}
    result = minimize(case)
    assert result["status"] == "optimal" and result["witness"] == [0, 0, 0, 1]
    assert result["cost"] == 1
    assert native_witness("counterexample: x = 2, y = 3  admits both  r = 8   and also   r = 4") == [2, 3, 4, 8]


def test_empty_domain_and_missing_output_are_distinct():
    vacuous = exhaustive("minimum", "vacuous")
    hole = exhaustive("minimum", "input_hole")
    assert not vacuous["pre_feasible"] and vacuous["exists"]
    assert hole["pre_feasible"] and not hole["exists"] and hole["consistent"] and hole["unique"]


def test_unique_does_not_certify_intent():
    oracle = exhaustive("priority", "different_intent")
    assert oracle["pre_feasible"] and oracle["exists"] and oracle["unique"]
    assert not oracle["intention_agrees"]


def test_unknown_does_not_return_a_witness(monkeypatch):
    monkeypatch.setattr(z3.Solver, "check", lambda self: z3.unknown)
    result = minimize({"expression": "x", "variant": "two_choices"})
    assert result["status"] == "unknown" and result["witness"] is None


def test_no_ambiguity_is_not_an_implementation_proof():
    result = minimize({"expression": "x", "variant": "complete"})
    assert result["status"] == "no_witness" and result["witness"] is None
