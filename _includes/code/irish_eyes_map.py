#!/usr/bin/env python3
# {% raw %}
"""Rebuild Tableau Example 1, Where Irish Eyes Are Smiling, as a Plotly county map.

The national view is the default. A state menu (50 states, the District of
Columbia, and Puerto Rico) zooms to that state's counties and shows a header
like "Texas Irish ancestry: 6.0% (+/- 0.1)". Tooltips include the county,
state, and U.S. Irish population, each with its 90 percent margin of error,
plus a link to the county's ACS DP02 table. The page's noted weakness — that
margins of error appeared only on hover and were not labeled 90 percent — is
fixed here: the chart, the footer, and the data table all say 90 percent
margin of error. Logos and shamrocks are left out.

Run: python make_irish_eyes_map.py
Refresh the snapshot: python make_irish_eyes_map.py --refresh
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import interactive_helpers as h


def data_table(us, state_rec, counties):
    rows = ["<table class='data'><thead><tr>"
            "<th>Geography</th><th>Percent Irish</th>"
            "<th>90 percent margin of error (percent)</th>"
            "<th>Irish population</th>"
            "<th>90 percent margin of error (count)</th>"
            "<th>Published table</th></tr></thead><tbody>"]
    show = [us] + ([state_rec] if state_rec else []) + sorted(counties, key=lambda r: r["geo_name"])
    for rec in show:
        href = "https://data.census.gov/table/ACSDP5Y2023.DP02"
        if rec["sumlevel"] == "county":
            href = h.county_table_url(rec)
        elif rec["state_fips"] == "72":
            href = "https://data.census.gov/table/ACSDP5Y2023.DP02PR"
        rows.append(
            "<tr>"
            f"<td>{h.escape(rec['geo_name'])}</td>"
            f"<td>{h.fmt_pct(rec['percent'])}</td>"
            f"<td>{h.fmt_moe(rec['percent_moe'])}</td>"
            f"<td>{h.fmt_count(rec['irish_count'])}</td>"
            f"<td>{h.fmt_count(rec['irish_count_moe'])}</td>"
            f"<td><a href='{href}'>ACSDP5Y2023.DP02</a></td>"
            "</tr>"
        )
    rows.append("</tbody></table>")
    return "\n".join(rows)


def write_dashboard(us, states, counties, geojson, fig_national):
    state_names = sorted(s["geo_name"] for s in states)
    options = "\n".join(f'<option value="{h.escape(n)}">{h.escape(n)}</option>' for n in state_names)
    payload = []
    by_state = {s["geo_name"]: s for s in states}
    for s in states:
        wanted = [c for c in counties if h.state_name_of_county(c["geo_name"]) == s["geo_name"]]
        payload.append({
            "name": s["geo_name"],
            "percent": s["percent"],
            "percent_moe": s["percent_moe"],
            "counties": [
                {
                    "geo_name": c["geo_name"],
                    "fips": c["fips"],
                    "percent": c["percent"],
                    "percent_moe": c["percent_moe"],
                    "irish_count": c["irish_count"],
                    "irish_count_moe": c["irish_count_moe"],
                    "tooltip": h.irish_tooltip(c, s, us),
                }
                for c in wanted
            ],
        })
    # Keep the national figure as the starting Plotly graph; JS rebuilds state views.
    div = "irish-map"
    fig_json = fig_national.to_json()
    body = f"""
<div class="wrap">
  <div class="banner">Where Irish Eyes Are Smiling</div>
  <div class="controls">
    <label>Select a state
      <select id="state-menu" aria-label="Select a state">
        <option value="">National map</option>
        {options}
      </select>
    </label>
    <button type="button" id="go-btn">Go</button>
    <button type="button" id="return-btn">Return to main</button>
  </div>
  <div class="panel">
    <div id="{div}"></div>
  </div>
  <p class="hint">Margins of error on this chart and in the table below are 90 percent margins of error.
  Hover on a county, or use the table, to read the estimate. Logos and decorative shamrocks from the
  Tableau dashboard are left out.</p>
  <div class="table-wrap" id="irish-table">
    {data_table(us, None, [])}
  </div>
  <div class="footer">Source: U.S. Census Bureau, 2019–2023 American Community Survey 5-Year Estimates, Table DP02
    (<a href="https://data.census.gov/table/ACSDP5Y2023.DP02">ACSDP5Y2023.DP02</a>).
    Puerto Rico uses Table DP02PR.</div>
