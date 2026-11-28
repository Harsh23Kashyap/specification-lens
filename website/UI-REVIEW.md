# UI review

Audited against `UI-SPEC.md` using actual recorded results, real Chrome interaction, and clean IAB at 1440, 768 and 390 pixels. The screenshots are private QA artifacts, not bundled with the public site. This is a Codex design/implementation review, not an independent human accessibility certification.

| Pillar | Score | Evidence and remaining limit |
|---|---:|---|
| Copywriting | 3/4 | The main result states four smaller witnesses, eight ties and median zero. Controls name concrete actions; implementation/compiler/readability boundaries are explicit. Raw native JSON is technical and stays in a disclosure. |
| Visuals | 4/4 | The opening fork depicts the actual `(0,0,0,1)` witness. The paired plot carries every test subject; the relation map and numbered outputs come from saved data. Phone/tablet use readable paired lists instead of shrinking chart labels. |
| Color | 3/4 | One cobalt selection/minimum series, neutral native series, semantic conflict labels, instant theme changes. Manual checking caught and fixed a dark shade at 4.47:1; light control borders are 3.5:1. The shared editing utility retains its separate legacy colors. |
| Typography | 3/4 | Locally hosted Epilogue variable face, readable sentence case, natural three-line display headline and tabular numbers. Dense source/diagnostic text remains a specialist view. Text scaling is real, including the 200% layout. |
| Spacing | 4/4 | The four-pixel spacing system and consistent edges hold at the three tested widths. Real 200% editor overflow and a leaking enlarged skip link were corrected; document width matches the viewport. |
| Experience | 3/4 | All 48 contract views, both sliders, native/minimum witness buttons, authored comparison, negative controls, four disclosures, theme, finite motion, source Apply/Back/Cancel and actual missing-data recovery were exercised. Spoken screen-reader, clipboard/print and every formatting command remain untested. |

Overall: **20/24**. No task-blocking layout issue remains in the tested application states. Mobile’s complete twelve-row comparison is deliberately long; the opening action jumps directly to the workbench.

## Repairs made during the audit

- Moved overlapping SVG annotation text away from the input gate. Increased figure labels and replaced the dense plot with paired lists below 900 pixels.
- Changed the skip-link hiding rule from a fixed negative top value to a size-relative transform, so 200% text no longer leaks a line into the page.
- Wrapped both the source-dialog header and the main editing action row. Source, Save, Download and Cancel are reachable at 390 pixels and 200% text.
- Preserved the owned `ui-page-styles` selector throughout source editing and export. An actual Styles change affected that sheet, and Cancel restored it while application controls continued to work.
- Added keyboard focus and distinct named regions to both horizontal table containers after an expanded-phone axe scan found two unreachable scroll regions. ArrowRight moves the overflowing paired table.
- Increased control boundary contrast and dark selected-cell contrast. Theme foreground/background colors change without a transient low-contrast animation.

## Unslop and motion review

The product-specific fork, numeric witness comparison and exact relation supply the visual interest. There are no decorative gradients, glows, stock illustrations, uppercase tracked labels, fake live activity, looping counters or repeated marketing-card grids. The diagram’s two packets run for a finite two seconds and have Replay/Pause/Continue controls. The same diagram remains understandable when motion is reduced or stopped. No OS reduced-motion emulation was performed; the preference branch and static final state were reviewed in code.

The user authorized implementation without further design questions and requested screenshots of all surfaces, overriding Unslop’s default wait and render limit. The nine passes were applied in order: spacing, color, icons, copy, type, layout, details, visuals and motion. Clean Slop retained non-obvious logic and licenses; Humanizer removed promotional filler without changing measured claims or manufacturing a human author.

Guides: local UI skill and its normal-mode, contract, six-pillar, animation and slop-check references; `npx --yes ui-skills@0.2.4` selected accessibility and motion-performance guides. Unslop by Damir Sokolovsky (@heydamir), [CC BY4.0](https://creativecommons.org/licenses/by/4.0/), pinned source `620163eedb3529d9cd23a3994ed8d287d06f760d`. No skill files or private voice profile are redistributed. Final automated accessibility and hosted performance records belong in `QUALITY.md`.
