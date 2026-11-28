# Validation amendment after the first result read

The pre-evaluation scientific files and run remain unchanged at freeze `28afcd434a8d902ef8722a40f6cd5a8a657ef092`.

During the pre-publication evidence review, the frozen independent oracle was found to reconstruct each complete permitted-output set directly. Its reported 34,992 output-membership count was the finite domain size, rather than a literal loop asserting each input/output triple. The output sets and minima were still checked, but the stronger coverage wording required a matching explicit audit.

`scripts/check_membership.py` is therefore a separate **post-run validation strengthening**. It independently evaluates a Boolean predicate for every one of the 48×81×9 triples, compares it with the saved permitted-output sets, reconstructs the exact normalized minimum from those predicates and checks the recorded extension. It also checks all handwritten paired values in `FINDINGS.md` against the recorded outputs. The original validator and its hashes are preserved.

No source contract, split, hypothesis, cost, timeout, native result, added result or main comparison was changed or rerun. This additional audit was not pre-frozen and must not be described as such. Its outcome is recorded separately in `results/membership-audit.json`.

## Publication metadata and freeze identity

GitHub rejected the first push under its private-email protection (GH007). No remote history had been accepted. The five unpublished commits were reconstructed with the verified GitHub no-reply address; only author/committer email headers and the resulting parent/hash references changed. File trees, names, commit messages and original dates were preserved. Account email privacy was not weakened. The original commits remain in a private local branch and are not published.

| Original local commit | Public metadata-sanitized equivalent |
|---|---|
| `28afcd434a8d902ef8722a40f6cd5a8a657ef092` | [`8317d7fabac066110054a03027c306eb22c47c3c`](https://github.com/Harsh23Kashyap/specification-lens/commit/8317d7fabac066110054a03027c306eb22c47c3c) |
| `3c0062b5976f7679e06970182e914395ea982712` | [`9fd2a381716a3dfd04673abb6cc438ed2ca59cd2`](https://github.com/Harsh23Kashyap/specification-lens/commit/9fd2a381716a3dfd04673abb6cc438ed2ca59cd2) |
| `424595bb2de6984466c965e9c3c8b6a6f4fd8320` | [`9f8201cbf4e5f7caec116e506c568ddb355bd484`](https://github.com/Harsh23Kashyap/specification-lens/commit/9f8201cbf4e5f7caec116e506c568ddb355bd484) |
| `f8f46073b5eaa5b542e27c8bb414fd395898b3a7` | [`49e292990bbbae175c95641470882de9583d90c7`](https://github.com/Harsh23Kashyap/specification-lens/commit/49e292990bbbae175c95641470882de9583d90c7) |
| `bae6a9e033f4115dd10814b9ca9b6e31207d5097` | [`64da060c341689c04196aaf77c00488359bbf416`](https://github.com/Harsh23Kashyap/specification-lens/commit/64da060c341689c04196aaf77c00488359bbf416) |

The first pair is the pre-evaluation freeze. Its public equivalent has the exact same Git file tree. The original freeze ID remains byte-for-byte in `analysis/freeze.json` and the measured environment record; the public mapping explains how to locate it. None of the 60 scientific file hashes, fixtures, split, objectives or outputs changed. This is a disclosed publication-metadata reconstruction, not a newly claimed pre-evaluation run.
