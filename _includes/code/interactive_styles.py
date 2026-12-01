"""Paths, colors, transcribed notes, and HTML/PNG writers for the Interactive Chart rebuilds."""
from __future__ import annotations

from pathlib import Path

from acs_stats import is_significant

def family_dir() -> Path:
    """Folder that holds the committed CSV snapshots and GeoJSON files."""
    here = Path(__file__).resolve().parent
    marker = "acs_dp02_irish_ancestry_2019_2023.csv"
    for candidate in (
        here,
        here.parent / "family_d",
        here.parents[1] / "examples" / "family_d",
        here.parents[2] / "examples" / "family_d" if len(here.parents) > 2 else here,
    ):
        if (candidate / marker).exists():
            return candidate
    return here


def repo_dir() -> Path:
    family = family_dir()
    # examples/family_d -> repository root (the Interactive Chart staging folder)
    if family.name == "family_d":
        return family.parent.parent
    return family


def assets_dir() -> Path:
    path = repo_dir() / "assets" / "family-d"
    path.mkdir(parents=True, exist_ok=True)
    return path


def previews_dir() -> Path:
    path = repo_dir() / "previews"
    path.mkdir(parents=True, exist_ok=True)
    return path

IRISH_BINS = [
    (20.0, "20.0 or more", "#24693D"),
    (15.0, "15.0 to 19.9", "#378848"),
    (10.0, "10.0 to 14.9", "#5EA654"),
    (5.0, "5.0 to 9.9", "#7FC572"),
    (0.0, "Less than 5.0", "#B3E0A6"),
]
IRISH_MISSING = "#D6D6D6"
IRISH_TITLE = "#146545"
IRISH_FOOTER = "#148E45"

# Health insurance comparison colors.
HEALTH_2019 = "#A0CBE8"
HEALTH_2022 = "#B079A0"
HEALTH_2023 = "#4E78A7"
HEALTH_DIFF = "#5A5A5A"
HEALTH_US_BAR = "#A0CBE8"  # U.S. row on the ranked-bar view
HEALTH_BANNER = "#102C50"
HEALTH_INCREASE = "#6B3FA0"  # purple up arrow
HEALTH_DECREASE = "#E06A2F"  # orange down arrow
HEALTH_NOCHANGE = "#8A8A8A"

# Marriage and divorce intro / ranking / map.
MARRIAGE_2011 = "#0096A8"
MARRIAGE_2021 = "#661E89"
MARRIAGE_HIGHER = "#F0A050"
MARRIAGE_NODIFF = "#C4BCB8"
MARRIAGE_LOWER = "#68A8A4"
MARRIAGE_BANNER = "#2B2B2B"
MARRIAGE_NOTE = "#1B3A4B"

TITLE_DARK = "#1B3A4B"
PAGE_WIDTH = 1000

PLOTLY_CDN = "https://cdn.plot.ly/plotly-3.0.1.min.js"

HEALTH_NOTES = (
    "Estimates are for the civilian noninstitutionalized population which refers "
    "to people living in households and noninstitutional group quarters (except "
    "military barracks) who have not reported employment with the U.S. Armed "
    "Forces. The estimates by type of coverage are not mutually exclusive; "
    "people can be covered by more than one type of health insurance during the "
    "year. Data are based on a sample and are subject to sampling variability. "
    "A margin of error is a measure of an estimate's variability. The larger the "
    "margin of error in relation to the size of the estimate, the less reliable "
    "the estimate. When added to and subtracted from the estimate, the margin of "
    "error forms the 90 percent confidence interval."
)

HEALTH_FOOTNOTE = (
    "* Denotes a statistically significant change between 2019 and 2023, or "
    "between 2022 and 2023, at the 90 percent confidence level."
)

HEALTH_DISCLOSURE = (
    "The U.S. Census Bureau has reviewed this data product to ensure appropriate "
    "access, use, and disclosure avoidance protection of the confidential source "
    "data used to produce this product (Data Management System [DMS] number: "
    "P-7533841, Disclosure Review Board [DRB] approval number: CBDRB-FY24-POP001-0084)."
)

