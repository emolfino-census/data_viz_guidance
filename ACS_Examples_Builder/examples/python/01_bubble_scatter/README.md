# Bubble Chart and Scatter Plot: Python examples

Run the commands below from `ACS_Examples_Builder/examples/python/01_bubble_scatter`. For a complete repository, prefer the [toolkit reproduction guide](../../../REPRODUCE_TOOLKIT.md), which uses commands from the repository root.

## Install

```bash
python -m pip install pandas numpy matplotlib requests openpyxl
```

## Analyst-provided inputs

Both scripts accept CSV, Excel, or a Pandas DataFrame. Read [DATA_INPUT_SCHEMA.md](DATA_INPUT_SCHEMA.md) before choosing a file; published output CSVs and raw API input schemas are not automatically interchangeable.

```bash
python bubble_chart.py --source csv --input ./my_acs_data.csv --out ./my_bubble_outputs
python scatter_plot.py --source csv --input ./my_acs_data.csv --states Florida,Georgia --out ./my_scatter_outputs
python bubble_chart.py --source excel --input ./my_data.xlsx --out ./my_excel_outputs
```

The actual scatter script is `scatter_plot.py`. The file-input option is `--input`. File modes do not call the API or require an API key.

```python
from bubble_chart import run
result = run(source='dataframe', dataframe=my_dataframe, output_dir='./outputs')
```

## Fresh Census retrieval

Supply your own activated `CENSUS_API_KEY` through your environment or notebook secret facility; do not put its value in code, commands saved to history, or tracked outputs.

```bash
python bubble_chart.py --source api --states Florida,Georgia --out ./api_bubble
python scatter_plot.py --source api --states Florida,Georgia --out ./api_scatter
```

Inspect PNG/SVG, CSV, HTML, descriptive-text drafts, and manifests in the selected output folder. Compare source definitions and values before publishing.

## Coverage and interpretation

The examples use 2024 ACS income, poverty, and population definitions. Bubble size represents population; poverty percentages use the poverty-status universe. Correlation or the apparent arrangement of four selected states does not establish causation or a general population relationship. Verify titles, units, year, provenance, and uncertainty when adapting local data.

This directory contains the two Python scripts and their schema. It does not contain the previously referenced standalone notebooks, R scripts, or offline-test CSV. The repository-level notebook is [RUN_ALL_ACS_EXAMPLES.ipynb](../../../RUN_ALL_ACS_EXAMPLES.ipynb); it runs the packaged API workflow and has its own setup requirements. Verified saved-CSV/data.frame R counterparts for both examples are documented in the [ten-page R guide](../../r/README.md).

Generated HTML and alternative text are draft accessibility aids. Review the rendered page with the agreed accessibility process. Source inspection and arithmetic checks do not establish live API success, independent human reproduction, or Section 508 conformance.
