# Time-series Python examples

This folder contains Line Graph, Area Chart, Stacked Area Chart, and the supplementary Small Multiples example. Run commands here, from `ACS_Examples_Builder/examples/python/02_time_series`. Keep the accompanying `common` directory with these scripts.

## Install

```bash
python -m pip install -r requirements.txt
```

## Input choices

Select `api`, `csv`, or `excel` on the command line. CSV/Excel modes make no API call. Local records need `year`, `NAME`, the required ACS variable columns, and geography fields described in [DATA_SCHEMA.md](DATA_SCHEMA.md). A rendered output table may require schema conversion before it can serve as input. Python functions also support DataFrames; consult each function signature.

```bash
python line_graph.py --source csv --input-file ./my_income.csv --states Florida,Georgia --years 2021,2022,2023,2024 --out ./out_line
python area_chart.py --source csv --input-file ./my_poverty.csv --states Florida,Georgia --years 2021,2022,2023,2024 --out ./out_area
python stacked_area.py --source csv --input-file ./my_population.csv --states Florida,Georgia --years 2021,2022,2023,2024 --out ./out_stacked
python small_multiples.py --source csv --input-file ./my_poverty.csv --states Florida,Georgia --years 2021,2022,2023,2024 --output-dir ./out_small
```

For Excel, select `--source excel` and an XLSX input. For fresh retrieval, select `--source api`, omit `--input-file`, and supply your own `CENSUS_API_KEY` securely through the environment. Use a new output folder for each run.

The [repository-root guide](../../../REPRODUCE_TOOLKIT.md) specifies the selected website geographies, expected output names, and checks. The repository-level notebook is [RUN_ALL_ACS_EXAMPLES.ipynb](../../../RUN_ALL_ACS_EXAMPLES.ipynb). Per-chart notebooks and `internal/PYTHON_OFFLINE_TEST_RESULTS.csv` are not present in this folder.

## Statistical checks

- Line Graph supports the documented 2021–2024 income factors and converts estimates and MOEs to 2024 dollars. Revalidate factors and metadata before extending years.
- Area Chart displays below-poverty counts. Count MOEs do not become MOEs for a calculated poverty percentage.
- Stacked Area requires male + female estimates to equal the published total for each state/year. Component MOEs cannot simply be added.
- Small Multiples is supporting material outside Maya's ten-page completion denominator.
- Standard 2020 ACS 1-Year estimates are not part of this series.
- Local-file provenance is analyst-supplied; verify source, units, periods, and captions.

## Review status

Saved-data numerical checks, fresh API execution, independent maintainer use, Python/R parity, and manual accessibility review are separate evidence categories. Generated tables and descriptions support review; they do not certify Section 508 conformance. Record the actual environment, outcomes, and limitations in the [readiness record](../../../../review/TOOLKIT_READINESS.md).

## Matching R examples

The [ten-page R guide](../../r/README.md) provides verified saved-CSV/data.frame R counterparts for Area Chart, Line Graph, and Stacked Area, including matching analytical values, outputs, and invalid-input checks. Small Multiples remains outside this ten-page scope.
