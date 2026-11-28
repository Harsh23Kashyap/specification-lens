# Specification Lens: frozen study plan

Status: pre-evaluation protocol. No study outcomes have been computed.

## Question and source boundary

Can a canonical numeric counterexample make an ambiguous specification smaller to inspect, while leaving the released checker’s diagnosis intact?

The central source is Henniger, Chong and Amin’s author-hosted 19-page Djinnlang paper, SHA-256 `1b6fb37b3fdd006b88676d83b65636cce6da49b2a07d2caf0ba1f972d3de6a01`. Its title differs from the older abstract-page title. The original paper describes a Dafny-backed compiler. The executed baseline here is the author-linked MIT Rust follow-on, revision `f615d44f2e45eb41a8faac3eb466afd5c987558d`, not that compiler reproduction.

The released Rust checker already tests precondition feasibility, consistency, pointwise existence, unambiguity, exported postconditions and well-formedness. It already has small-integer search, bounded counterexamples, an LSP and minimal unsatisfiable explanations. None of those is claimed as this project’s contribution. The addition is a narrow minimum-cost SAT witness layer for finite scalar contracts, with an exhaustive independent check and an interactive relation viewer.

## Fixed subjects and split

Author 48 small `fn` specifications: six base functions crossed with eight variants. Every input `x,y` and output `r` is explicitly constrained to the integers 0 through 8. The contradictory-precondition variant has no legal input. Arithmetic stays within i32 range. There are no sequences, calls, nondeterministic choices, partial division or recursive functions.

Development families are `minimum` (`min(x,y)`) and `sum_slot` (`(x+y)%9`). Held-out test families are `remaining_budget` (`max(x-y,0)`), `priority` (`max(x,y)`), `proximity` (`8-abs(x-y)`) and `route_slot` (`(2*x+3*y+6)%9`). These are authored finite policy illustrations, not sampled production contracts or human specifications.

The eight variants are fixed: complete (`r=f`); lower-bound only (`r>=f`); two choices (`r=f or r=(f+1)%9`); missing else (`x>0 implies r=f`); one input hole (no output at x=y=4); contradiction (`r=f and r=(f+1)%9`); vacuous precondition (`x<0` in the otherwise nonnegative domain); and unique but different from intended (`r=(f+1)%9`). Explicit output bounds apply to every variant. Neither uniqueness nor existence establishes intended behavior; the last variant is a negative control for that distinction.

The complete function and all mutations are generated and saved before evaluation. Families, variants and domains are not selected by observed performance. The development split exists for interface and diagnostic checks; no parameters will be tuned after observing outcomes. Test summaries use only the four held-out families.

Also run the six unmodified author-released `example/broken/src/spec.rs` declarations as a separate mechanism check. Its five deliberately flawed functions and one clamp control do not contribute to the 48-case primary denominator.

## Baselines and extension

Run the unmodified released `smoke_run_sources` public API through a small JSON bridge. Bounds remain max_len=4, int_bound=8, max_examples=20, timeout_ms=10000. Record every check status and every exposed counterexample, including unsupported/inconclusive statuses. The native tool may enumerate 20 inputs but exposes at most three witnesses; compare both the first witness and the **best of all exposed witnesses (up to three)**. Do not describe this as best-of-20. No witness-retention patch is made to the baseline.

The extension encodes the same finite relation in Z3 and searches for two distinct valid outputs at one legal input. Normalize output order to `a<b` for every method. The predeclared numeric cost is `x+y+a+b`, followed by lexicographic `(x,y,a,b)` tie-breaking. This is a numeric size proxy, not measured human readability. With nonnegative bounded values it equals the L1 norm. Minimize by binary search with SAT checks, then lexicographic bounded SAT searches. A timeout/unknown never produces an optimality claim. An unsatisfiable witness query means no ambiguity for this explicit finite relation only.

Run the extension on all 48 subjects, retaining no-witness and unknown outcomes. Do not replace the native result, alter the contract or add a repair. Do not imply that generic witness minimization is a new formal-methods technique.

## Outcomes and fair comparison

The primary descriptive comparison is paired cost difference, native best-of-up-to-three minus canonical witness, on the 12 held-out ambiguous specifications (three ambiguous mutations per four test families). Report the actual eligible denominator if an unexpected status occurs, all exclusions and every unknown. Report wins/ties/losses and median paired difference, including a zero or negative finding. Show first-native as a secondary weaker control. No p-values, population generalization or confidence intervals are justified by this authored suite.

For all 48 specifications independently enumerate 81 input pairs and all nine outputs. Reconstruct precondition feasibility, any satisfying pair, existence for every legal input, uniqueness and the intention-negative control. Check every exposed native ambiguity witness against that enumeration. Exhaustively find the global minimum normalized witness and compare the extension exactly, including its lexicographic tie-break. A classification mismatch, invalid witness or false optimality assertion is a validation failure and remains visible.

Report native wall-clock duration and added minimization duration separately. The native stage performs more checks; their raw times do not establish a speedup. Record platform, pinned solver version, source hashes and actual outputs. Do not tune the timeout or rerun for a more favorable witness. CI checks saved outputs; it does not silently overwrite measured native runs.

## Interpretation and application

The application replays the saved finite relation. A user can choose a specification and input, inspect zero/one/multiple permitted outputs, compare the native and canonical ambiguity witnesses, and compare an authored complete variant. It performs no new proof, code generation, human approval or live production routing.

A fully verified total implementation already implies existence on its precondition domain. This study must not claim an existence advantage over a genuine complete implementation proof. It does not reproduce LLM synthesis, Lean/Verus verification, the original Dafny compiler, repair efficiency, compiler soundness or user comprehension.

## Freeze and reporting

Before scoring, save a SHA-256 manifest of this protocol, all authored fixtures, generation/runner/extension/independent-validator code, native bridge, dependency pins and acquired native revision/archive. Commit the frozen inputs locally, save the commit in `analysis/freeze.json`, and send the protocol to the parent reviewer. Routine pre-score corrections may be made and recorded before freezing; any later scientific change requires an explicit amendment and preserved earlier artifacts.

No paid models, GPU loads or outbound correspondence. Stephen Chong’s current prospective-student policy holds joining/internship outreach: ordinary application channels for people not admitted; no usual self-funded internship route; no additional 2027–28 PhD students. No inferred application/SOP claim. Public publication requires parent review of an explicit source/license/privacy allowlist.
