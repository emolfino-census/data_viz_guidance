---
layout: default
title: Reproduce the ten-page toolkit in R
permalink: toolkit-r.html
---

# Reproduce the ten-page toolkit in R

Choose a chart on the Census guidance website, follow its design guidance, run the matching R or Python example with the documented Census data, and check the figure against its data table and validation results. All ten assigned pages now have independently executable R counterparts for **saved CSV and R data.frame inputs**.

## Run all ten saved examples

Install R with PNG and SVG graphics support. No CRAN installation or API key is needed for these R examples. Download or clone the complete branch under review and keep its directory structure. From the repository root, use a **new or empty folder**:

```bash
Rscript ACS_Examples_Builder/examples/r/run_all.R --output-root toolkit_runs/r_all
```

The [runner]({{ '/ACS_Examples_Builder/examples/r/run_all.R' | relative_url }}) reads the [example index]({{ '/ACS_Examples_Builder/examples/r/example_index.csv' | relative_url }}). It writes one folder per chart and `execution_status.csv`, continues to record failures, and exits with a nonzero status if any job fails. A completed job proves generation; use the parity verifiers below to compare calculations.

## Select one example

Each command below runs from the repository root. The linked saved R outputs supplement the existing Python figures and downloads.

| Guidance | R source | Saved input | R results |
|---|---|---|---|
| [Area Chart]({{ '/areachart.html' | relative_url }}) | [R script]({{ '/ACS_Examples_Builder/examples/r/02_time_series/area_chart.R' | relative_url }}) | [CSV]({{ '/ACS_Examples_Builder/examples/r/data/area_chart.csv' | relative_url }}) | [Figure]({{ '/assets/examples/area_chart/r/area_chart.png' | relative_url }}) · [Table]({{ '/assets/examples/area_chart/r/area_chart_table.html' | relative_url }}) · [CSV]({{ '/assets/examples/area_chart/r/area_chart_data.csv' | relative_url }}) |
| [Boxplot]({{ '/boxplot.html' | relative_url }}) | [R script]({{ '/ACS_Examples_Builder/examples/r/04_distributions/boxplot.R' | relative_url }}) | [CSV]({{ '/assets/examples/boxplot/boxplot_county_data.csv' | relative_url }}) | [Figure]({{ '/assets/examples/boxplot/r/boxplot_acs.png' | relative_url }}) · [Table]({{ '/assets/examples/boxplot/r/boxplot_data_table.html' | relative_url }}) · [CSV]({{ '/assets/examples/boxplot/r/boxplot_summary.csv' | relative_url }}) |
| [Bubble Chart]({{ '/bubblechart.html' | relative_url }}) | [R script]({{ '/ACS_Examples_Builder/examples/r/01_bubble_scatter/bubble_chart.R' | relative_url }}) | [CSV]({{ '/ACS_Examples_Builder/examples/r/data/relationships.csv' | relative_url }}) | [Figure]({{ '/assets/examples/bubble_chart/r/bubble_chart.png' | relative_url }}) · [Table]({{ '/assets/examples/bubble_chart/r/bubble_chart_table.html' | relative_url }}) · [CSV]({{ '/assets/examples/bubble_chart/r/bubble_chart_data.csv' | relative_url }}) |
| [Line Graph]({{ '/linegraph.html' | relative_url }}) | [R script]({{ '/ACS_Examples_Builder/examples/r/02_time_series/line_graph.R' | relative_url }}) | [CSV]({{ '/ACS_Examples_Builder/examples/r/data/line_graph.csv' | relative_url }}) | [Figure]({{ '/assets/examples/line_graph/r/linegraph_acs_income.png' | relative_url }}) · [Table]({{ '/assets/examples/line_graph/r/linegraph_accessible_table.html' | relative_url }}) · [CSV]({{ '/assets/examples/line_graph/r/linegraph_acs_income_2024_dollars.csv' | relative_url }}) |
| [Population Pyramid]({{ '/populationpyramid.html' | relative_url }}) | [R script]({{ '/ACS_Examples_Builder/examples/r/03_components/population_pyramid.R' | relative_url }}) | [CSV]({{ '/ACS_Examples_Builder/examples/r/data/population_pyramid.csv' | relative_url }}) | [Figure]({{ '/assets/examples/population_pyramid/r/population_pyramid_acs.png' | relative_url }}) · [Table]({{ '/assets/examples/population_pyramid/r/population_pyramid_acs.html' | relative_url }}) · [CSV]({{ '/assets/examples/population_pyramid/r/population_pyramid_acs.csv' | relative_url }}) |
| [Scatter Plot]({{ '/scatterplot.html' | relative_url }}) | [R script]({{ '/ACS_Examples_Builder/examples/r/01_bubble_scatter/scatter_plot.R' | relative_url }}) | [CSV]({{ '/ACS_Examples_Builder/examples/r/data/relationships.csv' | relative_url }}) | [Figure]({{ '/assets/examples/scatter_plot/r/scatter_plot.png' | relative_url }}) · [Table]({{ '/assets/examples/scatter_plot/r/scatter_plot_table.html' | relative_url }}) · [CSV]({{ '/assets/examples/scatter_plot/r/scatter_plot_data.csv' | relative_url }}) |
| [Stacked Area Chart]({{ '/stackedareachart.html' | relative_url }}) | [R script]({{ '/ACS_Examples_Builder/examples/r/02_time_series/stacked_area.R' | relative_url }}) | [CSV]({{ '/ACS_Examples_Builder/examples/r/data/stacked_area.csv' | relative_url }}) | [Figure]({{ '/assets/examples/stacked_area/r/stacked_area_florida.png' | relative_url }}) · [Table]({{ '/assets/examples/stacked_area/r/stacked_area_data_table.html' | relative_url }}) · [CSV]({{ '/assets/examples/stacked_area/r/stacked_area_acs_data.csv' | relative_url }}) |
| [Visualizing Uncertainty]({{ '/uncertainty.html' | relative_url }}) | [R script]({{ '/ACS_Examples_Builder/examples/r/03_components/uncertainty.R' | relative_url }}) | [CSV]({{ '/ACS_Examples_Builder/examples/r/data/uncertainty.csv' | relative_url }}) | [Figure]({{ '/assets/examples/uncertainty/r/uncertainty_acs.png' | relative_url }}) · [Table]({{ '/assets/examples/uncertainty/r/uncertainty_acs.html' | relative_url }}) · [CSV]({{ '/assets/examples/uncertainty/r/uncertainty_acs.csv' | relative_url }}) |
| [Nested or Non-Mutually Exclusive Categories]({{ '/nested.html' | relative_url }}) | [R script]({{ '/ACS_Examples_Builder/examples/r/03_components/nested_categories.R' | relative_url }}) | [CSV]({{ '/ACS_Examples_Builder/examples/r/data/nested_categories.csv' | relative_url }}) | [Figure]({{ '/assets/examples/nested_categories/r/nested_b03002.png' | relative_url }}) · [Table]({{ '/assets/examples/nested_categories/r/nested_categories_acs.html' | relative_url }}) · [CSV]({{ '/assets/examples/nested_categories/r/nested_categories_acs.csv' | relative_url }}) |
| [Histogram]({{ '/histogram.html' | relative_url }}) | [R script]({{ '/ACS_Examples_Builder/examples/r/04_distributions/histogram.R' | relative_url }}) | [CSV]({{ '/assets/examples/histogram/histogram_county_data.csv' | relative_url }}) | [Figure]({{ '/assets/examples/histogram/r/histogram_acs.png' | relative_url }}) · [Table]({{ '/assets/examples/histogram/r/histogram_data_table.html' | relative_url }}) · [CSV]({{ '/assets/examples/histogram/r/histogram_bins.csv' | relative_url }}) |

