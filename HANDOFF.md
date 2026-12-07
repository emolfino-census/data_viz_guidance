# Handoff: Family D chart guidance and accessibility work

This file is the starting point for anyone who continues the work in this fork. It says what was delivered, where each piece lives in the repository, what was tested, and what the Census Bureau still needs to decide.

The site is draft guidance. It is not an official Census Bureau site.

## Test status in one paragraph

Every test that was run passed, with no known failures. The tests were automated checks on all 11 page files and manual spot checks on four pages. Automated checks cover only a set list of rules, and the manual checks reached four of the 11 page files, so these results are not a full Section 508 review. A full Section 508 review, including testers who use assistive technology every day, is recommended before the guide is treated as a federal standard. Nothing here claims full accessibility. The script reruns show that the scripts rebuild the published outputs. They do not validate the statistical methods.

Details are in [docs/handoff/test-results.md](docs/handoff/test-results.md).

## What was delivered

The work covers ten guidance pages, which are 11 files because Grids and Gridlines has two files:

- `component/508.md`
- `component/Color.md`
- `component/InteractiveChart.md`
- `component/Note.md`
- `component/MobileDesign.md`
- `component/Grids.md`
- `visualization_type/Grids.md`
- `visualization_type/PieChart.md`
- `visualization_type/DonutChart.md`
- `visualization_type/SankeyDiagram.md`
- `visualization_type/Treemap.md`

The goals were to make the charts usable by people who cannot see them or who do not use a mouse, to back each example with code that reruns on public Census Bureau data, and to leave test steps that Census staff can repeat.

The first group of pages was merged into the sponsors' repository (pull request #9, November 16, 2026). Everything after that is in this fork as separate changes that can be adopted one at a time. Compared with the sponsors' main branch, this fork changes more than 100 files, most of them new example scripts, saved data tables, and images.

## Where to find things

| Need | Location |
| --- | --- |
| Each change, with its files, reason, and test | [docs/handoff/change-list.md](docs/handoff/change-list.md) |
| Test results and what they do and do not show | [docs/handoff/test-results.md](docs/handoff/test-results.md) |
| Steps to repeat the manual checks and to run a full screen-reader pass | [docs/handoff/manual-test-steps.md](docs/handoff/manual-test-steps.md) |
| How the Interactive Chart Python rebuilds are organized and rerun | [docs/handoff/interactive-chart-rebuilds.md](docs/handoff/interactive-chart-rebuilds.md) |
| Image and alt text counts before the work began (November 1, 2026) | [docs/handoff/image-baseline-2026-11-01.md](docs/handoff/image-baseline-2026-11-01.md) |
| How to set up Python, rerun the chart scripts, and add an accessible figure | [examples/README.md](examples/README.md) |
| How to run the automated accessibility checker | [examples/accessibility_check/README.md](examples/accessibility_check/README.md) |
| The shared figure template | [_includes/accessible-figure.html](_includes/accessible-figure.html) |
| Test steps and publication checklist on the site | [component/508.md](component/508.md) |

## Repository orientation

GitHub Pages builds the site with Jekyll from the `main` branch.

- The page files are in `component/` and `visualization_type/`.
- The shared layout is `_layouts/default.html`.
- The reusable parts are in `_includes/`. The Python code shown on pages is kept in `_includes/code/`.
- The example scripts and saved data are in `examples/family_d/`.
- The chart images and dashboards are in `assets/family-d/`.
- The checker is in `examples/accessibility_check/`.

The folder names `family_d` and `family-d` are file locations only. They do not appear on the pages.

To make a change:

1. Fork the repository on GitHub, create a branch for one change, and edit the files on that branch.
2. Open a pull request into `main` that says what changed, which files it touches, why, and how it was tested.
3. After merging, wait for the GitHub Pages build to finish on the repository's Actions tab, and then check the live page.
4. To build and check the site on a computer before opening a pull request, install Ruby, Bundler, Node.js, and Chrome, and then follow [examples/accessibility_check/README.md](examples/accessibility_check/README.md). The checker builds the site, checks it, and saves the built pages in its output folder.
5. When a script changes, update its display copy in `_includes/code/` as described in [docs/handoff/interactive-chart-rebuilds.md](docs/handoff/interactive-chart-rebuilds.md).

The live site for this fork is https://jjjessah.github.io/data_viz_guidance/.

## Decisions and tasks for the Census Bureau

These items are open at handoff.

1. **Which changes to adopt.** Each change in the [change list](docs/handoff/change-list.md) stands on its own. The accessible chart pattern can be adopted without the page tools panel, and the scripts without the layout changes.
2. **The GitHub Actions workflow.** A workflow on the `checker-results-on-github` branch of this fork runs the checker after each commit. If adopted, every pull request would show whether it broke an accessibility rule, a checklist link, or a code panel. The Census Bureau decides whether the workflow belongs in its repository.
3. **Data sources.** The PSEO flows file (Sankey Diagram page) and the SAIPE SNAP file (Treemap page) are public Census Bureau releases that are not hosted on data.census.gov. The Census Bureau decides whether they are acceptable sources or whether the examples should move to data.census.gov tables.
4. **License file.** The repository has no license file, although the statement of work says work products will be published under open-source or Creative Commons licenses.
5. **Refresh schedule.** The saved data tables need a schedule for refreshing when new releases come out. Four scripts (donut, Maryland commute, New York commute, and ownership) have a `--refresh` option that downloads new data and needs a free Census Data API key. The other scripts read saved tables only. See [examples/README.md](examples/README.md).
6. **Full screen-reader pass.** The manual checks covered four of the 11 page files. The steps for a full pass over all 11 files, with NVDA on Windows, VoiceOver on macOS, and VoiceOver on iOS, are in [docs/handoff/manual-test-steps.md](docs/handoff/manual-test-steps.md).

Known differences that are expected or minor:

- Two map preview images that the Interactive Chart page does not display can come out slightly different when the scripts are rerun. Their colors, labels, and values matched.
- The code-panel check reports the Irish ancestry map's display copy (`_includes/code/irish_eyes_map.py`) as different from its script. The only difference is the two Jekyll lines at its top and bottom that stop Jekyll from reading the code as template text. That difference is expected.

## Suggested next steps

1. Run the full accessibility review described above.
2. Move the Grids pages onto the shared figure template. Four figures use it today: two on the Pie Chart page, one on the Donut Chart page, and one on the Sankey Diagram page. The two Grids charts share one data table, so that table needs restructuring first.
3. Adopt the automated checks so each pull request is checked.

## Secrets

No Census Data API key is stored anywhere in this repository, and none is needed to rerun the scripts, because they read saved tables. Do not paste a key into a script, a data file, a page, or any other file, and do not commit one. See [examples/README.md](examples/README.md) for how the optional key is handled.
