# Census Visualization Implementation Toolkit
## Delivery and review package
**Maya R. Jackson | DATA 690 | December 8, 2026**

[**Start with the Census Data Visualization Guidance website**](https://emolfino-census.github.io/data_viz_guidance/)

Choose a chart, follow its guidance, run the matching Python or R example with the documented Census data, and check the result.

This toolkit connects ten existing guidance pages to public American Community Survey (ACS) examples, supporting tables, downloadable data, reproducible code, and validation evidence. It contributes to the sponsor's shared website and its goal of helping developers put visualization guidance into practice.

**Delivery status:** Earlier guidance and readiness contributions were merged through [PR #11](https://github.com/emolfino-census/data_viz_guidance/pull/11) and [PR #15](https://github.com/emolfino-census/data_viz_guidance/pull/15). The latest ten-page R implementations and generator corrections are proposed in [PR #17](https://github.com/emolfino-census/data_viz_guidance/pull/17), open and unmerged at this December 8 status check. The current website and proposed additions are separate review targets.

## Presentation and academic companion materials

The rebuilt **15-slide full-project presentation** is the current deck. It covers the sponsor's problem, group and individual scope, development, ACS data, results, KPI performance, lessons, and continuation. Slide 9 contains a prepared demonstration of **no more than three minutes**. Slide 14 closes with the handoff priorities, and Slide 15 lists sources.

**Recorded PowerPoint supplied:** Maya has provided the re-recorded 15-slide presentation. Upload to the UMGC folder is planned; the replacement viewing link awaits upload, playback, and recipient-access confirmation. The earlier recording remains superseded for this handoff. The recorded presentation, matching script, and cumulative report are companion materials shared separately with authorized recipients. Restricted course and recording links are omitted from this public repository.

[Open the public guided demonstration instructions](https://github.com/MJacksDON/data_viz_guidance/blob/maya-week8-final-handoff/review/demo/README.md) for the implementation walkthrough, preparation steps, and saved-output fallback.

### Implementation and demonstration versions

- Historical correction/implementation evidence remains pinned to `38ba6f544876217705d201ee3f8a0e5d28c74bd4`.
- The guided demonstration uses analytical code/data at `f1bebfbee484bf35100a82a25cb0ebbffe5e5f2e`.
- Its notebook wrapper is pinned at `3e94cba04a17f1433588cfff838709224d3ad352`; [the corresponding workflow](https://github.com/MJacksDON/data_viz_guidance/actions/runs/48078361032) completed successfully for that commit.
- Later documentation commits require their own checks. Preserve the version attached to each evidence record.

## Open the materials
| Resource | What to review |
|---|---|
| [Census visualization guidance website](https://emolfino-census.github.io/data_viz_guidance/) | The sponsor's existing project website and the user's starting point |
| [Proposed ten-page guidance and asset index](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/review/PAGE_AND_ASSET_INDEX.md) | Guidance sources, original illustrations, ACS figures, and tables |
| [Python reproduction instructions](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/REPRODUCE_TOOLKIT.md) | Saved-data first task and separate Census API acquisition route |
| [R implementation guide](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/r/README.md) | Ten saved-CSV/data.frame examples and the all-example runner |
| [Download the tested source/data snapshot (ZIP)](https://github.com/MJacksDON/data_viz_guidance/archive/38ba6f544876217705d201ee3f8a0e5d28c74bd4.zip) | The complete repository at the tested implementation commit |
| [Guided demonstration notebook](https://github.com/MJacksDON/data_viz_guidance/blob/maya-week8-final-handoff/review/demo/README.md) | One fixed snapshot, a prepared recording viewer, and an optional live bin-width rerun |
| [Sponsor pull request #17](https://github.com/emolfino-census/data_viz_guidance/pull/17) | Proposed changes, current checks, and sponsor review |
| [Correction and review record](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/review/GENERATED_OUTPUT_REVIEW.md) | Retained historical outputs, separate corrections, and pending human decisions |
| [Continuation roadmap](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/review/TOOLKIT_NEXT_STEPS.md) | Priorities for the next cohort |

The download contains source files and data; extract it and keep the folder structure. Use the linked instructions to run examples. R uses saved CSV or data.frame inputs; R API/Excel acquisition is not implemented. Existing guides contain GitHub Pages template links; the direct source links below provide a GitHub review route.

## See two examples
### Histogram: understand the observation
![Saved ACS Histogram showing counts of county median household-income estimates in income intervals. Use the linked counts and source data for exact values.](https://raw.githubusercontent.com/MJacksDON/data_viz_guidance/38ba6f544876217705d201ee3f8a0e5d28c74bd4/assets/examples/histogram/histogram_acs.png)

[Bin counts](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/assets/examples/histogram/histogram_bins.csv) and [county source data](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/assets/examples/histogram/histogram_county_data.csv).

Each observation is a county median household-income estimate, not an individual household income. The saved 2020-2024 ACS 5-Year B19013 exercise includes Florida (67 counties), Georgia (159), and Virginia (133): 359 observations. Product, period, geography, and units must accompany each example.

### Uncertainty: keep the margin of error visible
![Saved Uncertainty example displaying ACS state median household-income estimates with their published margins of error. Read the linked CSV for exact estimates and margins.](https://raw.githubusercontent.com/MJacksDON/data_viz_guidance/38ba6f544876217705d201ee3f8a0e5d28c74bd4/assets/examples/uncertainty/uncertainty_acs.png)

[Exact estimates and margins](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/assets/examples/uncertainty/uncertainty_acs.csv).

This example uses the 2024 ACS 1-Year product. The Florida estimate is $77,735 with a published 90% margin of error of $564; displayed endpoints are $77,171 and $78,299. It is a different product/geography from the county Histogram.

These are retained saved examples. Later correction outputs are linked in the correction record. Original illustrations and saved website figures remain available.

## Explore all ten pages
| Chart or component | Sponsor website | Proposed source | Matching code |
|---|---|---|---|
| Area Chart | [Current website](https://emolfino-census.github.io/data_viz_guidance/areachart.html) | [Proposed guidance](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/visualization_type/AreaChart.md) | [Python](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/python/02_time_series/area_chart.py) / [R](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/r/02_time_series/area_chart.R) |
| Boxplot | [Current website](https://emolfino-census.github.io/data_viz_guidance/boxplot.html) | [Proposed guidance](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/visualization_type/Boxplot.md) | [Python](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/python/04_distributions/boxplot.py) / [R](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/r/04_distributions/boxplot.R) |
| Bubble Chart | [Current website](https://emolfino-census.github.io/data_viz_guidance/bubblechart.html) | [Proposed guidance](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/visualization_type/bubblechart.md) | [Python](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/python/01_bubble_scatter/bubble_chart.py) / [R](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/r/01_bubble_scatter/bubble_chart.R) |
| Histogram | [Current website](https://emolfino-census.github.io/data_viz_guidance/histogram.html) | [Proposed guidance](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/visualization_type/Histogram.md) | [Python](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/python/04_distributions/histogram.py) / [R](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/r/04_distributions/histogram.R) |
| Line Graph | [Current website](https://emolfino-census.github.io/data_viz_guidance/linegraph.html) | [Proposed guidance](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/visualization_type/LineGraph.md) | [Python](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/python/02_time_series/line_graph.py) / [R](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/r/02_time_series/line_graph.R) |
| Population Pyramid | [Current website](https://emolfino-census.github.io/data_viz_guidance/populationpyramid.html) | [Proposed guidance](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/visualization_type/PopulationPyramid.md) | [Python](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/python/03_components/population_pyramid.py) / [R](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/r/03_components/population_pyramid.R) |
| Scatter Plot | [Current website](https://emolfino-census.github.io/data_viz_guidance/scatterplot.html) | [Proposed guidance](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/visualization_type/ScatterPlot.md) | [Python](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/python/01_bubble_scatter/scatter_plot.py) / [R](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/r/01_bubble_scatter/scatter_plot.R) |
| Stacked Area Chart | [Current website](https://emolfino-census.github.io/data_viz_guidance/stackedareachart.html) | [Proposed guidance](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/visualization_type/StackedAreaChart.md) | [Python](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/python/02_time_series/stacked_area.py) / [R](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/r/02_time_series/stacked_area.R) |
| Visualizing Uncertainty | [Current website](https://emolfino-census.github.io/data_viz_guidance/uncertainty.html) | [Proposed guidance](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/component/Uncertainty.md) | [Python](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/python/03_components/uncertainty.py) / [R](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/r/03_components/uncertainty.R) |
| Nested Categories | [Current website](https://emolfino-census.github.io/data_viz_guidance/nested.html) | [Proposed guidance](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/component/NestedCategories.md) | [Python](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/python/03_components/nested_categories.py) / [R](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/r/03_components/nested_categories.R) |

The website column points to the current sponsor baseline; proposed sources and code are pinned to the tested snapshot. A passing code check does not mean those proposed changes are already published.

## Try one example
1. Download the tested snapshot above, extract it, and open a terminal in its repository root.
2. With Python 3.10 or later installed, use the narrower Histogram dependencies and the bundled CSV:

```bash
python -m pip install -r ACS_Examples_Builder/examples/python/04_distributions/requirements.txt
python ACS_Examples_Builder/examples/python/04_distributions/histogram.py --source csv --input-file assets/examples/histogram/histogram_county_data.csv --states Florida Georgia Virginia --bin-width 10000 --output-dir toolkit_runs/first_histogram
```

3. Open the new figure, summary CSV, bin CSV, and HTML table in `toolkit_runs/first_histogram`. Expect 67, 159, and 133 valid county observations, respectively. Bin frequencies must sum to the valid count for each state.
4. With R installed and PNG/SVG graphics support available, reproduce the matching saved-data Histogram:

```bash
Rscript ACS_Examples_Builder/examples/r/04_distributions/histogram.R --source csv --input-file assets/examples/histogram/histogram_county_data.csv --states Florida Georgia Virginia --year 2024 --bin-width 10000 --output-dir toolkit_runs/r_histogram
```

Use new or empty output folders. These saved-data routes need no Census API key. Generation alone does not establish analytical agreement; follow the guides for the Python/R comparisons. Fresh API retrieval uses the separate Python instructions and your own securely supplied key.

[Run all ten saved R examples](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/ACS_Examples_Builder/examples/r/run_all.R).

## Inspect the evidence
**Tested implementation commit:** `38ba6f544876217705d201ee3f8a0e5d28c74bd4`.

- [Fork validation run](https://github.com/MJacksDON/data_viz_guidance/actions/runs/47917097352): completed successfully.
- [Sponsor PR validation run](https://github.com/emolfino-census/data_viz_guidance/actions/runs/47917112349): completed successfully.
- [Nine-example Python/R comparison](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/review/evidence/r_toolkit/verification.json): 71 check groups.
- [Separate Histogram comparison](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/review/evidence/histogram_r/verification.json): 19 check groups.
- [Generator correction record](https://github.com/MJacksDON/data_viz_guidance/blob/38ba6f544876217705d201ee3f8a0e5d28c74bd4/review/GENERATED_OUTPUT_REVIEW.md): four saved-data job replays and seven regression tests.

These records describe their own checked-out versions and environments. The delivery index is a later documentation addition; inspect the current PR checks for its actual commit rather than assigning older passes to it.

## Review and continuation
Pending work includes human source/method review, full rendered-page accessibility evaluation, independent reproduction and an unfamiliar-user task session, and sponsor acceptance/publication. Automated comparisons do not establish Section 508 conformance or successful independent use.

The separate local interactive Histogram lab and planned Uncertainty controls are not delivered website features in this snapshot. Small Multiples is supplementary and outside the ten-page coverage count.

Please provide feedback on:
1. Whether the starting point and instructions are clear.
2. Which source, presentation, or accessibility issues should be addressed first.
3. Which maintenance or extension work should be prioritized for the next cohort.

This index supplies the public implementation review route. Academic submission, recording playback, recipient access, and sponsor-session outcomes should be recorded separately.
