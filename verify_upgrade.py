"""Validate review provenance without rerunning a solver."""
import json
from build_upgrade import ROOT,OUT,digest,originals
seals=originals()
manifest=json.loads((OUT/'release-manifest.json').read_text())
assert {str(p.relative_to(OUT)) for p in OUT.rglob('*') if p.is_file()}==set(manifest)|{'release-manifest.json'}
for name,sha in manifest.items():
    assert digest(OUT/name)==sha,name
assert digest(OUT/'cases.json')==digest(ROOT/'website/data.json')
data=json.loads((OUT/'cases.json').read_text())
validated=json.loads((ROOT/'results/validated.json').read_text())
indexed={c['id']:c for c in validated['cases']}
assert len(data['cases'])==48 and len({c['id'] for c in data['cases']})==48
for c in data['cases']:
    assert all(c[k]==v for k,v in indexed[c['id']].items())
    assert c['source']==(ROOT/'fixtures/specs'/f"{c['id']}.rs").read_text()
    assert len(c['oracle']['rows'])==81
    assert c['source_sha256']==digest(ROOT/'fixtures/specs'/f"{c['id']}.rs")
assert digest(OUT/'original/downloads/runs.jsonl')==digest(ROOT/'results/runs.jsonl')
assert digest(OUT/'original/app.js')==digest(ROOT/'website/app.js')
print(json.dumps({'pass':True,'baseline_unchanged':len(seals['files']),'runtime_files':len(manifest)+1,'exact_contracts':48,'exact_relation_rows':3888}))
