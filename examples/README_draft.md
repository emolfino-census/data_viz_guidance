# Example chart scripts

This folder holds the Python scripts and saved data tables that rebuild the Family D example charts on the guidance pages. The six scripts in `examples/family_d/` write the images in `assets/family-d/` that those pages display. A second subfolder, `examples/accessibility_check/`, is a site accessibility checker with its own README. That checker tests web pages. It does not rebuild the charts.

The scripts need Python 3 and the matplotlib package. This file was checked with Python 3.13.5 and matplotlib 3.11.2, in a new virtual environment, against `main` at commit `c4ea8d0`. In that check, the default commands below reproduced the committed page images byte for byte. That check is not a full accessibility, statistical, or code review, and it does not guarantee that a later Census Data API vintage will still match the images on the pages.

Run every command from the root of this repository, not from inside `examples/` or `examples/family_d/`.

## The six scripts

| Script | Chart and page | Data source | Saved table | Output image | `--refresh` | API key |
| --- | --- | --- | --- | --- | --- | --- |
| `examples/family_d/make_govfin_donut.py` | Two donut charts of 2017 state and local government expenditure, on the [Donut Chart](../visualization_type/DonutChart.md) page (`donutchart.html`) | U.S. Census Bureau, Annual Survey of State and Local Government Finances, 2017, GOVTYPE 001, United States and Alabama. Census Data API: https://api.census.gov/data/timeseries/govslocalfin | `examples/family_d/govslocalfin_2017_expenditure.csv` | `assets/family-d/state-local-spending-2017.png` | Yes | Not needed for the default run. Use a key with `--refresh`. |
| `examples/family_d/make_md_commute_chart.py` | How Maryland workers got to work, 2020–2024, on the [Pie Chart](../visualization_type/PieChart.md) page (`piechart.html`) | U.S. Census Bureau, 2020–2024 American Community Survey 5-Year Estimates, Table B08301, Maryland. Published table: https://data.census.gov/table/ACSDT5Y2024.B08301?g=040XX00US24. Census Data API: https://api.census.gov/data/2024/acs/acs5 | `examples/family_d/md_b08301_means_of_transportation.csv` | `assets/family-d/md-means-of-transportation.png` | No | Leave the key unset to use the saved table. If a key is set, the script calls the live API instead and does not write a new CSV. |
| `examples/family_d/make_ny_commute_grid.py` | How New York workers got to work in 2016, on the [Grids and Gridlines](../visualization_type/Grids.md) page (`grids-visualization-type.html`) and the [component page](../component/Grids.md) (`grid.html`). The script writes two images: one with gridlines and the recommended version without them. | U.S. Census Bureau, 2016 American Community Survey 1-Year Estimates, Table DP03, New York. Census Data API: https://api.census.gov/data/2016/acs/acs1/profile | `examples/family_d/acs_dp03_ny_2016_commute.csv` | `assets/family-d/ny-commute-2016-gridlines.png` and `assets/family-d/ny-commute-2016-recommended.png` | Yes | Not needed for the default run. Use a key with `--refresh`. |
| `examples/family_d/make_ownership_pies.py` | Ownership share of all U.S. businesses by sex, 2021, on the [Pie Chart](../visualization_type/PieChart.md) page (`piechart.html`) | U.S. Census Bureau, 2021 Nonemployer Statistics by Demographics Series (NES-D): Company Summary, Table AB2100NESD01. Census Data API: https://api.census.gov/data/2021/absnesd | `examples/family_d/absnesd_2021_firms_by_sex.csv` | `assets/family-d/ownership-by-sex-2021.png` | No | Leave the key unset to use the saved table. If a key is set, the script calls the live API instead, does not write a new CSV, and exits if the API does not return the table. If no key is set, the script still tries the API once and then uses the saved table if that request does not return the table. |
| `examples/family_d/make_pseo_sankey.py` | First-year employment outcomes for University of Virginia master's graduates, on the [Sankey Diagram](../visualization_type/SankeyDiagram.md) page (`sankeydiagram.html`) | U.S. Census Bureau, Longitudinal Employer-Household Dynamics (LEHD), Post-Secondary Employment Outcomes (PSEO) Flows, release R2023Q4. This is published by LEHD, not on data.census.gov. File: https://lehd.ces.census.gov/data/pseo/R2023Q4/va/pseof_va.csv.gz | `examples/family_d/pseo_uva_masters_flows_R2023Q4.csv` | `assets/family-d/pseo-uva-masters-flows.png` | Yes | No. PSEO is downloaded as a public file. |
| `examples/family_d/make_saipe_treemap.py` | 2020 SNAP participation in Midwest counties, on the [Treemap](../visualization_type/Treemap.md) page (`treemap.html`) | U.S. Census Bureau, Small Area Income and Poverty Estimates (SAIPE), 2020 SNAP participation. Official treemap tool file: https://www.census.gov/data-tools/demo/saipe_treemap/snap.2020.json | `examples/family_d/saipe_snap_2020_midwest.csv` | `assets/family-d/saipe-midwest-snap-2020.png` | Yes | No. The SAIPE file is downloaded from the Census data tools site. |

