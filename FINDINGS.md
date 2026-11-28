# Specification Lens: measured findings

The minimum-cost layer produced smaller numeric ambiguity witnesses in **4 of 12** held-out contracts, and tied the best native displayed witness in **8 of 12**. The median reduction was **zero**. The native checker’s existing small-integer search was already sufficient for most of this authored suite.

This is an executed engineering experiment with the released Rust follow-on to Djinnlang. It does not reproduce the paper’s original Dafny compiler or its LLM synthesis experiments. The witness objective is a numeric proxy, not a measured improvement in human understanding.

## Fixed study

The scientific inputs were frozen at commit `28afcd434a8d902ef8722a40f6cd5a8a657ef092` before evaluation. The manifest pins 60 protocol, code, dependency, source-contract and test files. The acquired native archive and the tree of all 356 original regular files were verified; the checker source was unchanged. The small JSON bridge calls the native public API.

There are 48 authored specifications: six scalar functions crossed with eight variants, each explicitly bounded to inputs and outputs 0–8. Two families form the development split and four form the held-out test split. Each test family contributes three ambiguous variants, giving the fixed primary denominator of 12. All 12 were eligible; no fixture was removed. Six author-released flawed/control examples were also executed and checked separately.

The native baseline can enumerate up to 20 inputs per check but exposes only three counterexamples. The primary comparison therefore uses its best **displayed** witness, up to three, with the first displayed witness retained as a weaker secondary baseline. It does not use an invented best-of-20 result.

The added search minimizes `x+y+a+b` with normalized outputs `a<b`, then the tuple `(x,y,a,b)` lexicographically. Every value is nonnegative. An independent exhaustive enumeration checks the minimum and all native ambiguity witnesses.

## Held-out paired results

| Contract | Native first cost | Native best ≤3 | Canonical cost | Reduction vs best |
|---|---:|---:|---:|---:|
| Remaining budget / lower bound | 1 | 1 | 1 | 0 |
| Remaining budget / two choices | 2 | 2 | 1 | 1 |
| Remaining budget / missing else | 1 | 1 | 1 | 0 |
| Priority / lower bound | 1 | 1 | 1 | 0 |
| Priority / two choices | 23 | 5 | 1 | 4 |
| Priority / missing else | 1 | 1 | 1 | 0 |
| Proximity / lower bound | 16 | 15 | 9 | 6 |
| Proximity / two choices | 16 | 9 | 8 | 1 |
| Proximity / missing else | 1 | 1 | 1 | 0 |
| Route slot / lower bound | 7 | 2 | 2 | 0 |
| Route slot / two choices | 2 | 2 | 2 | 0 |
| Route slot / missing else | 1 | 1 | 1 | 0 |

There were four numeric wins, eight ties and no losses. Lexicographic tie-breaking also makes the added witness canonical within the declared finite relation; that property is separate from the numeric improvement count.

For priority / two choices, the best displayed native tuple was `(1,1,1,2)`, cost 5. The canonical tuple was `(0,0,0,1)`, cost 1. For route slot / two choices both methods already returned `(0,1,0,1)`, cost 2. Both examples are shown in the application without hiding the tie.

## Validation and negative controls

The frozen independent checker reconstructed **3,888 input rows** and checked **54 exposed native ambiguity witnesses**. A separately documented post-run predicate audit asserted all **34,992 input/output memberships**, all 48 exact minima and the twelve written paired values. Both checks found no classification, witness-validity or exact-minimum differences. All six released example diagnoses matched their documented intent, including the correct clamp control. See `AMENDMENTS.md` for the validation strengthening; the scored run and all frozen scientific files remain unchanged.

The native tool reported six incomplete checks, one for each deliberately empty precondition. Those statuses remain visible; a vacuous domain is not presented as a meaningful function. The added search returned no unknowns. The missing-output and contradictory variants remain different from ambiguity, and the application displays them separately.

All six “unique, different intent” controls have one output at every legal input while differing from the separately authored intended function. Neither determinacy nor existence establishes the human’s intended behavior.

## Runtime

Native checks across the 48 authored contracts took **11.689 seconds** in the recorded local run. Added minimization took **1.553 seconds**. Native checks include consistency, existence, unambiguity and well-formedness; the added stage solves only its witness objective. Comparing those totals as if they were a speedup would be invalid. Build time and the six released examples are excluded from these two totals. Per-case timings and every added SAT decision are saved.

## Limits

These are 48 authored finite contracts rather than a representative corpus. The result has no population confidence interval or p-value. The native witness selection comes from one pinned local run, without a solver-seed stability study. Numeric cost does not model semantic salience, explanation length or repair effort.

A correct total implementation already implies existence on its legal input domain. This work makes no claim of an existence advantage over a full implementation proof. Generic witness minimization is established practice; the contribution here is a bounded application layer and evidence package, not a new formal theorem. No Lean/Verus proofs, LLM-generated implementations, compiler soundness or production policy behavior were measured.

The workbench replays the saved relation. Changing an input performs no new proof. The “complete” comparison is an authored contract, not an inferred or automatic repair. Harsh Kashyap and Codex produced this independent experiment; the original authors have not reviewed or endorsed it.