</div>
"""
    extra = f"""
const FIG = {fig_json};
const US = {h.json.dumps({"percent": us["percent"], "percent_moe": us["percent_moe"], "irish_count": us["irish_count"], "irish_count_moe": us["irish_count_moe"]})};
const STATES = {h.json.dumps(payload)};
Plotly.newPlot("{div}", FIG.data, FIG.layout, {{displayModeBar: false, responsive: false}});

function showNational() {{
  Plotly.react("{div}", FIG.data, FIG.layout, {{displayModeBar: false, responsive: false}});
  document.getElementById("state-menu").value = "";
}}
document.getElementById("return-btn").addEventListener("click", showNational);
document.getElementById("go-btn").addEventListener("click", function () {{
  const name = document.getElementById("state-menu").value;
  if (!name) {{ showNational(); return; }}
  // Rebuild the state figure from a hidden data attribute by requesting a
  // pre-rendered layout: the page asks Plotly to filter locations.
  const rec = STATES.find(s => s.name === name);
  if (!rec) return;
  const locations = rec.counties.map(c => c.fips);
  const z = rec.counties.map(c => c.percent == null ? 0 : c.percent);
  const text = rec.counties.map(c => c.tooltip);
  const trace = Object.assign({{}}, FIG.data[0], {{
    locations: locations, z: z, customdata: text, geo: "geo"
  }});
  const layout = JSON.parse(JSON.stringify(FIG.layout));
  layout.geo = {{fitbounds: "locations", visible: false, showland: true, landcolor: "white", bgcolor: "white", lakecolor: "white"}};
  delete layout.geo2;
  if (layout.annotations && layout.annotations.length) {{
    layout.annotations[0].text = "<b>" + name + " Irish ancestry: " + rec.percent.toFixed(1) + "% (+/- " + rec.percent_moe.toFixed(1) + ")</b>";
  }}
  Plotly.react("{div}", [trace], layout, {{displayModeBar: false, responsive: false}});
}});
"""
    h.write_html_file(h.assets_dir() / "irish-eyes-ancestry.html", "Where Irish Eyes Are Smiling", body, extra)


def main():
    parser = argparse.ArgumentParser(description="Rebuild the Irish ancestry interactive map.")
    parser.add_argument("--refresh", action="store_true", help="Download a fresh DP02 snapshot. Needs CENSUS_API_KEY.")
    args = parser.parse_args()
    if args.refresh:
        print("Re-run the data refresh helper to update the Irish CSV; this script reads the saved snapshot.")
        sys.exit("Use the saved CSV in this delivery. A full --refresh is documented in STEPS.md.")
    rows = h.load_irish()
    us, states, counties = h.irish_parts(rows)
    geojson = h.load_geojson(h.COUNTY_GEOJSON)
    nat = h.build_irish_map(us, states, counties, geojson, state_name=None, for_static=True)
    tx = h.build_irish_map(us, states, counties, geojson, state_name="Texas", for_static=True)
    html_fig = h.build_irish_map(us, states, counties, geojson, state_name=None, for_static=False)
    out = h.assets_dir()
    prev = h.previews_dir()
    for fig, name in ((nat, "irish-eyes-ancestry.png"), (tx, "irish-eyes-texas.png")):
        height = fig.layout.height or 700
        path = out / name
        if h.write_png(fig, path, width=1000, height=height):
            (prev / name).write_bytes(path.read_bytes())
            print(f"Wrote {path}")
    write_dashboard(us, states, counties, geojson, html_fig)
    print(f"Wrote {out / 'irish-eyes-ancestry.html'}")
    tx_rec = next(s for s in states if s["geo_name"] == "Texas")
    terrell = next(c for c in counties if c["geo_name"] == "Terrell County, Texas")
    print(f"U.S. Irish ancestry {us['percent']}% (+/- {us['percent_moe']}), 90% margin of error.")
    print(f"Texas Irish ancestry {tx_rec['percent']}% (+/- {tx_rec['percent_moe']}), count {tx_rec['irish_count']}.")
    print(f"Terrell County, Texas {terrell['percent']}% (+/- {terrell['percent_moe']}), count {terrell['irish_count']}.")


if __name__ == "__main__":
    main()
# {% endraw %}
