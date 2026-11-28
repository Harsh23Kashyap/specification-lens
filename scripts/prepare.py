import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FAMILIES = [
    ("minimum", "Minimum cap", "dev", ["min", "x", "y"]),
    ("sum_slot", "Sum slot", "dev", ["mod", ["add", "x", "y"], 9]),
    ("remaining_budget", "Remaining budget", "test", ["max", ["sub", "x", "y"], 0]),
    ("priority", "Priority merge", "test", ["max", "x", "y"]),
    ("proximity", "Proximity score", "test", ["sub", 8, ["abs", ["sub", "x", "y"]]]),
    ("route_slot", "Route slot", "test", ["mod", ["add", ["add", ["mul", 2, "x"], ["mul", 3, "y"]], 6], 9]),
]
VARIANTS = ["complete", "lower_bound", "two_choices", "missing_else", "input_hole", "contradiction", "vacuous", "different_intent"]
LABELS = ["Complete", "Lower bound only", "Two choices", "Missing else", "One input hole", "Contradiction", "Empty input domain", "Unique, different intent"]


def rust(node):
    if not isinstance(node, list):
        return str(node)
    op, *args = node
    values = [rust(a) for a in args]
    if op in {"add", "sub", "mul", "mod"}:
        symbol = {"add": "+", "sub": "-", "mul": "*", "mod": "%"}[op]
        return f"({values[0]} {symbol} {values[1]})"
    if op == "abs":
        return f"(if {values[0]} >= 0 {{ {values[0]} }} else {{ -{values[0]} }})"
    compare = "<=" if op == "min" else ">="
    return f"(if {values[0]} {compare} {values[1]} {{ {values[0]} }} else {{ {values[1]} }})"


def source(case):
    f = rust(case["expression"])
    alt = f"(({f} + 1) % 9)"
    body = {
        "complete": f"r == {f};",
        "lower_bound": f"r >= {f};",
        "two_choices": f"r == {f} || r == {alt};",
        "missing_else": f"if x > 0 {{ r == {f}; }}",
        "input_hole": f"!(x == 4 && y == 4);\n        r == {f};",
        "contradiction": f"r == {f};\n        r == {alt};",
        "vacuous": f"r == {f};",
        "different_intent": f"r == {alt};",
    }[case["variant"]]
    extra = "\n    #[requires(x < 0)]" if case["variant"] == "vacuous" else ""
    return f"""use djinn::djinn;

djinn! {{
    #[requires(0 <= x && x <= 8 && 0 <= y && y <= 8)]{extra}
    pub fn {case['id']}(x: i32, y: i32) -> r: i32 {{
        0 <= r && r <= 8;
        {body}
    }}
}}
"""


def prepare():
    out = ROOT / "fixtures"
    (out / "specs").mkdir(parents=True, exist_ok=True)
    cases = []
    for family, title, split, expression in FAMILIES:
        for variant, label in zip(VARIANTS, LABELS, strict=True):
            case = {"id": f"{family}__{variant}", "family": family, "title": title,
                    "split": split, "variant": variant, "variant_label": label, "expression": expression}
            text = source(case)
            case["source_sha256"] = hashlib.sha256(text.encode()).hexdigest()
            (out / "specs" / f"{case['id']}.rs").write_text(text)
            cases.append(case)
    (out / "cases.json").write_text(json.dumps({"schema": 1, "domain": [0, 8], "cases": cases}, indent=2) + "\n")
    print(f"Prepared {len(cases)} authored specifications; no evaluation")


if __name__ == "__main__":
    prepare()
