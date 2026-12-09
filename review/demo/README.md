# Guided toolkit demonstration

[Start with the Census Data Visualization Guidance website](https://emolfino-census.github.io/data_viz_guidance/).

[**Open the guided notebook in Google Colab**](https://colab.research.google.com/github/MJacksDON/data_viz_guidance/blob/maya-week8-final-handoff/review/demo/Census_Polished_Demo.ipynb)

This demonstration follows one question through guidance, Python, R, comparison checks, uncertainty, and coverage across the ten assigned pages. It is a presentation aid for the proposed toolkit, not a deployed Census website feature.

## One analytical snapshot

The notebook obtains code and data at **`f1bebfbee484bf35100a82a25cb0ebbffe5e5f2e`**. The notebook itself is a later wrapper. It does not reset or overwrite an existing checkout at a different version, change the analytical scripts, or replace saved website figures. Results are written outside the source checkout.

That snapshot passed [the four-job workflow](https://github.com/MJacksDON/data_viz_guidance/actions/runs/48071388178). The demonstration preparation also executed both languages locally with Python 3.12.16 and R 4.5.3: all ten R jobs completed, the existing 19 Histogram groups and 71 other-example groups passed, and the Florida foreground example matched at $5,000, $10,000 and $20,000 widths. This was actual local execution, not a test in the presenter's Colab account or an independent participant session. Run and retain your own results before a live presentation.

## Prepare off camera

1. Open the Colab notebook and save a copy in Drive. Use a Python runtime; no GPU is needed.
2. Run the three preparation cells in section 0, or use Run all. Allow several minutes for setup and full comparisons. The narrow distribution requirements are used only if packages are missing or too old. R is installed only if missing in a Colab root runtime.
3. Confirm the READY line, all ten R statuses, and the 19 + 71 comparison results. A failing cell stops preparation; retain the error.
4. In section 7, enable `DOWNLOAD_FILES` and run the cell. Download the self-contained HTML viewer and the generated output ZIP. Save/download the executed notebook separately.
5. Open `Census_Demo_Walkthrough.html` locally in a browser. Its images and tables are embedded. Public website/source links require internet access.

No separate CSV upload or Census API key is needed for this saved-data route. Fresh Census retrieval is a separate Python acquisition task.

## Short recorded demonstration

Use the viewer's numbered navigation in order:

1. **Guidance:** one observation is a county median, using the 2020-2024 ACS 5-Year B19013 data.
2. **Python:** Florida, 67 counties, zero exclusions; the $70,000 to under $80,000 interval has 19 counties.
3. **R + checks:** the same data/settings; county records, bin counts and summary match.
4. **Uncertainty:** a separate 2024 ACS 1-Year state example; Florida $77,735, published 90% MOE $564, endpoints $77,171 and $78,299.
5. **Coverage:** actual all-ten R status and existing comparison groups.
6. **Handoff:** the reproducible path and the remaining human review.

Keep the recorded demonstration at or below **3:00**, including screen switches. Describe the viewer as prepared results. It accompanies **Slide 9 in the rebuilt 15-slide full-project deck**. Skip the expandable three-state detail, bin-width changes, and live reruns in this short recording. The re-recorded full-project PowerPoint has been supplied; playback and viewing-link checks remain pending.

## Optional extended sponsor interaction

The following interaction is separate from the three-minute recorded demo. Use it only in an extended interactive session.

After the prepared walkthrough, return to section 6 in the notebook. Keep Florida fixed, choose `bin_width = 5000`, enable `RUN_INTERACTIVE`, and run the cell. It executes both original scripts into a new folder and compares the outputs. Expect 67 included counties, zero exclusions, and the PASS message. If useful, repeat with 20000.

Ask what changed in the bar pattern and what stayed fixed. Record observations as discussion feedback, not as a completed independent usability study. The prepared HTML viewer does not change when the optional notebook cell is rerun.

If the live rerun is unavailable, show the saved viewer and identify it as prepared output. Do not call it a successful new execution.

## Review boundaries

Source/method review, full rendered-page accessibility evaluation, independent user outcomes, and sponsor acceptance/publication remain separate activities. The viewer includes headings, descriptions, exact-value tables and ordinary keyboard-operable links; these features do not establish Section 508 conformance. All code/data provenance and detailed checks are available in the generated output archive.