### Area Chart

```bash
Rscript ACS_Examples_Builder/examples/r/02_time_series/area_chart.R --source csv --input-file ACS_Examples_Builder/examples/r/data/area_chart.csv --states Florida,Georgia,Virginia --years 2021,2022,2023,2024 --out toolkit_runs/r_area_chart
```

### Boxplot

```bash
Rscript ACS_Examples_Builder/examples/r/04_distributions/boxplot.R --source csv --input-file assets/examples/boxplot/boxplot_county_data.csv --states Florida Georgia Texas Virginia --output-dir toolkit_runs/r_boxplot
```

### Bubble Chart

```bash
Rscript ACS_Examples_Builder/examples/r/01_bubble_scatter/bubble_chart.R --source csv --input ACS_Examples_Builder/examples/r/data/relationships.csv --states Florida,Georgia,Texas,Virginia --out toolkit_runs/r_bubble_chart
```

### Line Graph

```bash
Rscript ACS_Examples_Builder/examples/r/02_time_series/line_graph.R --source csv --input-file ACS_Examples_Builder/examples/r/data/line_graph.csv --states Florida,Georgia,Texas,Virginia --years 2021,2022,2023,2024 --out toolkit_runs/r_line_graph
```

### Population Pyramid

```bash
Rscript ACS_Examples_Builder/examples/r/03_components/population_pyramid.R --source csv --input-file ACS_Examples_Builder/examples/r/data/population_pyramid.csv --states Florida,Georgia --mode percent --out toolkit_runs/r_population_pyramid
```