The donut, New York commute, Maryland commute, and ownership examples use the Census Data API, and their published tables are also on data.census.gov. The Sankey example uses a LEHD PSEO file on lehd.ces.census.gov. The treemap example uses the official SAIPE SNAP file on the Census data tools site.

## Setup

1. Install Python 3 if it is not already installed. The commands below were checked with Python 3.13.5.
2. In a terminal, go to the root of this repository and create a new virtual environment so only the packages listed here are used:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1`.
3. Install matplotlib. It is the only third-party package these six scripts import. The check that reproduced the page images used matplotlib 3.11.2:

   ```bash
   python3 -m pip install matplotlib
   ```

   If this repository has `examples/requirements.txt`, you can install the same pin with:

   ```bash
   python3 -m pip install -r examples/requirements.txt
   ```

## Census Data API key

Request a free Census Data API key at https://api.census.gov/data/key_signup.html. Set the key as an environment variable for the current terminal session only. Do not paste the key into a script, a CSV, a page, or any other file in this repository, and do not commit it.

On macOS or Linux:

```bash
export CENSUS_API_KEY=YOUR_KEY_HERE
```

On Windows PowerShell:

```powershell
$env:CENSUS_API_KEY = "YOUR_KEY_HERE"
```

To clear the key from the current session, use `unset CENSUS_API_KEY` on macOS or Linux, or `Remove-Item Env:CENSUS_API_KEY` on Windows PowerShell.

The default commands for the donut, New York commute, Sankey, and treemap scripts use the saved tables and do not need a key. A key is used when you pass `--refresh` to the donut or New York commute scripts, and when you run the Maryland commute or ownership scripts with the key still set.

## How to run the scripts

From the repository root, with the virtual environment activated:

```bash
python3 examples/family_d/make_govfin_donut.py
python3 examples/family_d/make_md_commute_chart.py
python3 examples/family_d/make_ny_commute_grid.py
python3 examples/family_d/make_ownership_pies.py
python3 examples/family_d/make_pseo_sankey.py
python3 examples/family_d/make_saipe_treemap.py
```

Those default commands, with no `--refresh` flag, are the ones that reproduced the committed images in `assets/family-d/`. For the Maryland commute and ownership scripts, leave `CENSUS_API_KEY` unset so they read the saved tables. On macOS or Linux, run `unset CENSUS_API_KEY` first if you already exported a key in that terminal. On Windows PowerShell, run `Remove-Item Env:CENSUS_API_KEY`.

In the November 28, 2026 check, running the Maryland commute and ownership scripts with a key set also produced images identical to the committed files, because the live Census Data API returned the same estimates as the saved tables. That can change if the Bureau later revises a vintage. The reliable way to rebuild the images that are already on the pages is to use the saved tables: run the default commands, and leave the key unset for those two scripts.

To download the current source files and rewrite the saved tables, pass `--refresh` to the four scripts that support it:

```bash
python3 examples/family_d/make_govfin_donut.py --refresh
python3 examples/family_d/make_ny_commute_grid.py --refresh
python3 examples/family_d/make_pseo_sankey.py --refresh
python3 examples/family_d/make_saipe_treemap.py --refresh
```

Use a Census Data API key for the first two commands. The Sankey and treemap commands do not need a key.

When the downloaded numbers are unchanged, `--refresh` still changes the source line at the bottom of three images: the donut footnote says "Census Data API" instead of "saved table govslocalfin_2017_expenditure.csv", the Sankey footnote says "PSEO R2023Q4 flows file" instead of "saved table pseo_uva_masters_flows_R2023Q4.csv", and the treemap footnote says "official SAIPE snap.2020.json file" instead of "saved table saipe_snap_2020_midwest.csv". The New York commute images do not include that phrase and stayed identical in the check. `--refresh` can also rewrite comment lines in the saved CSV, and in the SAIPE table it wrote `23.0` instead of `23` for one ratio. The Maryland commute and ownership scripts have no `--refresh` flag and do not write a new CSV when they use the live API.

## Known differences among the scripts

The donut, New York commute, Sankey, and treemap scripts use the saved CSV when it is present, and they call the source again only if that file is missing or you pass `--refresh`.

The Maryland commute and ownership scripts do not follow that pattern:

- If `CENSUS_API_KEY` is set, both scripts call the live Census Data API even when the saved CSV is present.
- If the key is set and the API request fails, both scripts stop. They do not fall back to the saved table.
- If no key is set, the Maryland commute script uses the saved CSV and does not call the API. The ownership script still tries the API once, then uses the saved CSV if that request does not return the table.
- Neither script writes an updated CSV after a live download.

Until those two scripts are changed to match the others, leave the key unset when the goal is to reproduce the committed page images.

## How to add an accessible figure

<!-- {% raw %} -->

The Family D pages share one include, `_includes/accessible-figure.html`, that keeps the picture, the caption, the source line, and the data table together. The include does not read a file from `_data/` or from `examples/family_d/`. You type the table values into the include parameters on the page. The Pie Chart page (`visualization_type/PieChart.md`) is the working example. The other Family D chart pages still use a Markdown image, and they should be updated to this include when those figures are edited.

1. From the repository root, run the script that builds the chart so the PNG is written under `assets/family-d/`.
2. On the guidance page, add a `{% include accessible-figure.html %}` block. The Pie Chart Maryland example uses these parameters, which are the parameters the include accepts:

```liquid
{% include accessible-figure.html
   id="md-commute"
   src="assets/family-d/md-means-of-transportation.png"
   alt="Pie chart of how workers in Maryland got to work in 2020 to 2024. 72.4 percent used a car, truck, or van. 19.3 percent worked from home. 4.2 percent used public transportation. 4.0 percent walked, biked, used a taxi or ride-hailing service, rode a motorcycle, or used another means. The 90 percent margins of error are 0.24 percentage points or less for each share."
   caption="How Maryland workers got to work, 2020–2024. Each slice is a share of workers age 16 and over. The estimates have 90 percent margins of error, listed in the data table below."
   source="U.S. Census Bureau, 2020–2024 American Community Survey 5-Year Estimates, Table B08301"
   source_detail="Maryland. Workers 16 years and over."
   source_url="https://data.census.gov/table/ACSDT5Y2024.B08301?g=040XX00US24"
   summary="Show the data table"
   table_caption="Means of transportation to work, Maryland, 2020–2024"
   headers="Means of transportation|Workers|Margin of error|Percent of workers|Margin of error for the percent"
   rows="Car, truck, or van|2,265,958|±9,545|72.4%|±0.23||Worked from home|604,400|±7,547|19.3%|±0.24||Public transportation|131,271|±3,568|4.2%|±0.11||Walking, taxi or ride-hailing, bicycle, motorcycle, or other means|126,056|±3,650 (calculated)|4.0%|±0.12 (calculated)||All workers|3,127,685|±8,544|100%|"
   note="The four modes add up to all workers. The last mode is the sum of five published estimates, listed in the next table. Its count margin of error is the Census Bureau formula for a sum: the square root of the sum of the squared margins. The percent margin of error is the Census Bureau formula for a proportion. Percents are rounded to one decimal place. Estimates were checked against the published 2024 ACS 5-year table on November 8, 2026."
   table_caption_2="Published estimates added together in the last slice"
   headers_2="Means of transportation|Workers|Margin of error|Percent of workers|Margin of error for the percent"
   rows_2="Walked|63,417|±2,622|2.0%|±0.08||Taxi or ride-hailing services|14,954|±1,317|0.5%|±0.04||Other means|37,130|±1,929|1.2%|±0.06||Bicycle|8,406|±910|0.3%|±0.03||Motorcycle|2,149|±408|0.1%|±0.01"
%}
```
3. Fill in each parameter for the new figure. `src` is the path to the chart picture. `alt` is what a screen reader should read; state the main message, not only the chart type. `caption` is the visible title. `source` is the source line (if you omit it, the include uses "Source: U.S. Census Bureau"). `source_detail` is the optional longer citation, and `source_url` turns that citation into a link. `summary` is the label on the open-and-close control (if you omit it, the include uses "Show the data table"). `table_caption` is the title read with the data table. `headers` is the column names, separated by a vertical bar. `rows` is the table body: cells in a row are separated by one vertical bar, and rows are separated by two vertical bars (`||`). `note` is an optional note under the first table. `table_caption_2`, `headers_2`, and `rows_2` add an optional second table, as in the Maryland commute example. `id` is an optional id for the figure and is also used to name the table areas.
4. Copy the numbers in `headers` and `rows` from the script output and the saved CSV, and keep them in agreement with the alt text. Do not point the include at a CSV path; it does not read one.
5. If the page also shows the Python script, add `{% include code-example.html file="donut_chart.py" %}` (or the matching file name) and keep that file in `_includes/code/` identical to the script in `examples/family_d/`. The current pairs are `donut_chart.py` with `make_govfin_donut.py`, `pie_chart_commute.py` with `make_md_commute_chart.py`, `grids_bar_chart.py` with `make_ny_commute_grid.py`, `pie_chart.py` with `make_ownership_pies.py`, `sankey_diagram.py` with `make_pseo_sankey.py`, and `treemap.py` with `make_saipe_treemap.py`.

<!-- {% endraw %} -->