HEALTH_SOURCE = (
    "Source: 2019 and 2023 American Community Surveys, 1-year estimates, "
    "https://www.census.gov/programs-surveys/acs"
)
# The Tableau footer names 2019 and 2023 only. Views that also use 2022 add
# that year in the page source line so a reader can find the table.
HEALTH_SOURCE_WITH_2022 = (
    "Source: 2019, 2022, and 2023 American Community Surveys, 1-year estimates, "
    "https://www.census.gov/programs-surveys/acs"
)

MEDICAID_TOOLTIP = (
    "Note: Medicaid expansion under the Affordable Care Act increases eligibility "
    "for low-income individuals in participating states. Selecting \"Yes\" filters "
    "to those states, while \"No\" displays nonparticipating states. States may be "
    "hidden based on the selected option. The Medicaid expansion data is accurate "
    "as of January 2023."
)

WHY_WOMEN = (
    "While the Census Bureau publishes estimates for both men and women, we have "
    "restricted this visualization to data for women since the intention is to "
    "provide a digestible look at trends in marriage and divorce. Historically, "
    "women's data have often been presented when a choice needs to be made. "
    "Previous research found that women more often report data for themselves "
    "and report their marital history more accurately. Refer to L. Bumpass, "
    "T. Martin, and J. Sweet, \"The Impact of Family Background and Early Marital "
    "Factors on Marital Dissolution,\" Journal of Family Issues, 1991, Vol. 12(1), "
    "pp. 22–44."
)

MARRIAGE_DISCLOSURE = (
    "Note: Statistical comparisons throughout this data visualization are made "
    "at the 90 percent confidence level. The U.S. Census Bureau reviewed this "
    "data product for unauthorized disclosure of confidential information and "
    "has approved the disclosure avoidance practices applied to this release. "
    "CBDRB-FY23-0325."
)

MARRIAGE_US_EXCLUDES_PR = (
    "Note: The estimate for U.S. marriage and divorce rates does not include "
    "Puerto Rico. The U.S. Census Bureau reviewed this data product for "
    "unauthorized disclosure of confidential information and has approved the "
    "disclosure avoidance practices applied to this release. CBDRB-FY23-0325."
)

MARRIAGE_SOURCE = (
    "Source: 2011 and 2021 American Community Survey, 1-year estimates, "
    "Tables B12501 and B12503, https://www.census.gov/programs-surveys/acs/"
)


def change_symbol(change):
    if change["diff"] is None:
        return "·", "#BBBBBB", "not available"
    if not change["significant"]:
        return "✕", HEALTH_NOCHANGE, "no significant change"
    if change["diff"] > 0:
        return "▲", HEALTH_INCREASE, "significant increase"
    return "▼", HEALTH_DECREASE, "significant decrease"

def map_category(state_est, state_moe, us_est, us_moe):
    if None in (state_est, state_moe, us_est, us_moe):
        return "No data", "#DDDDDD"
    if not is_significant(state_est, state_moe, us_est, us_moe):
        return "No difference", MARRIAGE_NODIFF
    if state_est > us_est:
        return "Significantly higher", MARRIAGE_HIGHER
    return "Significantly lower", MARRIAGE_LOWER

