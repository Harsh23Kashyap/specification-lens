# Specification Lens

[Interactive review](https://harsh23kashyap.github.io/specification-lens/upgraded/)

An executed experiment around the released [rust-djinn](https://github.com/shenniger/rust-djinn) checker: find smaller numeric ambiguity witnesses and inspect a specification’s entire finite input/output relation.

**Result:** 4 of 12 held-out ambiguous contracts had a smaller witness; 8 tied the best native displayed example. Median cost reduction was zero. The native checker already produced minimal numeric witnesses for most of the authored suite.

[Interactive workbench](https://harsh23kashyap.github.io/specification-lens/) · [Findings](FINDINGS.md) · [Frozen protocol](PROTOCOL.md) · [Sources and licenses](SOURCES.md) · [Claim ledger](CLAIMS.md)

This uses the author’s Rust follow-on, pinned at `f615d44f2e45eb41a8faac3eb466afd5c987558d`. It is distinct from the paper’s original Dafny/LLM compiler evaluation. The 48 contracts are authored finite examples, not a representative benchmark or human-written specification corpus. The added layer is an engineering application of minimum-cost witnesses, not a new minimization theorem.

## Reproduce

Python 3.12+ is sufficient to validate the saved evidence and rebuild the application. A fresh native build additionally needs Rust/Cargo. No model, GPU, paid service, Lean or Verus is required.


For the commands below, first use the isolated research checkout described in the [reproduction guide](presentation/REPRODUCING.md). This branch also contains maintained website and publishing changes.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/pytest -q
.venv/bin/python scripts/validate.py
.venv/bin/python scripts/check_membership.py
.venv/bin/python website/build.py
python3 -m http.server 8140 --directory website/dist
```

The frozen validator checks the **saved** native run independently; it does not create new favorable measurements. It checks 60 scientific file hashes, the complete 48-case order, all 3,888 input rows, each native ambiguity witness and every exact added minimum. The six released example diagnoses are checked separately. The explicitly post-run `check_membership.py` audit asserts all 34,992 input/output memberships and checks the written paired table. `AMENDMENTS.md` records that validation strengthening. CI runs both checks and rebuilds the site.

For the native baseline, `.venv/bin/python scripts/acquire.py` acquires the exact MIT source archive, verifies every released regular file and builds the public-API bridge. Use the `.venv` name so the native checker finds the pinned Z3 binary. The original measured runner, `scripts/run.py`, refuses to overwrite its saved output and requires the originally recorded binary hash. A different build path, compiler or platform can change that hash. A fresh measured reproduction therefore needs a separately versioned manifest recording its actual binary, while retaining the scientific source pins and original results; silently editing this study’s freeze would be wrong. Cross-platform native rerunning was not tested. Saved-result validation is portable and is what CI executes.

`scripts/prepare.py` is the frozen fixture generator and is not needed to validate the saved evidence. New native witnesses and timings may differ; preserve their provenance separately.

The pre-evaluation freeze is `28afcd434a8d902ef8722a40f6cd5a8a657ef092`, with hashes in `analysis/freeze.json`. Its byte-identical public file tree is [commit `8317d7f`](https://github.com/Harsh23Kashyap/specification-lens/commit/8317d7fabac066110054a03027c306eb22c47c3c); `AMENDMENTS.md` records the GitHub email-privacy metadata reconstruction. Reproduction must keep unsupported/unknown statuses visible and retain all subjects. A protocol change requires an amendment and preserved earlier artifacts.

## Application

Choose one of six function families and eight specification variants, move two input sliders, inspect permitted outputs and compare native/canonical witnesses. The map displays the saved 81 input pairs. The exact relation, source and native report remain available in disclosure panels. The complete variant is an authored comparison, not an automatic repair. The browser performs no new proof.

The “unique, different intent” variant demonstrates that determinacy and existence cannot establish intended behavior. Empty input domains and missing outputs have different states. The paired chart includes all twelve held-out subjects, including the eight ties.

This is an independent experiment. The original authors have not reviewed or endorsed it. Own code is MIT; the original Rust artifact’s MIT notice and Epilogue’s OFL notice are preserved separately.
