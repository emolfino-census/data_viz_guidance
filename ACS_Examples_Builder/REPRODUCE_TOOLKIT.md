---
layout: default
title: Reproduce the Census toolkit
permalink: toolkit-reproduction.html
---

# Reproduce the ten-page Census Visualization Implementation Toolkit
[View the continuation roadmap]({{ '/toolkit-next-steps.html' | relative_url }}).

The ten assigned pages retain their original illustrations and add ACS examples. The all-example runner also contains **Small Multiples**, a supplementary job outside the ten-page denominator. The interactive Histogram lab is a separate component and is not present in the inspected repository baseline.


## First task: reproduce the saved Histogram

This exercise uses the Census data already included in the repository.
It makes no Census API request and requires no API key.

Use Python 3.10 or later. From the complete repository's root directory:

```bash
python -m pip install -r ACS_Examples_Builder/examples/python/04_distributions/requirements.txt
python ACS_Examples_Builder/examples/python/04_distributions/histogram.py --source csv --input-file assets/examples/histogram/histogram_county_data.csv --states Florida Georgia Virginia --bin-width 10000 --output-dir toolkit_runs/first_histogram
```

Open `toolkit_runs/first_histogram/` and inspect:

- `histogram_acs.png`: the generated chart.
- `histogram_summary.csv`: included and excluded county counts.
- `histogram_bins.csv`: bin boundaries and frequencies.
- `histogram_data_table.html`: generated tables for review.

For the supplied data, expect 67 valid Florida observations, 159 Georgia observations, and 133 Virginia observations.
For each state, the sum of bin frequencies must equal its valid county count.

Each observation is a county median household-income estimate.
The chart does not show individual household incomes.

To explore a design choice, rerun with `--bin-width 5000` and a different output directory. Check that the total number of
included counties stays the same.

Generated figures, descriptions, and tables require review before publication. Generation does not automatically update the website
or establish accessibility conformance.

For fresh Census retrieval, follow the separate API instructions below.

### Reproduce the same Histogram in R

The [R reproduction guide]({{ '/histogram-r.html' | relative_url }}) provides the same CSV input, parameters, output filenames, and Python/R comparisons. It uses only R's supplied packages and requires no API key. After installing R, run from the repository root:

```bash
Rscript ACS_Examples_Builder/examples/r/04_distributions/histogram.R --source csv --input-file assets/examples/histogram/histogram_county_data.csv --states Florida Georgia Virginia --year 2024 --bin-width 10000 --output-dir toolkit_runs/r_histogram
python review/verify_histogram_r.py --output-root toolkit_runs/histogram_r_validation
```

The verifier requires Python's distribution dependencies and an Rscript executable. Choose a new or empty validation folder. Read its report and the actual Actions job result. The [ten-page R guide]({{ '/toolkit-r.html' | relative_url }}) provides the other nine verified examples and an all-ten saved-data runner.


## 1. Start from a complete repository

Clone or download the branch under review and keep its directory structure. Open a terminal in the repository root, where `_config.yml`, `assets`, `review`, and `ACS_Examples_Builder` are located. Use Python 3.10 or later.

```bash
python -m pip install -r ACS_Examples_Builder/requirements.txt
python ACS_Examples_Builder/build_acs_examples.py --dry-run
```

A dry run lists jobs without requesting data. It does not prove API access or successful chart generation. Use `python3` instead of `python` if required by your installation. For the saved Histogram in Colab, use the narrower distribution requirements in the first task above; the full requirements include notebook-kernel tooling intended for a separate local environment.

## 2. Generate one example using the Census API

Supply your own activated `CENSUS_API_KEY` through your environment, a secure prompt, or notebook secret facility. Do not save the key in source, command history, screenshots, logs, notebooks, or manifests. The runner uses the API; local-file alternatives are described below.

```bash
python ACS_Examples_Builder/build_acs_examples.py --only scatter_plot --output-root ./toolkit_runs/scatter_plot
```

Replace `scatter_plot` with the selected job below. Use a new output directory for every run so previous files cannot be mistaken for newly generated results.

| Page | Runner job | Expected PNG filename(s) |
|---|---|---|
| Visualizing Uncertainty | `uncertainty` | `uncertainty_acs.png` |
| Nested or Non-Mutually Exclusive Categories | `nested_categories` | `nested_b03002.png`, `nested_dp03.png` |
| Area Chart | `area_chart` | `area_chart.png` |
| Boxplot | `boxplot` | `boxplot_acs.png` |
| Bubble Chart | `bubble_chart` | `bubble_chart.png` |
| Histogram | `histogram` | `histogram_acs.png` |
| Line Graph | `line_graph` | `linegraph_acs_income.png` |
| Population Pyramid | `population_pyramid` | `population_pyramid_acs.png` |
| Scatter Plot | `scatter_plot` | `scatter_plot.png` |
| Stacked Area Chart | `stacked_area` | `stacked_area_florida.png`, `stacked_area_georgia.png` |

