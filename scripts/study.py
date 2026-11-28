import json
import time

import z3


def term(node, x, y):
    if isinstance(node, int):
        return z3.IntVal(node)
    if isinstance(node, str):
        return {"x": x, "y": y}[node]
    op, *args = node
    v = [term(a, x, y) for a in args]
    if op == "add":
        return v[0] + v[1]
    if op == "sub":
        return v[0] - v[1]
    if op == "mul":
        return v[0] * v[1]
    if op == "mod":
        return v[0] % v[1]
    if op == "abs":
        return z3.If(v[0] >= 0, v[0], -v[0])
    if op == "min":
        return z3.If(v[0] <= v[1], v[0], v[1])
    if op == "max":
        return z3.If(v[0] >= v[1], v[0], v[1])
    raise ValueError(op)


def relation(case, x, y, r):
    f = term(case["expression"], x, y)
    variant = case["variant"]
    body = {
        "complete": r == f,
        "lower_bound": r >= f,
        "two_choices": z3.Or(r == f, r == (f + 1) % 9),
        "missing_else": z3.Implies(x > 0, r == f),
        "input_hole": z3.And(z3.Not(z3.And(x == 4, y == 4)), r == f),
        "contradiction": z3.And(r == f, r == (f + 1) % 9),
        "vacuous": r == f,
        "different_intent": r == (f + 1) % 9,
    }[variant]
    return z3.And(x >= 0, x <= 8, y >= 0, y <= 8, r >= 0, r <= 8,
                  x < 0 if variant == "vacuous" else z3.BoolVal(True), body)


def minimize(case, timeout_ms=10000):
    started = time.perf_counter()
    x, y, a, b = z3.Ints("x y a b")
    variables = [x, y, a, b]
    solver = z3.Solver()
    solver.set(timeout=timeout_ms)
    solver.add(relation(case, x, y, a), relation(case, x, y, b), a < b)
    calls = []

    def check(constraint=None, label="feasibility"):
        solver.push()
        if constraint is not None:
            solver.add(constraint)
        tick = time.perf_counter()
        status = solver.check()
        calls.append({"query": label, "status": str(status), "elapsed_ms": (time.perf_counter() - tick) * 1000})
        model = solver.model() if status == z3.sat else None
        solver.pop()
        return status, model

    status, _ = check()
    if status != z3.sat:
        return {"status": "no_witness" if status == z3.unsat else "unknown", "witness": None,
                "calls": calls, "elapsed_ms": (time.perf_counter() - started) * 1000}

    def least(expr, lo, hi, label):
        while lo < hi:
            mid = (lo + hi) // 2
            status, _ = check(expr <= mid, f"{label}<={mid}")
            if status == z3.unknown:
                raise RuntimeError("unknown")
            if status == z3.sat:
                hi = mid
            else:
                lo = mid + 1
        solver.add(expr == lo)
        return lo

    try:
        cost = least(z3.Sum(variables), 0, 32, "cost")
        witness = [least(v, 0, 8, str(v)) for v in variables]
        final, model = check(label="final exact witness")
        if final != z3.sat:
            raise RuntimeError("unknown" if final == z3.unknown else "lost feasible witness")
        assert witness == [model.eval(v).as_long() for v in variables]
        return {"status": "optimal", "witness": witness, "cost": cost, "calls": calls,
                "elapsed_ms": (time.perf_counter() - started) * 1000}
    except RuntimeError as error:
        if str(error) != "unknown":
            raise
        return {"status": "unknown", "witness": None, "calls": calls,
                "elapsed_ms": (time.perf_counter() - started) * 1000}


def json_line(value):
    return json.dumps(value, separators=(",", ":"), allow_nan=False) + "\n"
