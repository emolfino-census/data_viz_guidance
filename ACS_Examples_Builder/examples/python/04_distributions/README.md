# Boxplot and Histogram: county-income Python examples

Run the commands below from `ACS_Examples_Builder/examples/python/04_distributions`. The scripts are `boxplot.py` and `histogram.py`; shared helpers are in `common/county_income.py`. Keep this directory structure when copying the examples.

## Install

```bash
python -m pip install -r requirements.txt
```

## Reproduce the saved website data without API access

From this directory in the complete repository:

```bash
python boxplot.py --source csv --input-file ../../../../assets/examples/boxplot/boxplot_county_data.csv --states Florida Georgia Texas Virginia --output-dir ../../../../toolkit_runs/saved_boxplot
python histogram.py --source csv --input-file ../../../../assets/examples/histogram/histogram_county_data.csv --states Florida Georgia Virginia --bin-width 10000 --output-dir ../../../../toolkit_runs/saved_histogram
```

Expected figures are `boxplot_acs.png` and `histogram_acs.png` in the respective output directories. Compare county data, summaries, and frequencies with the saved files. These commands regenerate the static county examples, not the separate 67-county interactive Histogram lab.

For analyst-owned CSV/Excel input, read [DATA_SCHEMA.md](DATA_SCHEMA.md), choose `--source csv` or `--source excel`, and supply your own `--input-file`. Local modes make no API call and require no credentials.

```python
from boxplot import run
result = run(source='dataframe', dataframe=my_dataframe,
             states=['Florida', 'Georgia'], year=2024, output_dir='./my_results')
```

## Fresh Census retrieval

Choose `--source api` and omit the input filename. Supply your own `CENSUS_API_KEY` through the environment. The [repository-root guide](../../../REPRODUCE_TOOLKIT.md) provides the selected website jobs and expected output filenames.

## Statistical interpretation

- Each observation is a county median household-income estimate. Counties have equal weight; these are not distributions of individual household incomes.
- Boxplot uses Q1/median/Q3, 1.5×IQR whiskers, and displayed outliers. Whiskers and quartiles are not confidence limits.
- Histogram uses common bins across the selected states. Frequencies must reconcile with valid county counts.
- Retain published county MOEs and record missing/suppressed estimates and exclusions.
- The 2024 ACS 5-Year release represents 2020–2024, expressed in 2024 dollars.
- Generated tables and alt text are drafts requiring rendered-page accessibility review.

The earlier per-chart notebook paths and `internal/run_offline_tests.py` are not bundled in this directory. Use the repository-level notebook or the documented checks in [TOOLKIT_READINESS.md](../../../../review/TOOLKIT_READINESS.md). Executed Python/R parity is recorded separately from independent participant reproduction and Section 508 evaluation; see the [ten-page R guide](../../r/README.md).

## Matching R Histogram

The R counterpart and its input/output contract are documented in
[the R guide](../../r/04_distributions/README.md). It uses the same saved county
CSV and parameters. From the repository root, run
`python review/verify_histogram_r.py --output-root toolkit_runs/histogram_r_validation`
with Rscript installed to execute both languages and compare the results.
Boxplot now also has a verified saved-CSV/data.frame R counterpart. The [ten-page R guide](../../r/README.md) links its source, input, outputs, and separate verifier.
