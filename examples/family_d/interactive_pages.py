"""HTML dashboard writers for the three Interactive Chart rebuilds."""
from __future__ import annotations

import json

from interactive_charts import (
    build_coverage_comparison,
    build_marriage_intro,
    build_marriage_map,
    build_marriage_ranking,
    build_ranked_bars,
    build_state_matrix,
)
from interactive_data import (
    AGE_DISPLAY,
    AGE_ORDER,
    AGE_TITLE,
    COVERAGE_ORDER,
    MATRIX_COVERAGES,
    STATE_GEOJSON,
    SUBTYPE_COVERAGES,
    TYPE_COVERAGES,
    load_geojson,
    load_medicaid,
)
from interactive_styles import (
    HEALTH_2019,
    HEALTH_2022,
    HEALTH_2023,
    HEALTH_DECREASE,
    HEALTH_DIFF,
    HEALTH_DISCLOSURE,
    HEALTH_FOOTNOTE,
    HEALTH_INCREASE,
    HEALTH_NOCHANGE,
    HEALTH_NOTES,
    HEALTH_SOURCE_WITH_2022,
    HEALTH_US_BAR,
    MARRIAGE_BANNER,
    MARRIAGE_DISCLOSURE,
    MARRIAGE_SOURCE,
    MARRIAGE_US_EXCLUDES_PR,
    WHY_WOMEN,
    assets_dir,
    escape,
    write_html_file,
)

def _health_rows_payload(rows):
    return [
        {
            "year": r["year"],
            "geo": r["geo_name"],
            "age": r["age_group"],
            "coverage": r["coverage"],
            "estimate": r["estimate"],
            "moe": r["moe"],
            "count": r["count"],
            "universe": r["universe"],
        }
        for r in rows
    ]