### Scatter Plot

```bash
Rscript ACS_Examples_Builder/examples/r/01_bubble_scatter/scatter_plot.R --source csv --input ACS_Examples_Builder/examples/r/data/relationships.csv --states Florida,Georgia,Texas,Virginia --out toolkit_runs/r_scatter_plot
```

### Stacked Area Chart

```bash
Rscript ACS_Examples_Builder/examples/r/02_time_series/stacked_area.R --source csv --input-file ACS_Examples_Builder/examples/r/data/stacked_area.csv --states Florida,Georgia --years 2021,2022,2023,2024 --out toolkit_runs/r_stacked_area
```

### Visualizing Uncertainty

```bash
Rscript ACS_Examples_Builder/examples/r/03_components/uncertainty.R --source csv --input-file ACS_Examples_Builder/examples/r/data/uncertainty.csv --states Florida,Georgia,Texas,Virginia --out toolkit_runs/r_uncertainty
```

### Nested or Non-Mutually Exclusive Categories

```bash
Rscript ACS_Examples_Builder/examples/r/03_components/nested_categories.R --source csv --input-file ACS_Examples_Builder/examples/r/data/nested_categories.csv --states Florida,Georgia --out toolkit_runs/r_nested_categories
```

For the Histogram command, input schemas, and three verified bin widths, use the [Histogram R guide]({{ '/histogram-r.html' | relative_url }}).

## Use an R data.frame

Source a chart script into its own environment, read identifiers as character data, and call `run`. Histogram exposes `run_histogram` instead. For example:

```r
example <- new.env()
source("ACS_Examples_Builder/examples/r/03_components/uncertainty.R", local = example)
my_data <- read.csv("ACS_Examples_Builder/examples/r/data/uncertainty.csv",
                    colClasses = "character", check.names = FALSE)
example$run(source = "dataframe", dataframe = my_data,
            states = c("Florida", "Georgia", "Texas", "Virginia"),
            output_dir = "toolkit_runs/r_uncertainty_dataframe")
```

The time-series functions accept `years = 2021:2024`; Pyramid accepts `mode = "percent"` or `"count"`. Input schemas match the corresponding Python example. The bundled CSVs provide working templates. Do not substitute a chart-result CSV that has dropped required raw fields.

## Data and calculations

