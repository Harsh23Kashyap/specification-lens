# Verification and delivery record

Scientific freeze: `28afcd434a8d902ef8722a40f6cd5a8a657ef092`. Research outputs: `3c0062b`. Tested frontend implementation: `f8f46073b5eaa5b542e27c8bb414fd395898b3a7`. All original 60 scientific file hashes remain unchanged. GitHub rejected the initial unpublished history under email-privacy protection; only commit metadata was reconstructed. The public freeze is `8317d7fabac066110054a03027c306eb22c47c3c`, and the public tested-implementation equivalent is `49e292990bbbae175c95641470882de9583d90c7`. See the complete same-tree mapping in `AMENDMENTS.md`.

## Scientific and code checks

- Seven own tests passed, including unknown handling, output orientation, vacuity versus an input hole, the intention-negative control, corrupted-relation rejection and written-number rejection. Ruff and the browser-script syntax check passed.
- The frozen independent validator checked all 48 cases and all 54 native ambiguity witnesses against separately implemented scalar functions. All exact minima matched. Six native empty-precondition incomplete checks remain visible; there were no added-search unknowns.
- A separately disclosed post-run audit asserted all 34,992 input/output memberships, all 48 minima and all twelve written paired rows. It found zero differences. `AMENDMENTS.md` records its timing and scope; it was not pre-frozen.
- A second Codex agent read the protocol and the six selected study/runner/bridge/audit files through EOF, finding no must-fix issue. This is a bounded code review, not an external reproduction or a compiler proof.
- The six author-released broken/control examples ran through the actual native checker and matched their documented diagnoses. The original Dafny compiler, LLM synthesis and Lean/Verus verification were not executed.

## Actual browser coverage

Real Chrome exercised all six families crossed with all eight variants. Every view exposed 81 relation rows. Both input sliders, the x=y=4 input hole, contradictory/empty-domain/unique-different-intent states, native and minimum witness jumps, the authored complete comparison and focus return were checked. All four disclosures opened, with thirteen paired-table rows including the header and 82 relation-table rows including the header.

Replay, Pause, Continue and finite completion were observed. Both themes were inspected. A real missing-data HTTP404 fixture displayed recovery text, then Reload data restored the application when its data file became available. The normal application had no captured Chrome console errors. No browser extension was disabled or excluded to manufacture a pass.

The shared Styles editor was checked against the exact `ui-page-styles` element. A test CSS variable changed that sheet; Apply exposed the change, and Cancel removed it while application controls continued to work. Source/Styles/Apply/Back/Cancel, keyboard return and text-scale controls were exercised. The formatting palette’s every command, clipboard, print and complete offline HTML-export behavior were not tested.

## Responsive and accessibility checks

Clean IAB observed actual viewport/document widths of 1440/1440, 768/768 and 390/390. At 390 pixels and 200% text, the document remained 390 pixels wide with all four disclosures expanded. Native source-dialog Back was reachable at right 231.48; the main editor’s Source/Save/Download/Cancel actions fit between x20 and x280. Source Back, Shift+Tab return, Cancel and a subsequent Route-slot selection worked. The enlarged skip link remains hidden until focused.

Whole-document axe 4.10.3 ran with WCAG 2A/AA, 2.1AA, 2.2AA and best-practice tags, without node exclusions:

| Actual state | Violations | Passing rules | Incomplete checks |
|---|---:|---:|---|
| Phone 390, 200% text, all disclosures, light | 0 | 50 | color-contrast: 52 nodes |
| Phone 390, 200% text, all disclosures, dark | 0 | 50 | color-contrast: 53 nodes |
| Phone 390, 200% text, source dialog | 0 | 20 | 0 |
| Default 1280, 200% text, light | 0 | 43 | color-contrast: 9 nodes |

The initial expanded-phone scan found two `scrollable-region-focusable` violations. Both table wrappers now have tabindex 0 and distinct named regions. Chrome verified keyboard focus and actual ArrowRight horizontal movement of the paired table, scrollLeft 25.5 at a 390px viewport. The clean IAB immediate measurement confirmed focus but did not show movement; these are separately scoped observations.