def write_health_dashboard(rows, table):
    """Write the five-tab health insurance HTML file used on the guidance page."""
    geos = ["United States"] + sorted({r["geo_name"] for r in rows if r["geo_name"] != "United States"})
    geo_opts = "\n".join(f'<option value="{escape(g)}">{escape(g)}</option>' for g in geos)
    age_opts = "\n".join(
        f'<option value="{escape(a)}">{escape(AGE_DISPLAY[a])}</option>' for a in AGE_ORDER
    )
    cov_opts = "\n".join(f'<option value="{escape(c)}">{escape(c)}</option>' for c in COVERAGE_ORDER)
    medicaid = load_medicaid()
    fig1 = build_coverage_comparison(table, "United States", "All ages", 2019, 2023, HEALTH_2019, HEALTH_2023)
    fig2 = build_coverage_comparison(table, "United States", "All ages", 2022, 2023, HEALTH_2022, HEALTH_2023)
    fig3, _, _ = build_state_matrix(table, medicaid, 2019, 2023)
    fig4, _, _ = build_state_matrix(table, medicaid, 2022, 2023)
    fig5, _ = build_ranked_bars(table)
    figs = {
        "tab1": fig1.to_json(),
        "tab2": fig2.to_json(),
        "tab3": fig3.to_json(),
        "tab4": fig4.to_json(),
        "tab5": fig5.to_json(),
    }
    body = f"""
<div class="wrap">
  <div class="banner">Health Insurance Coverage and Type by State</div>
  <p style="text-align:center;margin:10px 0 0;font-weight:bold;letter-spacing:0.04em;">COMPARISONS</p>
  <div class="tabs" role="tablist" aria-label="Health insurance views">
    <button type="button" role="tab" id="tab-btn-1" aria-controls="tab-1" aria-selected="true">Coverage: 2019 and 2023</button>
    <button type="button" role="tab" id="tab-btn-2" aria-controls="tab-2" aria-selected="false">Coverage: 2022 and 2023</button>
    <button type="button" role="tab" id="tab-btn-3" aria-controls="tab-3" aria-selected="false">States: 2019 and 2023</button>
    <button type="button" role="tab" id="tab-btn-4" aria-controls="tab-4" aria-selected="false">States: 2022 and 2023</button>
    <button type="button" role="tab" id="tab-btn-5" aria-controls="tab-5" aria-selected="false">Coverage By State: 2023</button>
  </div>
  <p class="hint" id="hint-compare">Use the tabs at the top to toggle between years. Use drop-downs to filter on state and/or age groups.</p>
  <p class="hint" id="hint-matrix" hidden>Click the buttons to filter on or clear statistical change and/or state Medicaid expansion status.</p>
  <div class="arrow-key" id="arrow-key" hidden>
    <span><b>Arrow key:</b></span>
    <span style="color:#6B3FA0">▲ Significant increase</span>
    <span style="color:#8A8A8A">✕ No significant change</span>
    <span style="color:#E06A2F">▼ Significant decrease</span>
    <span>Use the Yes / No buttons to filter by Medicaid expansion (KFF, January 2023).</span>
  </div>
  <div class="controls" id="controls-compare">
    <label>Geography
      <select id="geo-menu" aria-label="Geography">{geo_opts}</select>
    </label>
    <label>Age Group
      <select id="age-menu" aria-label="Age group">{age_opts}</select>
    </label>
    <button type="button" id="notes-btn">Notes</button>
  </div>
  <div class="controls" id="controls-matrix" hidden>
    <label>Geography
      <select id="matrix-geo" aria-label="Matrix geography">
        <option value="All">All</option>
        {geo_opts}
      </select>
    </label>
    <label>Age Group
      <select id="matrix-age" aria-label="Matrix age group">{age_opts}</select>
    </label>
    <button type="button" class="filter-btn" id="flt-up" aria-pressed="true" title="Significant increase">▲ Significant increase</button>
    <button type="button" class="filter-btn" id="flt-none" aria-pressed="true" title="No change">✕ No change</button>
    <button type="button" class="filter-btn" id="flt-down" aria-pressed="true" title="Significant decrease">▼ Significant decrease</button>
    <span id="medicaid-label">Expanded Medicaid?</span>
    <button type="button" class="filter-btn" id="flt-yes" aria-pressed="false">Yes</button>
    <button type="button" class="filter-btn" id="flt-no" aria-pressed="false">No</button>
    <button type="button" id="notes-btn-2">Notes</button>
  </div>
  <div class="controls" id="controls-rank" hidden>
    <label>Type of health coverage
      <select id="type-menu" aria-label="Type of health coverage">{cov_opts}</select>
    </label>
    <label>Age group
      <select id="rank-age" aria-label="Age group">{age_opts}</select>
    </label>
    <button type="button" id="notes-btn-3">Notes</button>
  </div>
  <div class="notes" id="notes-panel" hidden>
    <h2 style="margin:0 0 8px;font-size:16px;">Notes</h2>
    <p>{escape(HEALTH_NOTES)}</p>
  </div>
  <div class="panel" role="tabpanel" id="tab-1" aria-labelledby="tab-btn-1"><div id="plot-tab1"></div></div>
  <div class="panel" role="tabpanel" id="tab-2" aria-labelledby="tab-btn-2" hidden><div id="plot-tab2"></div></div>
  <div class="panel" role="tabpanel" id="tab-3" aria-labelledby="tab-btn-3" hidden><div id="plot-tab3" style="height:1760px"></div></div>
  <div class="panel" role="tabpanel" id="tab-4" aria-labelledby="tab-btn-4" hidden><div id="plot-tab4" style="height:1760px"></div></div>
  <div class="panel" role="tabpanel" id="tab-5" aria-labelledby="tab-btn-5" hidden><div id="plot-tab5"></div></div>
  <p class="hint">{escape(HEALTH_FOOTNOTE)} Coverage types overlap and do not sum to 100 percent. Margins of error are 90 percent margins of error.
  Published tables:
  <a href="https://data.census.gov/table/ACSST1Y2023.S2701">S2701</a>,
  <a href="https://data.census.gov/table/ACSST1Y2023.S2703">S2703</a>, and
  <a href="https://data.census.gov/table/ACSST1Y2023.S2704">S2704</a>.</p>
  <div class="footer">{escape(HEALTH_DISCLOSURE)}<br>{escape(HEALTH_SOURCE_WITH_2022)}
    Medicaid expansion status is from KFF, Status of State Medicaid Expansion Decisions, as of January 2023.</div>
</div>
"""
    extra = f"""
const FIGS = {{
  tab1: {figs["tab1"]},
  tab2: {figs["tab2"]},
  tab3: {figs["tab3"]},
  tab4: {figs["tab4"]},
  tab5: {figs["tab5"]}
}};
const DATA = {json.dumps(_health_rows_payload(rows))};
const MEDICAID = {json.dumps(medicaid)};
const TYPES = {json.dumps(TYPE_COVERAGES)};
const SUBTYPES = {json.dumps(SUBTYPE_COVERAGES)};
const MATRIX_COVS = {json.dumps(MATRIX_COVERAGES)};
const AGE_TITLE = {json.dumps(AGE_TITLE)};
const AGE_DISPLAY = {json.dumps(AGE_DISPLAY)};
const COLORS = {{y2019: "{HEALTH_2019}", y2022: "{HEALTH_2022}", y2023: "{HEALTH_2023}", diff: "{HEALTH_DIFF}", us: "{HEALTH_US_BAR}"}};

function lookup(geo, age, coverage, year) {{
  return DATA.find(r => r.geo === geo && r.age === age && r.coverage === coverage && r.year === year) || null;
}}
function unrounded(r) {{
  if (!r || r.count == null || !r.universe) return null;
  return 100 * r.count / r.universe;
}}
function significant(a, b) {{
  if (!a || !b || a.estimate == null || a.moe == null || b.estimate == null || b.moe == null) return false;
  const d = Math.sqrt(a.moe*a.moe + b.moe*b.moe);
  if (d === 0) return false;
  return Math.abs(b.estimate - a.estimate) / d > 1;
}}
function diffOf(a, b) {{
  const u = unrounded(a), v = unrounded(b);
  if (u == null || v == null) return null;
  return Math.round((v - u) * 10) / 10;
}}
function fmt(v) {{ return v == null ? "Not available" : v.toFixed(1); }}

function compareTraces(geo, age, yearA, yearB, colorA, colorB) {{
  function group(list) {{
    const names = list.slice().reverse();
    const a = names.map(c => {{ const r = lookup(geo, age, c, yearA); return r ? r.estimate : null; }});
    const b = names.map(c => {{ const r = lookup(geo, age, c, yearB); return r ? r.estimate : null; }});
    const ma = names.map(c => {{ const r = lookup(geo, age, c, yearA); return r ? r.moe : null; }});
    const mb = names.map(c => {{ const r = lookup(geo, age, c, yearB); return r ? r.moe : null; }});
    const diffs = names.map(c => diffOf(lookup(geo, age, c, yearA), lookup(geo, age, c, yearB)));
    const flags = names.map(c => significant(lookup(geo, age, c, yearA), lookup(geo, age, c, yearB)));
    const texts = diffs.map((d, i) => d == null ? "" : ((flags[i] ? "*" : "") + d.toFixed(1)));
    return {{names, a, b, ma, mb, diffs, flags, texts}};
  }}
  return {{types: group(TYPES), subtypes: group(SUBTYPES), geo, age, yearA, yearB, colorA, colorB}};
}}

function renderCompare(div, baseFig, geo, age, yearA, yearB, colorA, colorB) {{
  const g = compareTraces(geo, age, yearA, yearB, colorA, colorB);
  const fig = JSON.parse(JSON.stringify(baseFig));
  const packs = [g.types, g.subtypes];
  // traces: 0-2 types (a,b,diff), 3-5 subtypes
  packs.forEach((p, i) => {{
    const off = i * 3;
    fig.data[off].x = p.a; fig.data[off].y = p.names; fig.data[off].text = p.a.map(fmt);
    fig.data[off].hovertext = p.names.map((n,j) => `The ${{yearA}} estimate for ${{n}} in ${{geo}} was ${{fmt(p.a[j])}} (± ${{fmt(p.ma[j])}})%.`);
    fig.data[off+1].x = p.b; fig.data[off+1].y = p.names; fig.data[off+1].text = p.b.map(fmt);
    fig.data[off+1].hovertext = p.names.map((n,j) => `The ${{yearB}} estimate for ${{n}} in ${{geo}} was ${{fmt(p.b[j])}} (± ${{fmt(p.mb[j])}})%.`);
    fig.data[off+2].x = p.diffs; fig.data[off+2].y = p.names; fig.data[off+2].text = p.texts;
    fig.data[off+2].hovertext = p.names.map((n,j) => {{
      const ageBit = age === "All ages" ? "" : ` in those ${{AGE_DISPLAY[age]}}`;
      const sig = p.flags[j] ? "The change was statistically significant." : "The change was not statistically significant.";
      return `In ${{geo}}, the difference in ${{n}}${{ageBit}} was ${{fmt(p.diffs[j])}} percentage points. ${{sig}}`;
    }});
  }});
  const ageTitle = AGE_TITLE[age];
  fig.layout.annotations[0].text = `Percentage of Health Insurance Type for ${{ageTitle}}<br>in ${{geo}}: ${{yearA}} and ${{yearB}}`;
  fig.layout.annotations[1].text = `Percentage-Point Difference of Health Insurance Types for ${{ageTitle}}<br>in ${{geo}}: ${{yearA}} and ${{yearB}}`;
  fig.layout.title.text = `<b>Percentage and Percentage-Point Difference in Health Insurance Type by State and Age Group: ${{yearA}} and ${{yearB}}</b>`;
  Plotly.react(div, fig.data, fig.layout, {{displayModeBar: false, responsive: false}});
}}

function renderMatrix(div, baseFig, yearA, yearB, age, geoFilter, allowed, medicaidFilter) {{
  const fig = JSON.parse(JSON.stringify(baseFig));
  const xs = [], ys = [], text = [], colors = [], hover = [];
  const geos = [...new Set(DATA.map(r => r.geo))].sort((a,b) => {{
    if (a === "United States") return -1;
    if (b === "United States") return 1;
    const pa = {{Alabama:"AL",Alaska:"AK",Arizona:"AZ",Arkansas:"AR",California:"CA",Colorado:"CO",Connecticut:"CT",Delaware:"DE","District of Columbia":"DC",Florida:"FL",Georgia:"GA",Hawaii:"HI",Idaho:"ID",Illinois:"IL",Indiana:"IN",Iowa:"IA",Kansas:"KS",Kentucky:"KY",Louisiana:"LA",Maine:"ME",Maryland:"MD",Massachusetts:"MA",Michigan:"MI",Minnesota:"MN",Mississippi:"MS",Missouri:"MO",Montana:"MT",Nebraska:"NE",Nevada:"NV","New Hampshire":"NH","New Jersey":"NJ","New Mexico":"NM","New York":"NY","North Carolina":"NC","North Dakota":"ND",Ohio:"OH",Oklahoma:"OK",Oregon:"OR",Pennsylvania:"PA","Puerto Rico":"PR","Rhode Island":"RI","South Carolina":"SC","South Dakota":"SD",Tennessee:"TN",Texas:"TX",Utah:"UT",Vermont:"VT",Virginia:"VA",Washington:"WA","West Virginia":"WV",Wisconsin:"WI",Wyoming:"WY"}}[a] || a;
    const pb = {{Alabama:"AL",Alaska:"AK",Arizona:"AZ",Arkansas:"AR",California:"CA",Colorado:"CO",Connecticut:"CT",Delaware:"DE","District of Columbia":"DC",Florida:"FL",Georgia:"GA",Hawaii:"HI",Idaho:"ID",Illinois:"IL",Indiana:"IN",Iowa:"IA",Kansas:"KS",Kentucky:"KY",Louisiana:"LA",Maine:"ME",Maryland:"MD",Massachusetts:"MA",Michigan:"MI",Minnesota:"MN",Mississippi:"MS",Missouri:"MO",Montana:"MT",Nebraska:"NE",Nevada:"NV","New Hampshire":"NH","New Jersey":"NJ","New Mexico":"NM","New York":"NY","North Carolina":"NC","North Dakota":"ND",Ohio:"OH",Oklahoma:"OK",Oregon:"OR",Pennsylvania:"PA","Puerto Rico":"PR","Rhode Island":"RI","South Carolina":"SC","South Dakota":"SD",Tennessee:"TN",Texas:"TX",Utah:"UT",Vermont:"VT",Virginia:"VA",Washington:"WA","West Virginia":"WV",Wisconsin:"WI",Wyoming:"WY"}}[b] || b;
    return pa < pb ? -1 : 1;
  }});
  const POST = {{Alabama:"AL",Alaska:"AK",Arizona:"AZ",Arkansas:"AR",California:"CA",Colorado:"CO",Connecticut:"CT",Delaware:"DE","District of Columbia":"DC",Florida:"FL",Georgia:"GA",Hawaii:"HI",Idaho:"ID",Illinois:"IL",Indiana:"IN",Iowa:"IA",Kansas:"KS",Kentucky:"KY",Louisiana:"LA",Maine:"ME",Maryland:"MD",Massachusetts:"MA",Michigan:"MI",Minnesota:"MN",Mississippi:"MS",Missouri:"MO",Montana:"MT",Nebraska:"NE",Nevada:"NV","New Hampshire":"NH","New Jersey":"NJ","New Mexico":"NM","New York":"NY","North Carolina":"NC","North Dakota":"ND",Ohio:"OH",Oklahoma:"OK",Oregon:"OR",Pennsylvania:"PA","Puerto Rico":"PR","Rhode Island":"RI","South Carolina":"SC","South Dakota":"SD",Tennessee:"TN",Texas:"TX",Utah:"UT",Vermont:"VT",Virginia:"VA",Washington:"WA","West Virginia":"WV",Wisconsin:"WI",Wyoming:"WY","United States":"US"}};
  geos.forEach(geo => {{
    if (geoFilter && geoFilter !== "All" && geo !== geoFilter) return;
    const exp = MEDICAID[geo] || "";
    if (medicaidFilter && exp !== medicaidFilter) return;
    MATRIX_COVS.forEach(cov => {{
      const a = lookup(geo, age, cov, yearA), b = lookup(geo, age, cov, yearB);
      const d = diffOf(a, b);
      const sig = significant(a, b);
      let label = "not available", sym = "·", color = "#BBBBBB";
      if (d != null && !sig) {{ label = "no significant change"; sym = "✕"; color = "{HEALTH_NOCHANGE}"; }}
      else if (d != null && sig && d > 0) {{ label = "significant increase"; sym = "▲"; color = "{HEALTH_INCREASE}"; }}
      else if (d != null && sig && d < 0) {{ label = "significant decrease"; sym = "▼"; color = "{HEALTH_DECREASE}"; }}
      else if (d != null && sig && d === 0) {{ label = "significant increase"; sym = "▲"; color = "{HEALTH_INCREASE}"; }}
      if (allowed.indexOf(label) === -1 && label !== "not available") return;
      xs.push(cov.replace(" coverage",""));
      ys.push(POST[geo] || geo);
      text.push(sym);
      colors.push(color);
      hover.push(`${{geo}} — ${{cov}}<br>${{yearA}} to ${{yearB}}: ${{label}}` + (d == null ? "" : `<br>Difference: ${{d.toFixed(1)}} percentage points`) + (exp ? `<br>Expanded Medicaid (January 2023): ${{exp}}` : ""));
    }});
  }});
  fig.data[0].x = xs; fig.data[0].y = ys; fig.data[0].text = text; fig.data[0].hovertext = hover;
  fig.data[0].textfont = {{color: colors, size: 16, family: "Arial, sans-serif"}};
  Plotly.react(div, fig.data, fig.layout, {{displayModeBar: false, responsive: false}});
}}

function renderRank(div, coverage, age) {{
  const recs = DATA.filter(r => r.year === 2023 && r.coverage === coverage && r.age === age && r.estimate != null)
    .sort((a,b) => b.estimate - a.estimate || a.geo.localeCompare(b.geo));
  const names = recs.map(r => r.geo).reverse();
  const vals = recs.map(r => r.estimate).reverse();
  const moes = recs.map(r => r.moe).reverse();
  const colors = recs.map(r => r.geo === "United States" ? COLORS.us : COLORS.y2023).reverse();
  const hover = recs.map(r => `The 2023 estimate for ${{coverage}} in ${{r.geo}} was ${{fmt(r.estimate)}} (± ${{fmt(r.moe)}})%.`).reverse();
  const fig = JSON.parse(JSON.stringify(FIGS.tab5));
  fig.data[0].x = vals; fig.data[0].y = names; fig.data[0].marker.color = colors; fig.data[0].hovertext = hover;
  fig.layout.title.text = `<b>Percentage Change of ${{coverage}} by State and Age Group: 2023</b>`;
  fig.layout.height = Math.max(900, 28 * recs.length + 220);
  Plotly.react(div, fig.data, fig.layout, {{displayModeBar: false, responsive: false}});
}}

Plotly.newPlot("plot-tab1", FIGS.tab1.data, FIGS.tab1.layout, {{displayModeBar: false, responsive: false}});
Plotly.newPlot("plot-tab2", FIGS.tab2.data, FIGS.tab2.layout, {{displayModeBar: false, responsive: false}});
Plotly.newPlot("plot-tab3", FIGS.tab3.data, FIGS.tab3.layout, {{displayModeBar: false, responsive: false}});
Plotly.newPlot("plot-tab4", FIGS.tab4.data, FIGS.tab4.layout, {{displayModeBar: false, responsive: false}});
Plotly.newPlot("plot-tab5", FIGS.tab5.data, FIGS.tab5.layout, {{displayModeBar: false, responsive: false}});

function currentTab() {{
  const btn = document.querySelector('.tabs button[aria-selected="true"]');
  return btn ? btn.getAttribute("aria-controls") : "tab-1";
}}
function showTab(id) {{
  for (let i = 1; i <= 5; i++) {{
    const panel = document.getElementById("tab-" + i);
    const btn = document.getElementById("tab-btn-" + i);
    const on = ("tab-" + i) === id;
    panel.hidden = !on;
    btn.setAttribute("aria-selected", on ? "true" : "false");
  }}
  document.getElementById("controls-compare").hidden = !(id === "tab-1" || id === "tab-2");
  document.getElementById("controls-matrix").hidden = !(id === "tab-3" || id === "tab-4");
  document.getElementById("controls-rank").hidden = id !== "tab-5";
  document.getElementById("hint-compare").hidden = !(id === "tab-1" || id === "tab-2");
  document.getElementById("hint-matrix").hidden = !(id === "tab-3" || id === "tab-4");
  document.getElementById("arrow-key").hidden = !(id === "tab-3" || id === "tab-4");
  window.setTimeout(() => window.dispatchEvent(new Event("resize")), 50);
}}
document.querySelectorAll(".tabs button").forEach(btn => {{
  btn.addEventListener("click", () => showTab(btn.getAttribute("aria-controls")));
  btn.addEventListener("keydown", ev => {{
    if (ev.key === "ArrowRight" || ev.key === "ArrowLeft") {{
      const buttons = [...document.querySelectorAll(".tabs button")];
      const i = buttons.indexOf(ev.target);
      const next = ev.key === "ArrowRight" ? (i + 1) % buttons.length : (i + buttons.length - 1) % buttons.length;
      buttons[next].focus();
      buttons[next].click();
      ev.preventDefault();
    }}
  }});
}});
function toggleNotes() {{
  const p = document.getElementById("notes-panel");
  p.hidden = !p.hidden;
}}
["notes-btn","notes-btn-2","notes-btn-3"].forEach(id => document.getElementById(id).addEventListener("click", toggleNotes));

function refreshCompare() {{
  const geo = document.getElementById("geo-menu").value;
  const age = document.getElementById("age-menu").value;
  renderCompare("plot-tab1", FIGS.tab1, geo, age, 2019, 2023, COLORS.y2019, COLORS.y2023);
  renderCompare("plot-tab2", FIGS.tab2, geo, age, 2022, 2023, COLORS.y2022, COLORS.y2023);
}}
document.getElementById("geo-menu").addEventListener("change", refreshCompare);
document.getElementById("age-menu").addEventListener("change", refreshCompare);

function allowedLabels() {{
  const out = [];
  if (document.getElementById("flt-up").getAttribute("aria-pressed") === "true") out.push("significant increase");
  if (document.getElementById("flt-none").getAttribute("aria-pressed") === "true") out.push("no significant change");
  if (document.getElementById("flt-down").getAttribute("aria-pressed") === "true") out.push("significant decrease");
  return out;
}}
function medicaidFilter() {{
  const y = document.getElementById("flt-yes").getAttribute("aria-pressed") === "true";
  const n = document.getElementById("flt-no").getAttribute("aria-pressed") === "true";
  if (y && !n) return "Yes";
  if (n && !y) return "No";
  return "";
}}
function refreshMatrix() {{
  const geo = document.getElementById("matrix-geo").value;
  const age = document.getElementById("matrix-age").value;
  const allow = allowedLabels();
  const med = medicaidFilter();
  renderMatrix("plot-tab3", FIGS.tab3, 2019, 2023, age, geo, allow, med);
  renderMatrix("plot-tab4", FIGS.tab4, 2022, 2023, age, geo, allow, med);
}}
["matrix-geo","matrix-age"].forEach(id => document.getElementById(id).addEventListener("change", refreshMatrix));
["flt-up","flt-none","flt-down"].forEach(id => {{
  document.getElementById(id).addEventListener("click", ev => {{
    const on = ev.currentTarget.getAttribute("aria-pressed") === "true";
    ev.currentTarget.setAttribute("aria-pressed", on ? "false" : "true");
    refreshMatrix();
  }});
}});
document.getElementById("flt-yes").addEventListener("click", ev => {{
  ev.currentTarget.setAttribute("aria-pressed", ev.currentTarget.getAttribute("aria-pressed") === "true" ? "false" : "true");
  if (ev.currentTarget.getAttribute("aria-pressed") === "true") document.getElementById("flt-no").setAttribute("aria-pressed", "false");
  refreshMatrix();
}});
document.getElementById("flt-no").addEventListener("click", ev => {{
  ev.currentTarget.setAttribute("aria-pressed", ev.currentTarget.getAttribute("aria-pressed") === "true" ? "false" : "true");
  if (ev.currentTarget.getAttribute("aria-pressed") === "true") document.getElementById("flt-yes").setAttribute("aria-pressed", "false");
  refreshMatrix();
}});
function refreshRank() {{
  renderRank("plot-tab5", document.getElementById("type-menu").value, document.getElementById("rank-age").value);
}}
document.getElementById("type-menu").addEventListener("change", refreshRank);
document.getElementById("rank-age").addEventListener("change", refreshRank);
"""
    write_html_file(assets_dir() / "health-insurance-type.html", "Health Insurance Coverage and Type by State", body, extra)