For each run, inspect:

- `toolkit_runs/<job>/outputs/<job>/`: original generated files and execution log.
- `toolkit_runs/<job>/assets/examples/<job>/`: generated copies prepared for review.
- `toolkit_runs/<job>/execution_status.csv` and `execution_manifest.json`: recorded outcomes.
- `toolkit_runs/<job>/MARKDOWN_IMAGE_SNIPPETS.md`: draft image references.

The runner requires each job's expected PNG files before recording generation. A `generated_unreviewed` result still needs source, numerical, layout, and accessibility review. Generation does not automatically replace the website's saved figures or reviewed HTML tables. Some published layouts were subsequently adjusted by `review/rebuild_reviewed_acs_layouts.py`; read its instructions before refreshing those assets.

The [generated-output review record](https://github.com/MJacksDON/data_viz_guidance/blob/maya-week8-final-handoff/review/GENERATED_OUTPUT_REVIEW.md) documents the later generator corrections, retained Week 7 replay inputs, and human review checklist. New Bubble/Scatter manifests distinguish completed API execution from a local-input run. Original manifests and their `generated_unreviewed` status remain preserved; subsequent review is recorded separately.

## 3. Run exactly the ten assigned jobs

```bash
python ACS_Examples_Builder/build_acs_examples.py --only uncertainty nested_categories line_graph area_chart bubble_chart scatter_plot population_pyramid boxplot stacked_area histogram --output-root ./toolkit_runs/assigned_ten --continue-on-error
```

Without `--only`, the runner also executes Small Multiples. Report ten-page coverage and ten-job reproduction separately from this supporting example. Record Python/library versions, source/ref, environment, successful jobs, failures, and assistance. A maintainer-led run is separate from an automated replay.

## 4. Check the saved numerical evidence without API access

```bash
python review/check_toolkit_delivery.py --check-cli
python review/check_supplied_acs_data.py
python -m unittest discover -s review/tests -p "test_*.py"
```

The first command checks ten-page file references and the Python command-line entry points. The second recalculates the existing saved-data arithmetic checks and writes `review/ACS_DATA_CHECKS.json`; it makes no API request. The unit tests use explicitly synthetic temporary category inputs to test export completeness and rejection of inconsistent partitions. They are not Census evidence or participant results.

The website's original saved Nested Categories result CSV predates the raw-count export correction. Its percentages can be checked, but it omits raw B03002 child counts and DP03 counts. A separate complete supplied export is now bundled as [the Nested Categories replay input](examples/r/data/nested_categories.csv), with source hashes and transformations in the [input provenance record](examples/r/data/provenance.json). The ten-page comparison suite executes both Python and R on this input and checks partitions, denominators, and overlap. The corrected generator also retains raw fields on new runs. Review the replay input and refresh provenance before replacing the website's saved CSV, reviewed table, and figures together; the newer replay input does not retroactively change the historical published outputs.

## 5. Use local inputs when appropriate

The individual scripts support CSV/Excel inputs and Python DataFrames; these modes do not request Census data. Follow their schemas:

- [Bubble Chart and Scatter Plot](examples/python/01_bubble_scatter/README.md)
- [Time-series charts](examples/python/02_time_series/README.md)
- [Uncertainty, Nested Categories, Population Pyramid](examples/python/03_components/README.md)
- [Boxplot and Histogram](examples/python/04_distributions/README.md)

The static Boxplot and Histogram saved county inputs can be replayed directly using the distribution README. Other published result tables may need an explicit schema conversion to serve as input. Do not silently relabel a result table as a raw extract. Local input provenance, units, year, geography, denominators, and uncertainty remain the analyst's responsibility.

The repository-level `RUN_ALL_ACS_EXAMPLES.ipynb` provides a packaged API workflow. Previously referenced per-chart notebooks are not bundled in these four Python folders. All ten assigned pages have separately documented CSV/data.frame R counterparts; see the [ten-page R guide]({{ '/toolkit-r.html' | relative_url }}). R API/Excel acquisition is not implemented.

## 6. Review the rendered site and hand off the contribution

A GitHub Markdown preview does not evaluate Jekyll Liquid expressions. Review the built GitHub Pages site under its configured base path. Check original and ACS figures, readable tables, download links, noncolor distinctions, contrast, zoom/reflow, keyboard operation where relevant, and screen-reader behavior. A nonempty image description or successful site build is only one check.

Record findings by page, commit, expected behavior, observed result, reviewer, correction, and retest. See [the ten-page readiness record](../review/TOOLKIT_READINESS.md). Sponsor acceptance, independent reproduction, manual accessibility review, and code execution remain distinct outcomes.
