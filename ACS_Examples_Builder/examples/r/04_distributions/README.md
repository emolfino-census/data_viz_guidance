---
layout: default
title: Reproduce the Histogram in R
permalink: histogram-r.html
---

# Reproduce the Histogram in R

This is the saved-data R counterpart of the toolkit's Python Histogram. It uses
the same **2020–2024 ACS 5-Year B19013 county estimates**, states, bin boundaries,
validity rules, and output filenames. One county or county equivalent is one
observation; this is not a distribution of individual household incomes.

Start at the [Histogram guidance]({{ '/histogram.html' | relative_url }}) or
[toolkit reproduction guide]({{ '/toolkit-reproduction.html' | relative_url }}).

Inspect the saved R results: [PNG figure]({{ '/assets/examples/histogram/r/histogram_acs.png' | relative_url }}),
[SVG figure]({{ '/assets/examples/histogram/r/histogram_acs.svg' | relative_url }}),
[HTML data tables]({{ '/assets/examples/histogram/r/histogram_data_table.html' | relative_url }}),
[bin counts]({{ '/assets/examples/histogram/r/histogram_bins.csv' | relative_url }}),
[county data]({{ '/assets/examples/histogram/r/histogram_county_data.csv' | relative_url }}),
[summary]({{ '/assets/examples/histogram/r/histogram_summary.csv' | relative_url }}),
[draft description]({{ '/assets/examples/histogram/r/histogram_alt_text_draft.txt' | relative_url }}),
and [manifest]({{ '/assets/examples/histogram/r/histogram_manifest.json' | relative_url }}).

## Requirements and first run

Install R with PNG and SVG graphics support. The script uses only R's supplied
base, graphics, grDevices, and utils packages; no CRAN package installation or
Census API key is needed. Keep the complete repository directory structure.

From the **repository root**, run:

```bash
Rscript ACS_Examples_Builder/examples/r/04_distributions/histogram.R --source csv --input-file assets/examples/histogram/histogram_county_data.csv --states Florida Georgia Virginia --year 2024 --bin-width 10000 --output-dir toolkit_runs/r_histogram
```

[View or download histogram.R]({{ '/ACS_Examples_Builder/examples/r/04_distributions/histogram.R' | relative_url }}).
Use a new output folder for a new run. Change `--bin-width` to `5000` or `20000`
to reproduce the other checked settings. Default states and year match Python.
The R CLI defaults to saved CSV mode, whereas Python defaults to API mode;
specify `--source csv` explicitly in both languages when comparing them.

## Inputs and supported scope

The script accepts either CSV schema supported by the Python county loader:

- Raw ACS: `NAME`, `state`, `county`, `state_name`, `B19013_001E`,
  `B19013_001M`, and `year`.
- Normalized: `NAME`, `state_name`, `GEOID`, `median_income`, `moe_90`, and `year`.

All rows must match the requested release year. Geographic identifiers retain
leading zeros. Duplicate county identifiers within a state, missing names,
missing requested states, or fewer than five valid estimates per state cause
the run to fail. Missing, nonfinite, zero, and negative income values are
excluded and counted; invalid MOEs are flagged independently and retained.
At most six states are accepted for readable panels. Current mappings cover
2010–2024; validate new release definitions before extending them.

For an R data.frame, source the script and use the same normalization:

```r
source("ACS_Examples_Builder/examples/r/04_distributions/histogram.R")
run_histogram(source = "dataframe", dataframe = my_data,
              states = c("Florida", "Georgia"), year = 2024,
              bin_width = 10000, output_dir = "toolkit_runs/r_dataframe")
```

This R version implements **CSV and data.frame inputs**. Python's API/Excel
acquisition paths remain available separately; no R API/Excel execution is
claimed. The [ten-page R guide]({{ '/toolkit-r.html' | relative_url }}) documents the other nine implementations and their separate checks.

## Matching outputs

Both languages write these eight filenames to their chosen output directories:

| File | Purpose |
|---|---|
| `histogram_acs.png` | Static Histogram panels |
| `histogram_acs.svg` | Vector figure |
| `histogram_county_data.csv` | Source columns, normalized values, MOEs, validity flags |
| `histogram_bins.csv` | Common bin edges and state frequencies, including zero bins |
| `histogram_summary.csv` | Total, valid, and excluded observations by state |
| `histogram_data_table.html` | Summary, frequency, and county-record tables |
| `histogram_alt_text_draft.txt` | Description for human review |
| `histogram_manifest.json` | Input, parameters, runtime, totals, and limitations |

CSV schemas, row order, analytical values, and common manifest fields must
agree. PNG/SVG typography, HTML markup, CSV quoting, runtime fields, and
timestamps can differ. The R HTML uses captions and scoped row/column headers;
this structure still requires rendered and assistive-technology review.

## Python/R verification

With Rscript and the Python distribution dependencies installed, run from the
repository root into a **new or empty folder**:

```bash
python -m pip install -r ACS_Examples_Builder/examples/python/04_distributions/requirements.txt
python review/verify_histogram_r.py --output-root toolkit_runs/histogram_r_validation
```

The verifier actually executes both generators. It compares all three CSVs,
common manifest fields, output-file presence, and each R HTML table value. It
checks the saved dataset at $5,000, $10,000, and $20,000 widths, raw and normalized
input schemas, exclusions/MOE flags, exact edges and adjacent floating-point
values, final-endpoint inclusion, invalid inputs, and the R data.frame route.
Read `verification.json` and the actual `histogram-r-parity` Actions job outcome.

The [recorded local verification report]({{ '/review/evidence/histogram_r/verification.json' | relative_url }})
passed all 19 check groups using R 4.5.0 and Python 3.12.16. It identifies the
parent Git commit, an uncommitted working tree, and hashes of the exact tested
sources. The Actions artifact records the checked-out commit and runtime used
for each subsequent CI run. Local execution and CI are distinct records.

Expected saved-data results: **Florida 67, Georgia 159, Virginia 133; 359 valid
observations and zero exclusions**, with matching bin counts in each language.
The bin construction deliberately matches the current Python generator's extra
upper interval. Counts use exact left-closed/right-open membership with the
final upper endpoint included; R's default histogram boundary tolerance is not
used. Shared income edges support location comparisons; vertical count scales
vary between states, so read the axes when comparing frequencies.

These are computational checks of saved data and synthetic edge/error cases.
They do not establish fresh Census retrieval, independent source authentication,
participant success, statistical significance, full Section 508 conformance,
deployment, or sponsor acceptance.

R semantics reference: [R histogram documentation](https://stat.ethz.ch/R-manual/R-devel/library/graphics/html/hist.html).
