import hashlib
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def predicate(family, variant, x, y, r):
    if family == "minimum":
        f = x if x <= y else y
    elif family == "sum_slot":
        f = (x + y) % 9
    elif family == "remaining_budget":
        f = x - y if x >= y else 0
    elif family == "priority":
        f = x if x >= y else y
    elif family == "proximity":
        f = 8 - (x - y if x >= y else y - x)
    elif family == "route_slot":
        f = (2 * x + 3 * y + 6) % 9
    else:
        raise ValueError(family)
    if not (0 <= x <= 8 and 0 <= y <= 8 and 0 <= r <= 8) or variant == "vacuous":
        return False
    if variant == "lower_bound":
        return r >= f
    if variant == "two_choices":
        return r == f or r == (f + 1) % 9
    if variant == "missing_else":
        return x <= 0 or r == f
    if variant == "input_hole":
        return (x != 4 or y != 4) and r == f
    if variant == "contradiction":
        return r == f and r == (f + 1) % 9
    if variant == "different_intent":
        return r == (f + 1) % 9
    if variant == "complete":
        return r == f
    raise ValueError(variant)


def audit(root=ROOT):
    fixtures = json.loads((root / "fixtures/cases.json").read_text())["cases"]
    results = json.loads((root / "results/validated.json").read_text())
    assertions = 0
    minimum_assertions = 0
    for fixture, case in zip(fixtures, results["cases"], strict=True):
        assert fixture["id"] == case["id"]
        rows = []
        for x in range(9):
            for y in range(9):
                row = next(row for row in case["oracle"]["rows"] if row["x"] == x and row["y"] == y)
                outputs = []
                for r in range(9):
                    value = predicate(fixture["family"], fixture["variant"], x, y, r)
                    assert value == (row["outputs"] is not None and r in row["outputs"]), (fixture["id"], x, y, r)
                    assertions += 1
                    if value:
                        outputs.append(r)
                rows.append((x, y, outputs))
        witnesses = [(x, y, a, b) for x, y, values in rows for a, b in itertools.combinations(values, 2)]
        minimum = min(witnesses, key=lambda w: (sum(w), w)) if witnesses else None
        assert case["oracle"]["minimum"] == (list(minimum) if minimum else None)
        if case["extension"]["status"] != "unknown":
            assert case["extension"]["witness"] == (list(minimum) if minimum else None)
        minimum_assertions += 1
    measured_rows = []
    for case in results["cases"]:
        fixture = next(c for c in fixtures if c["id"] == case["id"])
        if fixture["split"] == "test" and case["native_best"]:
            first, best, cost = sum(case["native_first"]), sum(case["native_best"]), case["extension"]["cost"]
            measured_rows.append([first, best, cost, best - cost])
    written_rows = []
    for line in (root / "FINDINGS.md").read_text().splitlines():
        if line.startswith("| ") and not line.startswith("| Contract"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) == 5:
                written_rows.append(list(map(int, cells[1:])))
    assert written_rows == measured_rows and len(written_rows) == 12
    summary = {"post_run_validation": True, "membership_assertions": assertions,
               "minimum_assertions": minimum_assertions, "written_paired_rows_checked": len(written_rows),
               "differences": 0, "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (root / "results/membership-audit.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    audit()
