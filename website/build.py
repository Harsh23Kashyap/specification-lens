import html
import json
import math
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "website"
OUT = WEB / "dist"


def build():
    checked = json.loads((ROOT / "results/validated.json").read_text())
    fixtures = json.loads((ROOT / "fixtures/cases.json").read_text())["cases"]
    runs = {r["id"]: r for r in map(json.loads, (ROOT / "results/runs.jsonl").read_text().splitlines())}
    cases = []
    for fixture, result in zip(fixtures, checked["cases"], strict=True):
        assert fixture["id"] == result["id"]
        cases.append({**fixture, **result, "source": (ROOT / "fixtures/specs" / f"{fixture['id']}.rs").read_text(),
                      "native": runs[fixture["id"]]["native"]["report"]})
    summary = checked["summary"]
    primary = [c for c in cases if c["split"] == "test" and c["native_best"] is not None]
    assert len(cases) == 48 and len(primary) == summary["primary_n"] == 12
    chart_max = math.ceil(max(sum(c["native_best"]) for c in primary) / 5) * 5
    scale = 560 / chart_max
    chart = ['<svg viewBox="0 0 1040 460" role="img" aria-label="Paired numeric witness costs for all twelve held-out ambiguous contracts; exact values follow in a table"><circle cx="248" cy="16" r="5" class="native-dot"/><text x="264" y="21" class="chart-label">Native best displayed</text><circle cx="500" cy="16" r="5" class="minimum-dot"/><text x="516" y="21" class="chart-label">Canonical minimum</text><text x="928" y="21" class="chart-label">native → min</text>']
    for tick in range(0, chart_max + 1, 5):
        x = 248 + tick * scale
        chart.append(f'<path class="chart-grid" d="M{x} 40V412"/><text class="chart-value" x="{x}" y="440" text-anchor="middle">{tick}</text>')
    rows, mobile = [], ['<div class="mobile-pairs">']
    short = {"remaining_budget": "Budget", "priority": "Priority", "proximity": "Proximity", "route_slot": "Route"}
    for i, case in enumerate(primary):
        native, minimum, first = sum(case["native_best"]), case["extension"]["cost"], sum(case["native_first"])
        label = f"{short[case['family']]} · {case['variant_label'].lower()}"
        y = 56 + i * 30
        nx, mx = 248 + native * scale, 248 + minimum * scale
        chart.append(f'<text class="chart-label" x="0" y="{y + 5}">{html.escape(label)}</text><path class="chart-link" d="M{mx} {y}H{nx}"/><circle class="native-dot" cx="{nx}" cy="{y}" r="6"/><circle class="minimum-dot" cx="{mx}" cy="{y}" r="3"/><text class="chart-value" x="928" y="{y + 5}">{native} → {minimum}</text>')
        mobile.append(f'<div class="mobile-pair"><h3>{html.escape(label)}</h3><p>Native best {native} → minimum {minimum}; reduction {native - minimum}</p><div class="pair-track native" aria-hidden="true"><span>Native</span><i><b style="transform:scaleX({native / chart_max})"></b></i></div><div class="pair-track" aria-hidden="true"><span>Minimum</span><i><b style="transform:scaleX({minimum / chart_max})"></b></i></div></div>')
        rows.append(f'<tr><th scope="row">{html.escape(label)}</th><td>{first}</td><td>{native}</td><td>{minimum}</td><td>{native - minimum}</td><td>{case["extension"]["elapsed_ms"]:.1f}</td></tr>')
    chart.append('</svg>')
    mobile.append('</div>')
    table = '<div class="table-scroll" tabindex="0" role="region" aria-label="Paired witness costs"><table><caption>All twelve held-out ambiguous specifications; cost x+y+a+b, normalized a&lt;b</caption><thead><tr><th scope="col">Contract</th><th scope="col">Native first</th><th scope="col">Native best ≤3</th><th scope="col">Minimum</th><th scope="col">Reduction</th><th scope="col">Added ms</th></tr></thead><tbody>' + ''.join(rows) + '</tbody></table></div>'
    families = []
    for c in fixtures[::8]:
        families.append(f'<button type="button" data-family="{c["family"]}" aria-pressed="false">{html.escape(c["title"])}<span>{"Development" if c["split"] == "dev" else "Held-out test"} · 8 contracts</span></button>')
    variants = [f'<option value="{c["variant"]}">{html.escape(c["variant_label"])}</option>' for c in fixtures[:8]]
    source = (WEB / "template.html").read_text().replace("/* STYLE */", (WEB / "style.css").read_text())
    replacements = {"<!-- EDITOR -->": (WEB / "editor.html").read_text(), "<!-- CHART -->": ''.join(chart + mobile),
                    "<!-- TABLE -->": table, "<!-- FAMILIES -->": ''.join(families), "<!-- VARIANTS -->": ''.join(variants),
                    "<!-- WINS -->": str(summary["wins"]), "<!-- TIES -->": str(summary["ties"])}
    for token, replacement in replacements.items():
        assert token in source, token
        source = source.replace(token, replacement)
    OUT.mkdir(exist_ok=True)
    (OUT / "downloads").mkdir(exist_ok=True)
    (OUT / "index.html").write_text(source)
    (WEB / "data.json").write_text(json.dumps({"cases": cases, "summary": summary}, separators=(",", ":"), allow_nan=False) + "\n")
    for name in ["app.js", "data.json"]:
        shutil.copyfile(WEB / name, OUT / name)
    shutil.copytree(WEB / "fonts", OUT / "fonts", dirs_exist_ok=True)
    (OUT / "icon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#254dd2"/><path d="M5 16h8L25 6M13 16l12 10" fill="none" stroke="#fcfcfd" stroke-width="2"/></svg>')
    for name in ["FINDINGS.md", "PROTOCOL.md", "SOURCES.md", "AMENDMENTS.md"]:
        shutil.copyfile(ROOT / name, OUT / "downloads" / name)
    shutil.copyfile(ROOT / "results/runs.jsonl", OUT / "downloads/runs.jsonl")
    (OUT / "404.html").write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found — Specification Lens</title><body><main><h1>This page was not found</h1><p><a href="/specification-lens/">Return to the specification workbench</a></p></main></body></html>')
    print(f"Built actual {len(cases)}-contract workbench and {len(primary)}-pair chart")


if __name__ == "__main__":
    build()
