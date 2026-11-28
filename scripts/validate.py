import hashlib
import itertools
import json
import math
import re
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FAMILIES = ["minimum", "sum_slot", "remaining_budget", "priority", "proximity", "route_slot"]
VARIANTS = ["complete", "lower_bound", "two_choices", "missing_else", "input_hole", "contradiction", "vacuous", "different_intent"]
RUST_EXPRESSIONS = {
    "minimum": "(if x <= y { x } else { y })",
    "sum_slot": "((x + y) % 9)",
    "remaining_budget": "(if (x - y) >= 0 { (x - y) } else { 0 })",
    "priority": "(if x >= y { x } else { y })",
    "proximity": "(8 - (if (x - y) >= 0 { (x - y) } else { -(x - y) }))",
    "route_slot": "((((2 * x) + (3 * y)) + 6) % 9)",
}


def check_source(case, text):
    f = RUST_EXPRESSIONS[case["family"]]
    alt = f"(({f} + 1) % 9)"
    body = {
        "complete": f"r == {f};", "lower_bound": f"r >= {f};",
        "two_choices": f"r == {f} || r == {alt};", "missing_else": f"if x > 0 {{ r == {f}; }}",
        "input_hole": f"!(x == 4 && y == 4); r == {f};",
        "contradiction": f"r == {f}; r == {alt};", "vacuous": f"r == {f};",
        "different_intent": f"r == {alt};",
    }[case["variant"]]
    extra = "#[requires(x < 0)]" if case["variant"] == "vacuous" else ""
    expected = f"""use djinn::djinn; djinn! {{
        #[requires(0 <= x && x <= 8 && 0 <= y && y <= 8)] {extra}
        pub fn {case['id']}(x: i32, y: i32) -> r: i32 {{ 0 <= r && r <= 8; {body} }} }}"""
    assert re.sub(r"\s+", "", text) == re.sub(r"\s+", "", expected), case["id"]


def intended(family, x, y):
    functions = {
        "minimum": lambda: min(x, y), "sum_slot": lambda: (x + y) % 9,
        "remaining_budget": lambda: max(x - y, 0), "priority": lambda: max(x, y),
        "proximity": lambda: 8 - abs(x - y), "route_slot": lambda: (2 * x + 3 * y + 6) % 9,
    }
    return functions[family]()


def permitted(family, variant, x, y):
    if variant == "vacuous":
        return None
    value = intended(family, x, y)
    if variant == "lower_bound":
        return list(range(value, 9))
    if variant == "two_choices":
        return sorted([value, (value + 1) % 9])
    if variant == "missing_else" and x == 0:
        return list(range(9))
    if variant == "contradiction" or (variant == "input_hole" and x == y == 4):
        return []
    return [(value + 1) % 9 if variant == "different_intent" else value]


def exhaustive(family, variant):
    rows = [{"x": x, "y": y, "outputs": permitted(family, variant, x, y),
             "intended": intended(family, x, y)} for x in range(9) for y in range(9)]
    legal = [row for row in rows if row["outputs"] is not None]
    witnesses = [(row["x"], row["y"], a, b) for row in legal
                 for a, b in itertools.combinations(row["outputs"], 2)]
    minimum = min(witnesses, key=lambda w: (sum(w), w)) if witnesses else None
    return {
        "pre_feasible": bool(legal), "consistent": any(r["outputs"] for r in legal),
        "exists": all(r["outputs"] for r in legal), "unique": all(len(r["outputs"]) <= 1 for r in legal),
        "intention_agrees": all(r["outputs"] == [r["intended"]] for r in legal) if legal else None,
        "minimum": list(minimum) if minimum else None, "rows": rows,
    }


def native_witness(line):
    values = re.fullmatch(r"(?:counterexample|another): x = (\d+), y = (\d+)  admits both  r = (\d+)   and also   r = (\d+)", line)
    assert values, line
    x, y, a, b = map(int, values.groups())
    return [x, y, min(a, b), max(a, b)]


