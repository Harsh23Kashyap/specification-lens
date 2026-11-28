# Sources, reading and licenses

## Central paper

[Djinnlang, current author-hosted PDF](https://people.seas.harvard.edu/~chong/pubs/vericodegen2026djinnlang.pdf), by Simon Henniger, Stephen Chong and Nada Amin. The acquired PDF has 19 pages, 297,935 bytes and SHA-256 `1b6fb37b3fdd006b88676d83b65636cce6da49b2a07d2caf0ba1f972d3de6a01`. All 1,125 extracted layout-text lines, including references and appendices, were read through EOF. This records text coverage, not a claim that every diagram was visually inspected.

The [archived abstract page](https://people.seas.harvard.edu/~chong/abstracts/Henniger2026djinnlang.html) uses an earlier title, “Higher-Level Programming by Exhaustive Specification and LLM Implementation.” The acquired current PDF instead uses “Higher-Level Programming by Unambiguous Specification with an LLM in the Compiler.” The [arXiv record](https://arxiv.org/abs/2609.23954) is a separate earlier version; only that record was consulted. No arXiv-to-author-PDF byte identity is asserted. The author-hosted PDF is retained privately and is not redistributed.

The paper distinguishes implementation correctness from a specification’s uniqueness and existence obligations. Its bounded-checker discussion informed the scope, but the subsequently released Rust artifact already includes such checks. No generic preflight novelty is claimed.

## Executed released artifact

The [author’s full post](https://henniger.dev/post/djinn/) links [shenniger/rust-djinn](https://github.com/shenniger/rust-djinn). The post was read through its footnotes. The repository README explicitly identifies the Rust tool as a follow-on to the earlier Dafny implementation.

Pinned revision: [`f615d44f2e45eb41a8faac3eb466afd5c987558d`](https://github.com/shenniger/rust-djinn/tree/f615d44f2e45eb41a8faac3eb466afd5c987558d).

Pinned [source archive](https://codeload.github.com/shenniger/rust-djinn/tar.gz/f615d44f2e45eb41a8faac3eb466afd5c987558d): 1,027,188 bytes; SHA-256 `a63be05c7ebb254535435c4ed5de9f0e88f6ce90aefd30d540738fe255b89b02`. All 356 released regular files were compared byte-for-byte with that archive before building the bridge. Acquiring or byte-checking the whole tree does not mean all files were read.

The following selected files were read through EOF:

- `README.md` and `LICENSE.txt`.
- `rust-djinn/Cargo.toml`, `rust-djinn/cargo-djinn/Cargo.toml`, `rust-djinn/syntax/Cargo.toml`.
- `rust-djinn/cargo-djinn/src/main.rs`, `lib.rs` and all 2,929 lines of `smoke.rs`.
- `rust-djinn/syntax/src/lib.rs` (public parse/merge entry point).
- `example/broken/README.md` and `example/broken/src/spec.rs`.
- `example/choice/README.md` and `example/choice/src/spec.rs`.

The selected module provides precondition feasibility, consistency, existence, unambiguity, postcondition and well-formedness checks, plus unsupported/inconclusive states. It already minimizes unsatisfiable explanations and searches small inputs. The present layer minimizes a satisfying ambiguity witness under a declared finite numeric objective. It does not replace the native checker or its semantics.

The native repository is MIT, copyright 2026 Simon Henniger. Its notice is preserved in `vendor/rust-djinn-LICENSE.txt`; the six released example declarations are copied into `fixtures/released-broken.rs` under that license. The own bridge calls the unchanged public API. The upstream source tree and compiled binaries are acquired locally and excluded from the public repository.

## Own materials and dependencies

The 48 finite contracts, protocol, runner, minimizer, independent enumeration, measurements, charts and application are this project’s materials, created with Codex assistance. They are not the paper’s benchmark and are not human-elicited specifications. `AMENDMENTS.md` separately records the post-run Boolean-membership and written-table audit, which was not pre-frozen. Root `LICENSE` covers own code; upstream/font licenses remain separate.

- [Z3](https://github.com/Z3Prover/z3), Python distribution `z3-solver==4.15.4.0`, MIT; native checker and added layer use this pinned executable/library version.
- Python test and style tools are pinned in `requirements.txt`; Rust dependencies remain governed by the acquired upstream `Cargo.lock` and their own licenses. No model/API was invoked.
- [Epilogue](https://github.com/Etcetera-Type-Co/Epilogue), copyright 2020 The Epilogue Project Authors, SIL OFL1.1. The locally served Latin variable font was acquired from Google Fonts, SHA-256 recorded in the acquisition ledger, with the full notice in `website/fonts/OFL.txt`.
- UI review used the local UI skill, Clean Slop, Humanizer and `npx --yes ui-skills@0.2.4` accessibility/motion guides. Unslop by Damir Sokolovsky (@heydamir), [CC BY4.0](https://creativecommons.org/licenses/by/4.0/), pinned source `620163eedb3529d9cd23a3994ed8d287d06f760d`. The standalone skill and proprietary/private profile files are not redistributed.

## Scope exclusions

No complete review of the 440-entry native repository tree, formal compiler audit, LLM benchmark reproduction, original Dafny artifact execution, Lean/Verus proof run or spoken screen-reader session is implied. OpenReview presented a verification challenge; it was not bypassed, and the author-hosted paper was used instead. Official current institutional/contact pages were checked separately for the private outreach hold; this public package sends no outreach.
