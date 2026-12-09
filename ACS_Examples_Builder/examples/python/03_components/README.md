# Uncertainty, Nested Categories, and Population Pyramid

Run commands from `ACS_Examples_Builder/examples/python/03_components`. Keep the supplied `common` directory alongside the scripts. See the [repository-root reproduction guide](../../../REPRODUCE_TOOLKIT.md) for the website's exact API jobs and expected outputs.

## Install

```bash
python -m pip install -r requirements.txt
```

## Local input

Read [DATA_SCHEMA.md](DATA_SCHEMA.md). CSV/Excel/DataFrame modes require the ACS-named source columns for the selected example and make no API call.

```bash
python uncertainty.py --source csv --input-file ./my_income.csv --states Florida,Georgia --out ./outputs_uncertainty
python nested_categories.py --source excel --input-file ./my_joined_category_counts.xlsx --states Florida,Georgia --out ./outputs_nested
python population_pyramid.py --source csv --input-file ./my_b01001.csv --states Florida --mode percent --out ./outputs_pyramid
```

```python
from uncertainty import run
result = run(source='dataframe', dataframe=my_dataframe, states=['Florida'], output_dir='./outputs')
```

A `run(...)` function is available in each script. For API retrieval, use `--source api`, omit the input filename, and supply your own activated `CENSUS_API_KEY` securely through the environment.

## Export and interpretation

- **Uncertainty:** retain estimates, published 90% MOEs, and endpoints. Interval overlap alone does not establish significance.
- **Nested Categories:** new runs export the raw B03002 partition counts and DP03 coverage counts used in the checks, plus derived percentages and overlap. The older published eight-column CSV does not contain those raw counts and cannot be replayed as a complete local input. Regenerate and verify a full export before replacing the published data or table.
- **Population Pyramid:** age/sex groups must reconcile to total population; percentages of both sexes together sum to 100%. Published sex categories describe the source table's definitions.
- Generated figures, tables, and text require statistical and accessibility review.

Per-chart notebooks are not bundled in this folder. The repository-level [RUN_ALL_ACS_EXAMPLES.ipynb](../../../RUN_ALL_ACS_EXAMPLES.ipynb) runs the packaged API workflow. Saved-CSV/data.frame R counterparts and executed Python/R comparisons for all three examples are documented in the [ten-page R guide](../../r/README.md). See the [readiness record](../../../../review/TOOLKIT_READINESS.md) for evidence and outstanding work.