- Histogram and Boxplot use 2020–2024 ACS 5-Year county median household-income estimates. One row is a county estimate, not a household. Saved inputs contain 359 and 613 valid counties, respectively. Histogram uses the same exact bin membership as Python; Boxplot explicitly uses type-7 linear quartiles and observed 1.5-IQR whiskers.
- Bubble and Scatter use the same four-state 2024 ACS 1-Year income, poverty counts/universe, and population data. Only Bubble encodes population in marker area. Derived poverty percentages do not carry an asserted ratio MOE.
- Area, Line, and Stacked Area replay separate 2021–2024 ACS 1-Year releases. Area shows counts; Line applies the same adjacent-year income/MOE conversion factors to 2024 dollars and leaves gaps for missing releases; Stacked Area reconciles male + female to total. Standard 2020 ACS 1-Year values are excluded.
- Population Pyramid uses actual B01001 age cells for Florida and Georgia from the [official 2024 ACS 1-Year table-based summary file](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/1YRData/acsdt1y2024-b01001.dat). The same 18 age groups and entire-population denominator produce 72 age/sex rows. Florida aggregates agree with the saved Python example.
- Uncertainty retains published 90% MOEs and computes estimate ± MOE without clipping negative lower endpoints.
- Nested Categories uses the complete raw B03002/DP03 export supplied with the executed notebook. It checks partitions, nested races, insurance denominators, and nonnegative overlap. It does not add overlapping private/public coverage as a partition.

The [input provenance record]({{ '/ACS_Examples_Builder/examples/r/data/provenance.json' | relative_url }}) identifies source files, transformations, hashes, and rows. [prepare_r_inputs.py]({{ '/review/prepare_r_inputs.py' | relative_url }}) rebuilds these inputs from the documented source files. The detailed Pyramid cells were obtained from the official bulk table; other saved values were replayed, rather than freshly retrieved through an authenticated API. Python retains its separate acquisition routes. **R API and Excel acquisition are not implemented.**

Expected saved-output rows: Area 12; Boxplot 613 counties plus four summaries; Bubble 4; Histogram 359 counties plus three summaries and bins; Line 16; Pyramid 72; Scatter 4; Stacked Area 8; Uncertainty 4; Nested Categories 2.

## Execute the Python/R checks

With Python and Rscript available, run into new or empty folders:

```bash
python -m pip install -r ACS_Examples_Builder/examples/python/04_distributions/requirements.txt
python review/verify_r_toolkit.py --output-root toolkit_runs/r_toolkit_validation
python review/verify_histogram_r.py --output-root toolkit_runs/histogram_r_validation
```

The nine-example verifier passed **71 local check groups**: CSV and data.frame execution in both languages, CSV schema/order/value comparisons, common semantic manifest fields, each generated R HTML table value, file checks, chart-specific invariants, and selected valid/invalid edge cases. Histogram passed its separate **19 check groups** again. Comparisons use relative tolerance `1e-12` and absolute tolerance `1e-8`; exact identifiers and categorical values must agree. PNG/SVG appearance, HTML structure, CSV quoting, timestamps, runtime fields, and output paths can differ. Saved publication manifests present input/output paths relative to the repository; validation artifacts retain actual runtime paths.

Read the [nine-example local evidence]({{ '/review/evidence/r_toolkit/verification.json' | relative_url }}) and [Histogram local evidence]({{ '/review/evidence/histogram_r/verification.json' | relative_url }}). They record the parent commit, working-tree status, source hashes, environment, and outcomes. The Actions jobs `toolkit-r-parity` and `histogram-r-parity` record validation for their actual checkout. A local result does not imply a later CI pass.

## Review before publication

R outputs include scoped HTML tables, draft descriptions, labels, and noncolor distinctions where needed. Computational checks and a visual inspection of static figures are completed; a full rendered and assistive-technology accessibility evaluation remains outstanding. Review contrasts, descriptions, tables, zoom/reflow, and screen-reader behavior before claiming Section 508 conformance.

Fresh API retrieval, independent participant success, full accessibility evaluation, and sponsor acceptance/deployment are separate outcomes. The guidance website changes appear after the sponsor merges and publishes the contribution; updating the fork alone does not update the sponsor website.

R reference: [type-7 quantiles](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/quantile.html).
