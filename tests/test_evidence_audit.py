import json
import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_membership import audit

ROOT = Path(__file__).resolve().parents[1]


def evidence_copy(target):
    for name in ["fixtures/cases.json", "results/validated.json", "FINDINGS.md"]:
        destination = target / name
        destination.parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(ROOT / name, destination)


def test_predicate_audit_rejects_a_corrupted_relation(tmp_path):
    evidence_copy(tmp_path)
    path = tmp_path / "results/validated.json"
    data = json.loads(path.read_text())
    data["cases"][0]["oracle"]["rows"][0]["outputs"] = []
    path.write_text(json.dumps(data))
    with pytest.raises(AssertionError):
        audit(tmp_path)


def test_written_numbers_must_match_recorded_pairs(tmp_path):
    evidence_copy(tmp_path)
    path = tmp_path / "FINDINGS.md"
    text = path.read_text()
    original = "| Remaining budget / lower bound | 1 | 1 | 1 | 0 |"
    assert original in text
    path.write_text(text.replace(original, "| Remaining budget / lower bound | 9 | 1 | 1 | 0 |"))
    with pytest.raises(AssertionError):
        audit(tmp_path)