def check_native(case, run, oracle):
    report = run["native"]["report"]
    assert len(report["decls"]) == 1
    decl = report["decls"][0]
    assert decl["name"] == case["id"] and decl["kind"] == "func"
    checks = {c["label"]: c["status"] for c in decl["checks"]}
    incomplete = sum(c["kind"] in {"unsupported", "inconclusive"} for c in checks.values())
    total = sum(c["kind"] not in {"not_applicable", "skipped"} for c in checks.values())
    assert report["incomplete"] == incomplete and report["checks"] == total
    assert report["all_ok"] == all(c["kind"] != "problem" for c in checks.values())
    if not oracle["pre_feasible"]:
        assert list(checks) == ["preconditions"] and checks["preconditions"]["kind"] == "unsupported"
        return [], incomplete
    assert set(checks) == {"consistency", "existence", "unambiguity", "well-formedness"}
    expected = {"consistency": (oracle["consistent"], "CONTRADICTION"),
                "existence": (oracle["exists"], "NO OUTPUT FOR SOME INPUT"),
                "unambiguity": (oracle["unique"], "AMBIGUOUS")}
    for label, (okay, what) in expected.items():
        actual = checks[label]
        if actual["kind"] in {"unsupported", "inconclusive"}:
            continue
        assert actual["kind"] == ("ok" if okay else "problem"), (case["id"], label, actual, oracle)
        if not okay:
            assert actual["what"] == what
    assert checks["well-formedness"]["kind"] in {"not_applicable", "ok", "inconclusive", "unsupported"}
    witnesses = []
    if checks["unambiguity"]["kind"] == "problem":
        witnesses = [native_witness(line) for line in checks["unambiguity"]["examples"]]
        assert 1 <= len(witnesses) <= 3
        for x, y, a, b in witnesses:
            assert 0 <= x <= 8 and 0 <= y <= 8 and a < b
            allowed = permitted(case["family"], case["variant"], x, y)
            assert allowed is not None and a in allowed and b in allowed
    if checks["existence"]["kind"] == "problem":
        for line in checks["existence"]["examples"]:
            match = re.fullmatch(r"(?:counterexample|another): x = (\d+), y = (\d+)  \(the precondition holds, no output satisfies the relation\)", line)
            assert match, line
            x, y = map(int, match.groups())
            assert 0 <= x <= 8 and 0 <= y <= 8 and permitted(case["family"], case["variant"], x, y) == []
    return witnesses, incomplete


