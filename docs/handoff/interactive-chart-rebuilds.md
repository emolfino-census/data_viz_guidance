# How the Interactive Chart Python rebuilds are organized

The Interactive Chart page in this fork (https://github.com/jjjessah/data_viz_guidance) shows Census Bureau developers how to reproduce its three Tableau examples in Python. Pull request #23 added rebuilds of Where Irish Eyes Are Smiling (a county map), Health Insurance Coverage and Type by State (five tabs), and Marriage and Divorce Rates by State (an introduction, a map, and a ranking table). Pull request #24 fixed the site build that #23 had broken.

The original Tableau screenshots stay at the top of the live page (https://jjjessah.github.io/data_viz_guidance/interactivechart.html). The rebuilds appear in a Developer Implementation section. Each one has a preview image that links to an interactive HTML dashboard, followed by the code that makes it.

Back to [HANDOFF.md](../../HANDOFF.md). General setup for all scripts is in [examples/README.md](../../examples/README.md).

## Folder layout

All the Python files are in `examples/family_d/`.

Six shared modules do the common work:

- `acs_stats.py` runs the ACS 90% margin-of-error significance test.
- `interactive_styles.py` sets the colors, fonts, and layout.
- `interactive_data.py` loads the saved data.
- `interactive_charts.py` builds the charts.
- `interactive_pages.py` assembles the HTML dashboards with their dropdowns and tabs.
- `interactive_helpers.py` is a small wrapper that re-exports the other five.

Nine short view scripts each make one view:

- `make_irish_eyes_map.py`
- `make_health_coverage_2019_2023.py`
- `make_health_coverage_2022_2023.py`
- `make_health_state_matrix_2019_2023.py`
- `make_health_state_matrix_2022_2023.py`
- `make_health_coverage_by_state_2023.py`
- `make_marriage_intro.py`
- `make_marriage_map.py`
- `make_marriage_ranking.py`

Eight of them are 32 to 42 lines long, and `make_irish_eyes_map.py` is 178 lines. A developer who wants a different view changes one view script and leaves the shared modules alone. This keeps each script short while the set still reproduces every tab of the Tableau originals.

## Data

The scripts read saved CSV snapshots instead of calling the Census API, so no API key is needed to rerun them. The snapshots cover:

- ACS Table DP02 Irish ancestry for 2019–2023
- ACS Table S2701 coverage type for 2019, 2022, and 2023
- ACS Tables B12501 and B12503 marriage and divorce for 2011 and 2021
- Medicaid expansion status as of January 2023

Simplified 2023 county and state boundary files draw the maps. Sources and saved file names for each script are listed in [examples/README.md](../../examples/README.md).

## How to rerun a view

1. Install the requirements from the repository's top-level folder with `python3 -m pip install -r examples/requirements.txt`. The file pins `matplotlib==3.11.2`, `plotly==7.2.0`, and `kaleido==1.5.2`. Kaleido writes the PNG previews.
2. From the repository's top-level folder, run `python3 examples/family_d/make_irish_eyes_map.py`, or another view script.
3. Find the output in `assets/family-d/`. It holds three HTML dashboards (`irish-eyes-ancestry.html`, `health-insurance-type.html`, and `marriage-divorce-rates.html`) and their PNG previews.

## Code shown on the page

The page's code boxes show copies of the scripts kept in `_includes/code/`, named without the `make_` prefix (for example, `irish_eyes_map.py`). When a script is edited, its display copy must be updated too.

Pull request #24 set one rule. Jekyll reads double curly braces as template code, so any display copy that is shown on a page and contains double curly braces must start with a `# {% raw %}` line, placed after the `#!` line at the top, and end with a `# {% endraw %}` line. Without those two lines, the GitHub Pages build fails. Only `irish_eyes_map.py` needs them among the copies shown on pages today. The `interactive_pages.py` copy in `_includes/code/` also contains double curly braces, but it is not shown on any page.

## Differences from the Tableau originals, and checks done

The rebuilds leave out the logos and shamrocks. They label margins of error as 90% MOE and also show them in the data table, which fixes a weakness the page notes about Example 1.

All nine scripts ran without an API key, and the values compared matched the Tableau dashboards: Terrell County at 20.0% ±10.5 on the Irish ancestry map; U.S. any coverage at 92.0% in 2022 and 92.1% in 2023; Massachusetts at 97.4%; a 2021 marriage rate of 14.9 and divorce rate of 6.9; and Texas at 16.9 against the U.S. at 14.9. These checks confirm the listed values only. They are not a full accessibility, statistical, or code review.