def write_marriage_dashboard(grouped):
    geojson = load_geojson(STATE_GEOJSON)
    intro = build_marriage_intro(grouped, for_static=False)
    map_m = build_marriage_map(grouped, geojson, kind="marriage", for_static=False)
    map_d = build_marriage_map(grouped, geojson, kind="divorce", for_static=False)
    rank = build_marriage_ranking(grouped, kind="marriage", sort="alphabetical")
    us21 = grouped["United States"][2021]
    body = f"""
<div class="wrap" style="--banner:{MARRIAGE_BANNER}">
  <h2 class="page-title">U.S. Marriage and Divorce Rates for Women by State</h2>
  <div class="tabs" role="tablist" aria-label="Marriage and divorce views">
    <button type="button" role="tab" id="m-tab-btn-1" aria-controls="m-tab-1" aria-selected="true">Introduction</button>
    <button type="button" role="tab" id="m-tab-btn-2" aria-controls="m-tab-2" aria-selected="false">Map</button>
    <button type="button" role="tab" id="m-tab-btn-3" aria-controls="m-tab-3" aria-selected="false">Ranking Table</button>
  </div>
  <div class="panel" role="tabpanel" id="m-tab-1" aria-labelledby="m-tab-btn-1">
    <div style="display:flex;gap:20px;align-items:flex-start;flex-wrap:wrap;">
      <div style="flex:1 1 420px;min-width:320px;font-size:14px;line-height:1.5;">
        <p>The marriage and divorce rates are the number of women who got married or divorced within the past 12 months in the United States, per 1,000 women aged 15 and over.</p>
        <p class="formula">2,052,806 women married within the last year<br>÷ 138,041,976 women aged 15 and over ≈ 0.0149<br>0.0149 × 1,000 = 14.9</p>
        <p>The national marriage rate for 2021 was <strong>14.9</strong>. That means that 14.9 out of every 1,000 women aged 15 and over got married in the past 12 months in the United States. The national divorce rate for 2021 was <strong>6.9</strong>.</p>
        <h3 style="font-size:16px;margin:18px 0 8px;">Why are the estimates only shown for women?</h3>
        <p>{escape(WHY_WOMEN)}</p>
      </div>
      <div style="flex:1 1 420px;min-width:320px;">
        <p style="text-align:center;"><strong>Did you know?</strong><br>The United States marriage and divorce rates both decreased in the last 10 years.</p>
        <div id="plot-intro"></div>
        <p style="text-align:center;font-size:13px;">Hover over data in the figures for more details.<br>(+/- 0.2) Margins of error are shown in parentheses.</p>
      </div>
    </div>
  </div>
  <div class="panel" role="tabpanel" id="m-tab-2" aria-labelledby="m-tab-btn-2" hidden>
    <div class="controls">
      <fieldset style="border:0;padding:0;margin:0;">
        <legend>Select marriage or divorce.</legend>
        <label><input type="radio" name="map-kind" value="marriage" checked> Marriage</label>
        <label><input type="radio" name="map-kind" value="divorce"> Divorce</label>
      </fieldset>
    </div>
    <div id="plot-map-m"></div>
    <div id="plot-map-d" hidden></div>
  </div>
  <div class="panel" role="tabpanel" id="m-tab-3" aria-labelledby="m-tab-btn-3" hidden>
    <div class="controls">
      <fieldset style="border:0;padding:0;margin:0;">
        <legend>Select marriage or divorce.</legend>
        <label><input type="radio" name="rank-kind" value="marriage" checked> Marriage</label>
        <label><input type="radio" name="rank-kind" value="divorce"> Divorce</label>
      </fieldset>
      <fieldset style="border:0;padding:0;margin:0;">
        <legend>Sort by</legend>
        <label><input type="radio" name="rank-sort" value="alphabetical" checked> Alphabetical</label>
        <label><input type="radio" name="rank-sort" value="2021"> 2021 ranked</label>
        <label><input type="radio" name="rank-sort" value="2011"> 2011 ranked</label>
      </fieldset>
    </div>
    <div id="plot-rank"></div>
    <p><a href="https://www.census.gov/programs-surveys/acs/data/data-tables-and-tools/ranking-tables.html">Click here for the 2021 American Community Survey 1-year estimates ranking tables.</a></p>
  </div>
  <p class="hint">{escape(MARRIAGE_US_EXCLUDES_PR)}</p>
  <div class="footer">{escape(MARRIAGE_DISCLOSURE)}<br>{escape(MARRIAGE_SOURCE)}</div>
</div>
"""
    # Ranking payload for client-side resorted plots: we prebuild 6 figures? Heavy.
    # Build three sorts x two kinds = 6 json blobs. Acceptable size.
    ranks = {}
    for kind in ("marriage", "divorce"):
        for sort in ("alphabetical", "2021", "2011"):
            ranks[f"{kind}_{sort}"] = build_marriage_ranking(grouped, kind=kind, sort=sort).to_json()
    extra = f"""
const INTRO = {intro.to_json()};
const MAP_M = {map_m.to_json()};
const MAP_D = {map_d.to_json()};
const RANKS = {{
  "marriage_alphabetical": {ranks["marriage_alphabetical"]},
  "marriage_2021": {ranks["marriage_2021"]},
  "marriage_2011": {ranks["marriage_2011"]},
  "divorce_alphabetical": {ranks["divorce_alphabetical"]},
  "divorce_2021": {ranks["divorce_2021"]},
  "divorce_2011": {ranks["divorce_2011"]}
}};
Plotly.newPlot("plot-intro", INTRO.data, INTRO.layout, {{displayModeBar: false, responsive: false}});
Plotly.newPlot("plot-map-m", MAP_M.data, MAP_M.layout, {{displayModeBar: false, responsive: false}});
Plotly.newPlot("plot-map-d", MAP_D.data, MAP_D.layout, {{displayModeBar: false, responsive: false}});
Plotly.newPlot("plot-rank", RANKS.marriage_alphabetical.data, RANKS.marriage_alphabetical.layout, {{displayModeBar: false, responsive: false}});

function showMTab(id) {{
  for (let i = 1; i <= 3; i++) {{
    const panel = document.getElementById("m-tab-" + i);
    const btn = document.getElementById("m-tab-btn-" + i);
    const on = ("m-tab-" + i) === id;
    panel.hidden = !on;
    btn.setAttribute("aria-selected", on ? "true" : "false");
  }}
  window.setTimeout(() => window.dispatchEvent(new Event("resize")), 50);
}}
document.querySelectorAll(".tabs button").forEach(btn => {{
  btn.addEventListener("click", () => showMTab(btn.getAttribute("aria-controls")));
  btn.addEventListener("keydown", ev => {{
    if (ev.key === "ArrowRight" || ev.key === "ArrowLeft") {{
      const buttons = [...document.querySelectorAll(".tabs button")];
      const i = buttons.indexOf(ev.target);
      const next = ev.key === "ArrowRight" ? (i + 1) % buttons.length : (i + buttons.length - 1) % buttons.length;
      buttons[next].focus();
      buttons[next].click();
      ev.preventDefault();
    }}
  }});
}});
document.querySelectorAll('input[name="map-kind"]').forEach(inp => {{
  inp.addEventListener("change", ev => {{
    const marriage = ev.target.value === "marriage";
    document.getElementById("plot-map-m").hidden = !marriage;
    document.getElementById("plot-map-d").hidden = marriage;
  }});
}});
function refreshRank() {{
  const kind = document.querySelector('input[name="rank-kind"]:checked').value;
  const sort = document.querySelector('input[name="rank-sort"]:checked').value;
  const fig = RANKS[kind + "_" + sort];
  Plotly.react("plot-rank", fig.data, fig.layout, {{displayModeBar: false, responsive: false}});
}}
document.querySelectorAll('input[name="rank-kind"], input[name="rank-sort"]').forEach(inp => inp.addEventListener("change", refreshRank));
"""
    write_html_file(assets_dir() / "marriage-divorce-rates.html", "U.S. Marriage and Divorce Rates for Women by State", body, extra)