def validate(root=ROOT, write=True):
    freeze = json.loads((root / "analysis/freeze.json").read_text())
    for path, expected in freeze["files"].items():
        assert hashlib.sha256((root / path).read_bytes()).hexdigest() == expected, path
    bundle = json.loads((root / "fixtures/cases.json").read_text())
    cases = bundle["cases"]
    assert bundle["domain"] == [0, 8] and bundle["schema"] == 1
    assert [(c["family"], c["variant"]) for c in cases] == list(itertools.product(FAMILIES, VARIANTS))
    runs = [json.loads(line) for line in (root / "results/runs.jsonl").read_text().splitlines()]
    assert len(runs) == 48 and [r["id"] for r in runs] == [c["id"] for c in cases]
    env = json.loads((root / "results/environment.json").read_text())
    assert env["freeze_commit"] == freeze["commit"]
    for key, value in freeze["native"].items():
        assert env["native"][key] == value, key
    assert env["bounds"] == {"max_len": 4, "int_bound": 8, "max_examples": 20, "timeout_ms": 10000}
    checked, eligible, unknown, incompletes = [], [], [], 0
    witness_count = 0
    for case, run in zip(cases, runs, strict=True):
        assert case["id"] == f"{case['family']}__{case['variant']}"
        assert case["split"] == ("dev" if case["family"] in FAMILIES[:2] else "test")
        expected_sha = hashlib.sha256((root / "fixtures/specs" / f"{case['id']}.rs").read_bytes()).hexdigest()
        assert run["source_sha256"] == case["source_sha256"] == expected_sha
        check_source(case, (root / "fixtures/specs" / f"{case['id']}.rs").read_text())
        oracle = exhaustive(case["family"], case["variant"])
        witnesses, incomplete = check_native(case, run, oracle)
        incompletes += incomplete
        witness_count += len(witnesses)
        ext = run["extension"]
        assert ext["calls"] and all(c["status"] in {"sat", "unsat", "unknown"} and math.isfinite(c["elapsed_ms"]) and c["elapsed_ms"] >= 0 for c in ext["calls"])
        assert all(math.isfinite(v) and v >= 0 for v in [run["native"]["elapsed_ms"], ext["elapsed_ms"]])
        assert sum(c["elapsed_ms"] for c in ext["calls"]) <= ext["elapsed_ms"]
        if ext["status"] == "unknown":
            unknown.append(case["id"])
            assert ext["witness"] is None and any(c["status"] == "unknown" for c in ext["calls"])
        elif oracle["minimum"] is None:
            assert ext["status"] == "no_witness" and ext["witness"] is None
            assert ext["calls"][-1]["status"] == "unsat"
        else:
            assert ext["status"] == "optimal" and ext["witness"] == oracle["minimum"]
            assert ext["cost"] == sum(oracle["minimum"])
            assert ext["calls"][-1]["status"] == "sat"
        best = min(witnesses, key=lambda w: (sum(w), w)) if witnesses else None
        item = {"id": case["id"], "oracle": oracle, "native_witnesses": witnesses,
                "native_best": best, "native_first": witnesses[0] if witnesses else None,
                "extension": ext, "native_ms": run["native"]["elapsed_ms"], "incomplete": incomplete}
        checked.append(item)
        if case["split"] == "test" and oracle["minimum"] is not None and best is not None and ext["status"] == "optimal":
            eligible.append({"id": case["id"], "delta": sum(best) - ext["cost"],
                             "first_delta": sum(witnesses[0]) - ext["cost"]})
    released = json.loads((root / "results/released-examples.json").read_text())
    assert released["source_sha256"] == hashlib.sha256((root / "fixtures/released-broken.rs").read_bytes()).hexdigest()
    expected_release = {"max_ambiguous": ("unambiguity", "AMBIGUOUS"), "abs_partial": ("existence", "NO OUTPUT FOR SOME INPUT"),
                        "sorted_offbyone": ("well-formedness", "ILL-FORMED"), "max_pos": ("ensures 0", "ENSURES VIOLATED"),
                        "two_values": ("consistency", "CONTRADICTION"), "clamp_ok": None}
    declarations = released["native"]["report"]["decls"]
    assert [d["name"] for d in declarations] == list(expected_release)
    for decl in declarations:
        statuses = {c["label"]: c["status"] for c in decl["checks"]}
        expected = expected_release[decl["name"]]
        if expected:
            label, what = expected
            assert statuses[label]["kind"] == "problem" and statuses[label]["what"] == what, decl
        else:
            assert all(s["kind"] in {"ok", "not_applicable"} for s in statuses.values()), decl
    summary = {"cases": len(cases), "dev_cases": 16, "test_cases": 32, "relation_rows": 48 * 81,
               "output_membership_decisions": 48 * 81 * 9, "native_witnesses_checked": witness_count,
               "native_incomplete_checks": incompletes, "extension_unknown": unknown, "expected_primary": 12,
               "primary_n": len(eligible), "primary": eligible,
               "wins": sum(e["delta"] > 0 for e in eligible), "ties": sum(e["delta"] == 0 for e in eligible),
               "losses": sum(e["delta"] < 0 for e in eligible),
               "median_delta": statistics.median(e["delta"] for e in eligible) if eligible else None,
               "native_ms": sum(c["native_ms"] for c in checked), "extension_ms": sum(c["extension"]["elapsed_ms"] for c in checked),
               "released_examples": 6, "differences": 0, "freeze_files_checked": len(freeze["files"])}
    payload = {"summary": summary, "cases": checked}
    if write:
        (root / "results/validated.json").write_text(json.dumps(payload, indent=2, allow_nan=False) + "\n")
        print(json.dumps(summary, indent=2))
    return payload


if __name__ == "__main__":
    validate()
