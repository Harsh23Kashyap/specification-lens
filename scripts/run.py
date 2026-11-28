import hashlib
import json
import os
import platform
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from study import json_line, minimize

ROOT = Path(__file__).resolve().parents[1]


def check_freeze():
    freeze = json.loads((ROOT / "analysis/freeze.json").read_text())
    for path, expected in freeze["files"].items():
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == expected, path
    return freeze


def run():
    freeze = check_freeze()
    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    if (out / "runs.jsonl").exists():
        raise FileExistsError("Measured run exists; preserve it rather than overwrite it")
    checkout = Path((ROOT / "analysis/native-checkout.txt").read_text().strip())
    binary = checkout / "rust-djinn/target/release/examples/spec_lens"
    native = json.loads((ROOT / "analysis/native-build.json").read_text())
    for key, value in freeze["native"].items():
        assert native[key] == value, key
    assert hashlib.sha256(binary.read_bytes()).hexdigest() == native["binary_sha256"]
    env = {**os.environ, "PATH": f"{ROOT / '.venv/bin'}:{os.environ['PATH']}"}
    metadata = {
        "started_utc": datetime.now(timezone.utc).isoformat(), "freeze_commit": freeze["commit"],
        "native": native, "python": platform.python_version(), "platform": platform.platform(),
        "z3": subprocess.check_output([str(ROOT / ".venv/bin/z3"), "--version"], text=True).strip(),
        "bounds": {"max_len": 4, "int_bound": 8, "max_examples": 20, "timeout_ms": 10000},
    }
    (out / "environment.json").write_text(json.dumps(metadata, indent=2) + "\n")
    cases = json.loads((ROOT / "fixtures/cases.json").read_text())["cases"]
    with (out / "runs.jsonl").open("x") as handle:
        for i, case in enumerate(cases):
            text = (ROOT / "fixtures/specs" / f"{case['id']}.rs").read_text()
            completed = subprocess.run([str(binary)], input=json.dumps([text]), text=True,
                                       capture_output=True, check=True, timeout=150, env=env)
            assert not completed.stderr, completed.stderr
            native_result = json.loads(completed.stdout)
            assert "error" not in native_result["report"], native_result
            record = {"id": case["id"], "source_sha256": case["source_sha256"],
                      "native": native_result, "extension": minimize(case)}
            handle.write(json_line(record))
            handle.flush()
            print(f"{i + 1}/{len(cases)} {case['id']}", flush=True)
    released = checkout / "example/broken/src/spec.rs"
    assert released.read_bytes() == (ROOT / "fixtures/released-broken.rs").read_bytes()
    completed = subprocess.run([str(binary)], input=json.dumps([released.read_text()]), text=True,
                               capture_output=True, check=True, timeout=180, env=env)
    assert not completed.stderr, completed.stderr
    (out / "released-examples.json").write_text(json.dumps({
        "source": "example/broken/src/spec.rs", "source_sha256": hashlib.sha256(released.read_bytes()).hexdigest(),
        "native": json.loads(completed.stdout),
    }, indent=2) + "\n")
    print("Saved native and extension outputs; independent validation is a separate step")


if __name__ == "__main__":
    run()