DASH_CSS = """
:root { --w: 1000px; --ink: #1B3A4B; --banner: #102C50; --line: #D0D5DA; }
* { box-sizing: border-box; }
body { margin: 0; background: #F4F5F7; font-family: Arial, Helvetica, sans-serif; color: var(--ink); }
.wrap { width: var(--w); max-width: 100%; margin: 16px auto 40px; background: #fff; border: 1px solid var(--line); }
.banner { background: var(--banner); color: #fff; text-align: center; padding: 14px 16px; font-size: 22px; font-weight: bold; }
.tabs { display: flex; flex-wrap: wrap; gap: 6px; padding: 12px 16px 0; align-items: flex-end; }
.tabs button { border: 1px solid var(--line); background: #F3F4F6; padding: 8px 12px; cursor: pointer; font: inherit; border-bottom: none; border-radius: 4px 4px 0 0; }
.tabs button[aria-selected="true"] { background: #D9EAF7; font-weight: bold; border-color: #9BB8D0; }
.hint { margin: 0 16px; padding: 8px 12px; background: #F3F6F9; border: 1px solid var(--line); font-size: 13px; }
.controls { display: flex; flex-wrap: wrap; gap: 12px 18px; align-items: end; padding: 12px 16px; }
.controls label { display: flex; flex-direction: column; gap: 4px; font-size: 12px; font-weight: bold; }
.controls select, .controls button, .controls input { font: inherit; }
.controls select { min-width: 180px; padding: 4px 6px; }
.controls button { padding: 6px 12px; cursor: pointer; }
.panel { padding: 8px 16px 16px; }
.panel[hidden] { display: none !important; }
.footer { background: var(--banner); color: #fff; padding: 12px 16px; font-size: 12px; line-height: 1.45; }
.footer a { color: #D6E8FF; }
.notes { margin: 0 16px 16px; padding: 12px; border: 1px solid var(--line); background: #FAFBFC; font-size: 13px; line-height: 1.5; }
.notes[hidden] { display: none !important; }
.table-wrap { margin: 12px 16px 16px; overflow: auto; }
table.data { border-collapse: collapse; width: 100%; font-size: 12px; }
table.data th, table.data td { border: 1px solid #CCC; padding: 4px 6px; text-align: left; }
table.data th { background: #EEF2F6; }
.matrix { border-collapse: collapse; font-size: 13px; margin: 0 auto; }
.matrix th, .matrix td { border: 1px solid #C8C8C8; padding: 3px 6px; text-align: center; }
.matrix th { background: #F3F4F6; font-weight: normal; font-size: 11px; max-width: 70px; }
.matrix td.geo { text-align: left; font-weight: bold; }
.sr-only { position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip: rect(0,0,0,0); border: 0; }
.formula { font-family: "Times New Roman", Times, serif; font-style: italic; margin: 12px 0; }
h2.page-title { text-align: center; margin: 16px 16px 8px; font-size: 28px; }
.filter-btn { border: 1px solid #BBB; background: #fff; padding: 6px 10px; cursor: pointer; }
.filter-btn[aria-pressed="true"] { outline: 2px solid #102C50; }
a:focus, button:focus, select:focus, input:focus { outline: 3px solid #0B57D0; outline-offset: 2px; }
.arrow-key { margin: 0 16px 8px; padding: 8px 12px; background: #F3F6F9; border: 1px solid var(--line); font-size: 13px; display: flex; flex-wrap: wrap; gap: 8px 18px; align-items: center; }
.arrow-key[hidden] { display: none !important; }
"""

def write_png(fig, path, width=PAGE_WIDTH, height=640):
    try:
        fig.write_image(str(path), width=width, height=height, scale=2)
        return True
    except Exception:
        try:
            # Kaleido sometimes times out at scale=2; write at scale=1 and enlarge.
            fig.write_image(str(path), width=width, height=height, scale=1)
            from PIL import Image
            image = Image.open(path)
            image.resize((image.width * 2, image.height * 2), Image.Resampling.LANCZOS).save(path)
            return True
        except Exception as exc:
            print(f"Could not write PNG {path.name}: {type(exc).__name__}")
            return False

def write_html_file(path: Path, title: str, body: str, extra_js: str = ""):
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <script src="{PLOTLY_CDN}"></script>
  <style>{DASH_CSS}</style>
</head>
<body>
{body}
<script>
{extra_js}
</script>
</body>
</html>
"""
    path.write_text(html, encoding="utf-8")

def escape(text: str) -> str:
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )

def wrap_html(text, width=98):
    """Break long footer lines so they stay inside a 1000-pixel figure."""
    parts = []
    for raw in str(text).split("<br>"):
        words = raw.split(" ")
        line = ""
        for w in words:
            trial = (line + " " + w).strip()
            if len(trial) > width and line:
                parts.append(line)
                line = w
            else:
                line = trial
        if line:
            parts.append(line)
    return "<br>".join(parts)

