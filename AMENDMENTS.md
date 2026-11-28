# Validation amendment after the first result read

The pre-evaluation scientific files and run remain unchanged at freeze `28afcd434a8d902ef8722a40f6cd5a8a657ef092`.

During the pre-publication evidence review, the frozen independent oracle was found to reconstruct each complete permitted-output set directly. Its reported 34,992 output-membership count was the finite domain size, rather than a literal loop asserting each input/output triple. The output sets and minima were still checked, but the stronger coverage wording required a matching explicit audit.

`scripts/check_membership.py` is therefore a separate **post-run validation strengthening**. It independently evaluates a Boolean predicate for every one of the 48×81×9 triples, compares it with the saved permitted-output sets, reconstructs the exact normalized minimum from those predicates and checks the recorded extension. It also checks all handwritten paired values in `FINDINGS.md` against the recorded outputs. The original validator and its hashes are preserved.

No source contract, split, hypothesis, cost, timeout, native result, added result or main comparison was changed or rerun. This additional audit was not pre-frozen and must not be described as such. Its outcome is recorded separately in `results/membership-audit.json`.
