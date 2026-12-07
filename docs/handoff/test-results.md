# Test results

Every test that was run passed, with no known failures. These results come from automated checks and manual spot checks, not from a full Section 508 review. A full Section 508 review is recommended before the guide is treated as a federal standard. The full-pass steps are in [manual-test-steps.md](manual-test-steps.md).

Back to [HANDOFF.md](../../HANDOFF.md).

## Final results

Results come from the pull-request history of this fork, the final checker run, the rerun of all 15 scripts, and the manual tests. Starting points come from the November 1, 2026 baseline in [image-baseline-2026-11-01.md](image-baseline-2026-11-01.md) and the checker run before the November edits.

| Measure | Starting point | Final result | What it shows |
| --- | --- | --- | --- |
| Pages following the team structure and merged by the sponsors | 0 of 10 (at the start) | 10 of 10; merged by the sponsors | Required pages delivered |
| Images with alt text that describes the chart | 0 of 32 image references (generic labels) | 42 of 42; 36 state a number from the chart | The tool confirms alt text is present; the wording was written and checked by hand |
| axe-core failures on the 11 page files | 477 findings (before the November edits) | 0 at 1280 px and 390 px | Automated rules only; not a full Section 508 review |
| Checklist links reaching their sections | Not measured | 144 of 144 | Link check passed |
| Code panels matching their scripts | 6 of 6 chart scripts (checked November 21, 2026) | 20 of 21 identical; the 21st differs only by two required Jekyll lines | Each page shows the code that drew its chart |
| Scripts that rerun without an API key | 0 examples | 15 of 15; 7 chart images and 3 dashboards identical | Outputs rebuild; methods not separately validated |
| Chart figures built with the accessible-figure include | 0 of 4 planned | 4 of 4: two on the Pie Chart page, one on the Donut Chart page, one on the Sankey Diagram page | All three pages that use it passed the manual checks |
| Manual spot checks | Not recorded | Passed on four pages (VoiceOver, keyboard, 200% zoom, narrow width) | A spot check, not a full review |
| Where the work sits | Not applicable | Pages merged by the sponsors; later work kept as separate changes in this fork | Modular changes the sponsors can adopt selectively |

## Automated checks

The checker in [examples/accessibility_check/](../../examples/accessibility_check/README.md) builds the site, serves it on the local computer, and records axe-core results, page width, image loading, and the checklist link check.

- Before the November 2026 edits, the checker reported 477 findings on the 11 page files. After the edits it reported zero, and a GitHub Actions run of the same check passed.
- The checker was rerun on December 4, 2026 against the `main` branch of this fork. It found zero axe-core failures on all 11 files at a 1280-pixel desktop width and a 390-pixel phone width, no page wider than the screen, and no image that failed to load.
- All 144 "Read the full section" links in the publication checklists reached a heading that exists.
- 20 of the 21 code copies shown on the pages were identical to their scripts. The 21st, the Irish ancestry map, differs only by the two lines that stop Jekyll from reading the code as template text. Those lines were added on purpose.
- The checker found alt text on all 42 images on the 11 files. Thirty-six of them state at least one number from the chart.

An automated scan tests a defined set of rules and catches only part of the possible problems. "0 failures" does not mean a page is accessible.

## Manual spot checks

Manual checks were run on the live site on a Mac. They covered four of the 11 page files, so there are no manual screen-reader results for the other seven.

| Date | Pages | What was run | Result |
| --- | --- | --- | --- |
| November 29, 2026 | Treemap and Pie Chart | VoiceOver in Safari and Chrome; keyboard-only use in Safari and Chrome; 200% zoom in Safari; width check at 640 and 320 pixels in headless Chrome; Chrome as a second browser | All passed |
| December 5, 2026 | Donut Chart and Sankey Diagram | VoiceOver in Safari; keyboard-only pass; 200% zoom; narrow window | Both pages passed |

On the Treemap and Pie Chart pages, VoiceOver read the headings in order, the alt text in full, and each data table cell with its column header, and every link name made sense on its own. Every control worked with the keyboard alone and showed a visible focus outline. At 200% zoom and at 320 pixels wide, the page did not scroll sideways; only data tables and code boxes scrolled inside their own boxes. The hidden "Skip to main content" link and the home link in the top bar appeared when they received focus.

Safari skips links when Tab is pressed unless its "Press Tab to highlight each item on a webpage" setting is on, so Safari was tested with that setting on.

## Contrast

The site banner text sits on a color gradient, which axe-core cannot measure. On November 29, 2026 it was checked by hand with the WebAIM Contrast Checker: white text measured 7.36:1 on `#155799` and 6.29:1 on `#0f6e45`. Both meet the 4.5:1 minimum for normal text. This confirms only the banner items. It is not a full contrast review of the site.

## Layout fixes

In the final build, each of the 11 page files has a page title, a working "Skip to main content" link, and one main heading. The same layout has labeled menus, a Menu button on phones, darker site colors, and the Page tools panel with its optional in-browser check.

## Script reruns

All 15 scripts (six chart-image scripts and nine Interactive Chart view scripts) were rerun from a fresh copy of the fork in a new Python environment with no Census API key set. All 15 finished without errors. The seven chart images and the three HTML dashboards matched the committed files exactly. Two extra map preview images that the Interactive Chart page does not display came out with small differences in how the map shapes were drawn, while their colors, labels, and values matched.

For the Interactive Chart rebuilds, the values compared against the Tableau dashboards matched: Terrell County at 20.0% ±10.5 on the Irish ancestry map; U.S. any coverage at 92.0% in 2022 and 92.1% in 2023; Massachusetts at 97.4%; a 2021 marriage rate of 14.9 and divorce rate of 6.9; and Texas at 16.9 against the U.S. at 14.9. These checks confirm the listed values only.

The reruns show that the scripts rebuild the published outputs. They do not validate the statistical methods. They are not a full accessibility, statistical, or code review.