Manual token calculations found and repaired dark selected-cell text at 4.47:1; the final pair is 4.95:1. Light secondary text is 6.13:1, light selected text 5.44:1, light control boundaries 3.5:1, dark secondary text 8.17:1 and dark control boundaries 5.2:1. These calculations support the palette; they do not resolve every clipped/overlapping node in axe’s incomplete list. Automated zero violations is not a complete WCAG certification.

Actual screenshots are retained under ignored `website/qa/screenshots/`; responsive opening shots precede the final contrast/scroll-focus changes, and the final source-dialog shot follows them. Raw failing and passing reports are preserved under ignored `website/qa/`. Spoken VoiceOver/NVDA/JAWS testing was not performed. OS reduced-motion emulation was not performed; the preference branch/static alternative and finite/offscreen stop behavior were inspected in code and native motion controls were exercised.

## Design review

The UI six-pillar review scored 20/24; see `website/UI-REVIEW.md` for individual findings. Unslop, Clean Slop and Humanizer were applied, along with the two narrow `npx ui-skills@0.2.4` accessibility/motion guides. The public footer credits Codex assistance. Numeric proxy improvement is never presented as measured human readability or new generic minimization.

## Public delivery

The parent reviewed the explicit 88-path source/license/privacy allowlist. No raw PDFs, acquired native checkout/binaries, private application files, correspondence, credentials or QA screenshots are included. Official contact policy keeps joining/internship outreach on hold; no message was drafted or sent.

[Public workbench](https://harsh23kashyap.github.io/specification-lens/) and [repository](https://github.com/Harsh23Kashyap/specification-lens) are live. The implementation measured below is `114ed8941d0de95ff28e061c6a5820e0cca586e0`, with [successful CI, build and Pages deployment](https://github.com/Harsh23Kashyap/specification-lens/actions/runs/46088601681). That commit replaces a computed-style font-scale read with the already recorded inline value. The scientific files, CSS and HTML remain unchanged by that optimization.

All five hosted HTML, JavaScript, data, font and raw-run assets matched the local build byte-for-byte. Real hosted Chrome exercised the native and minimum witnesses, family/variant selection and the intention-negative control. Fresh Chrome and clean IAB both verified the final font-scale behavior at 390 pixels and 200% text: inline scale 2, large-text state true, heading 80px, document 390. The input hole and minimum witness were checked again in clean IAB. Text scale 100% and temporary viewports were restored. The actual hosted custom 404 response carries its recovery link.

Official [PageSpeed report](https://pagespeed.web.dev/analysis/https-harsh23kashyap-github-io-specification-lens/v6ikzi2fskpm1x0feqf0uq?form_factor=mobile), captured **28 November 2026 at 06:10:54 GMT+5:30**, Lighthouse 13.6.0:

| Final measured device | Performance | Accessibility | Best practices | SEO | FCP / LCP | TBT | Displayed CLS | Speed Index |
|---|---:|---:|---:|---:|---|---|---:|---|
| Mobile, simulated Slow 4G Moto G Power | 98 | 100 | 100 | 100 | 948 / 948 ms | 0 ms | 0 | 3811 ms |
| Desktop | 100 | 100 | 100 | 100 | 271 / 271 ms | 0 ms | 0.008 | 435 ms |

These are one-run simulated lab measurements, with **no CrUX field data**. The earlier report scored 100 performance on both devices and identified a 9 ms named forced-layout read in `app.js`. The narrow inline-value change removed that named diagnostic; the final report above is retained even though mobile Speed Index varied and its score was 98. The two reports do not establish a causal speedup. The first report remains separately recorded; it is not substituted for the latest result.

The remaining unscored cache insight estimates 37 KiB of savings from font/JS resources served with GitHub Pages’ 10-minute cache lifetime. Those provider response headers are outside this static site’s configuration. Desktop’s small 0.008 font-swap layout shift remains visible. No claim of zero layout shift on desktop, repeat-visit field performance or spoken accessibility follows from the scores.

Final quality-record commits may follow the measured implementation. They update documentation only; the hosted frontend bundles remain byte-identical to the measured build. The final repository HEAD and final CI run are recorded in the delivery handoff.
