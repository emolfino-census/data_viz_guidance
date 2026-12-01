"""Plotly figure builders for the three Interactive Chart rebuilds."""
from __future__ import annotations

from acs_stats import (
    coverage_change,
    fmt_count,
    fmt_moe,
    fmt_pct,
    is_significant,
)
from interactive_data import (
    AGE_TITLE,
    MATRIX_COVERAGES,
    POSTAL,
    SUBTYPE_COVERAGES,
    TYPE_COVERAGES,
    health_lookup,
    irish_bin,
    state_name_of_county,
)
from interactive_styles import (
    HEALTH_2019,
    HEALTH_2022,
    HEALTH_2023,
    HEALTH_DIFF,
    HEALTH_DISCLOSURE,
    HEALTH_FOOTNOTE,
    HEALTH_SOURCE,
    HEALTH_SOURCE_WITH_2022,
    HEALTH_US_BAR,
    IRISH_BINS,
    IRISH_FOOTER,
    IRISH_TITLE,
    MARRIAGE_2011,
    MARRIAGE_2021,
    MARRIAGE_DISCLOSURE,
    MARRIAGE_HIGHER,
    MARRIAGE_LOWER,
    MARRIAGE_NODIFF,
    MARRIAGE_SOURCE,
    MARRIAGE_US_EXCLUDES_PR,
    PAGE_WIDTH,
    TITLE_DARK,
    WHY_WOMEN,
    change_symbol,
    map_category,
    wrap_html,
)

def _go():
    import plotly.graph_objects as go
    from plotly.subplots import make_subplots
    return go, make_subplots

def sentence_value_tooltip(year, coverage, geo, estimate, moe):
    return (
        f"The {year} estimate for {coverage} in {geo} was "
        f"{fmt_pct(estimate)} (± {fmt_moe(moe)})%."
    )

def sentence_diff_tooltip(geo, coverage, age, diff, significant):
    age_bit = ""
    if age and age != "All ages":
        age_bit = f" in those {AGE_DISPLAY[age]}"
    change = "The change was statistically significant." if significant else "The change was not statistically significant."
    return (
        f"In {geo}, the difference in {coverage}{age_bit} was "
        f"{fmt_pct(diff)} percentage points. {change}"
    )

def build_coverage_comparison(table, geo, age, year_a, year_b, color_a, color_b, for_static=False):
    """Paired bars plus a change panel, matching Tableau tabs 1 and 2."""
    go, make_subplots = _go()
    type_recs = [(c, health_lookup(table, geo, age, c, year_a), health_lookup(table, geo, age, c, year_b)) for c in TYPE_COVERAGES]
    sub_recs = [(c, health_lookup(table, geo, age, c, year_a), health_lookup(table, geo, age, c, year_b)) for c in SUBTYPE_COVERAGES]

    fig = make_subplots(
        rows=2,
        cols=2,
        shared_yaxes=False,
        vertical_spacing=0.16,
        horizontal_spacing=0.12,
        row_heights=[0.42, 0.58],
        column_widths=[0.58, 0.42],
        subplot_titles=(
            f"Percentage of Health Insurance Type for {AGE_TITLE[age]}<br>in {geo}: {year_a} and {year_b}",
            f"Percentage-Point Difference of Health Insurance Types for {AGE_TITLE[age]}<br>in {geo}: {year_a} and {year_b}",
            "",
            "",
        ),
    )

    def add_group(recs, row, showlegend):
        names = [c for c, *_ in recs]
        y = list(reversed(names))
        ya = [None if a is None else a["estimate"] for _, a, _ in recs][::-1]
        yb = [None if b is None else b["estimate"] for _, _, b in recs][::-1]
        ma = [None if a is None else a["moe"] for _, a, _ in recs][::-1]
        mb = [None if b is None else b["moe"] for _, _, b in recs][::-1]
        diffs, flags, texts = [], [], []
        for _, a, b in recs:
            ch = coverage_change(a, b)
            diffs.append(ch["diff_rounded"])
            flags.append(ch["significant"])
            star = "*" if ch["significant"] and ch["diff_rounded"] is not None else ""
            if ch["diff_rounded"] is None:
                texts.append("")
            else:
                shown = 0.0 if abs(ch["diff_rounded"]) < 0.05 else ch["diff_rounded"]
                texts.append(f"{star}{shown:.1f}")
        diffs = diffs[::-1]
        flags = flags[::-1]
        texts = texts[::-1]
        hover_a = [sentence_value_tooltip(year_a, n, geo, est, moe) for n, est, moe in zip(y, ya, ma)]
        hover_b = [sentence_value_tooltip(year_b, n, geo, est, moe) for n, est, moe in zip(y, yb, mb)]
        hover_d = []
        for n, d, sig in zip(y, diffs, flags):
            hover_d.append(sentence_diff_tooltip(geo, n, age, d, sig))
        fig.add_trace(
            go.Bar(
                x=ya, y=y, orientation="h", name=str(year_a), marker_color=color_a,
                text=[fmt_pct(v) for v in ya], textposition="outside", cliponaxis=False,
                hovertext=hover_a, hoverinfo="text", showlegend=showlegend, legendgroup="years",
            ),
            row=row, col=1,
        )
        fig.add_trace(
            go.Bar(
                x=yb, y=y, orientation="h", name=str(year_b), marker_color=color_b,
                text=[fmt_pct(v) for v in yb], textposition="outside", cliponaxis=False,
                hovertext=hover_b, hoverinfo="text", showlegend=showlegend, legendgroup="years",
            ),
            row=row, col=1,
        )
        fig.add_trace(
            go.Bar(
                x=diffs, y=y, orientation="h", name="Change", marker_color=HEALTH_DIFF,
                text=texts, textposition="outside", cliponaxis=False,
                hovertext=hover_d, hoverinfo="text", showlegend=False,
            ),
            row=row, col=2,
        )
        return names

    add_group(type_recs, 1, True)
    add_group(sub_recs, 2, False)

    fig.update_xaxes(title_text="Percent", range=[-2, 118], ticks="outside", row=1, col=1)
    fig.update_xaxes(title_text="Percent", range=[-2, 118], ticks="outside", row=2, col=1)
    fig.update_xaxes(title_text="Percentage points", range=[-6.5, 6.5], ticks="outside", zeroline=True, zerolinecolor="#444", row=1, col=2)
    fig.update_xaxes(title_text="Percentage points", range=[-6.5, 6.5], ticks="outside", zeroline=True, zerolinecolor="#444", row=2, col=2)
    fig.update_yaxes(title_text="Type", row=1, col=1)
    fig.update_yaxes(title_text="Subtype", row=2, col=1)
    fig.update_yaxes(showticklabels=False, row=1, col=2)
    fig.update_yaxes(showticklabels=False, row=2, col=2)

    fig.update_layout(
        width=PAGE_WIDTH,
        height=1020,
        barmode="group",
        bargap=0.28,
        bargroupgap=0.08,
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(family="Arial, sans-serif", color="#222", size=12),
        legend=dict(orientation="h", yanchor="bottom", y=1.12, x=0.0, xanchor="left", title=None),
        margin=dict(l=180, r=60, t=190, b=200),
        title=dict(
            text=f"<b>Percentage and Percentage-Point Difference in Health Insurance Type<br>by State and Age Group: {year_a} and {year_b}</b>",
            x=0.0,
            xanchor="left",
            y=0.99,
            yanchor="top",
            font=dict(size=15, color=TITLE_DARK),
        ),
        annotations=list(fig.layout.annotations) + [
            dict(
                x=0, y=-0.12, xref="paper", yref="paper", xanchor="left", yanchor="top",
                align="left", showarrow=False, font=dict(size=11, color="#222"),
                text=wrap_html(
                    f"{HEALTH_FOOTNOTE}<br>"
                    "Coverage types overlap and do not sum to 100 percent. Margins of error are 90 percent margins of error.<br>"
                    + (HEALTH_SOURCE_WITH_2022 if {year_a, year_b} & {2022} else HEALTH_SOURCE),
                    width=90,
                ),
            )
        ],
    )
    # Keep subplot titles from colliding with the year legend or the right edge.
    for ann in fig.layout.annotations:
        if ann.text and "Percentage of Health Insurance Type" in (ann.text or ""):
            ann.font = dict(size=11)
        if ann.text and "Percentage-Point Difference" in (ann.text or ""):
            ann.font = dict(size=11)
    
    # Type / subtype group labels just above each left panel
    return fig

def build_state_matrix(table, medicaid, year_a, year_b, age="All ages", for_static=False):
    """Arrow matrix of significant change by state and coverage type."""
    go, _ = _go()
    geos = ["United States"] + sorted(
        {g for (g, a, c, y) in table if g not in ("United States",) and a == age},
        key=lambda n: POSTAL.get(n, n),
    )
    symbols, colors, hovers = [], [], []
    xs, ys, custom = [], [], []
    y_labels = []
    for geo in geos:
        postal = POSTAL.get(geo, geo)
        y_labels.append(postal)
        for cov in MATRIX_COVERAGES:
            rec_a = health_lookup(table, geo, age, cov, year_a)
            rec_b = health_lookup(table, geo, age, cov, year_b)
            ch = coverage_change(rec_a, rec_b)
            sym, color, label = change_symbol(ch)
            xs.append(cov.replace(" coverage", "").replace("Employer-sponsored", "Employer-<br>sponsored").replace("Direct-purchased", "Direct-<br>purchased"))
            ys.append(postal)
            symbols.append(sym)
            colors.append(color)
            expanded = medicaid.get(geo, "")
            hovers.append(
                f"{geo} — {cov}<br>{year_a} to {year_b}: {label}"
                + (f"<br>Difference: {ch['diff_rounded']:.1f} percentage points" if ch["diff_rounded"] is not None else "")
                + (f"<br>Expanded Medicaid (January 2023): {expanded}" if expanded else "")
            )
            custom.append({"geo": geo, "coverage": cov, "label": label, "expanded": expanded, "postal": postal})

    short_x = [c.replace(" coverage", "") for c in MATRIX_COVERAGES]
    fig = go.Figure(
        go.Scatter(
            x=xs,
            y=ys,
            mode="text",
            text=symbols,
            textfont=dict(color=colors, size=16, family="Arial, sans-serif"),
            hovertext=hovers,
            hoverinfo="text",
            showlegend=False,
        )
    )
    fig.update_xaxes(
        type="category",
        side="top",
        tickangle=0,
        title=None,
        showgrid=True,
        gridcolor="#E4E4E4",
    )
    fig.update_yaxes(
        type="category",
        categoryorder="array",
        categoryarray=list(reversed(y_labels)),
        showgrid=True,
        gridcolor="#E4E4E4",
        automargin=True,
    )
    note = (
        f"Statistical Change in Health Insurance Type by State and Age Group: {year_a} and {year_b}<br>"
        "<span style='font-size:12px'>Purple ▲ = significant increase. Gray ✕ = no significant change. "
        "Orange ▼ = significant decrease. Medicaid expansion status is from KFF as of January 2023.</span>"
    )
    fig.update_layout(
        width=PAGE_WIDTH,
        height=1660,
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(family="Arial, sans-serif", color="#222", size=11),
        margin=dict(l=70, r=36, t=150, b=230),
        title=dict(
            text=f"<b>{note}</b>",
            x=0.01, xanchor="left", y=0.985, yanchor="top",
            font=dict(size=14, color=TITLE_DARK), pad=dict(t=14, l=8, b=8),
        ),
        annotations=[
            dict(
                x=0, y=-0.08, xref="paper", yref="paper", xanchor="left", yanchor="top",
                align="left", showarrow=False, font=dict(size=11, color="#222"),
                text=wrap_html(
                    f"{HEALTH_FOOTNOTE}<br>{HEALTH_DISCLOSURE}<br>"
                    + (HEALTH_SOURCE_WITH_2022 if year_a==2022 or year_b==2022 else HEALTH_SOURCE),
                    width=96,
                ),
            )
        ],
    )
    return fig, custom, geos

def build_ranked_bars(table, coverage="Any coverage", age="All ages", year=2023, for_static=False):
    go, _ = _go()
    recs = []
    for (geo, a, c, y), rec in table.items():
        if a == age and c == coverage and y == year:
            if rec["estimate"] is None:
                continue
            recs.append(rec)
    recs.sort(key=lambda r: (-r["estimate"], r["geo_name"]))
    names = [r["geo_name"] for r in recs]
    values = [r["estimate"] for r in recs]
    moes = [r["moe"] for r in recs]
    colors = [HEALTH_US_BAR if n == "United States" else HEALTH_2023 for n in names]
    hovers = [
        sentence_value_tooltip(year, coverage, n, v, m)
        for n, v, m in zip(names, values, moes)
    ]
    fig = go.Figure(
        go.Bar(
            x=list(reversed(values)),
            y=list(reversed(names)),
            orientation="h",
            marker_color=list(reversed(colors)),
            hovertext=list(reversed(hovers)),
            hoverinfo="text",
            showlegend=False,
        )
    )
    title = f"Percentage Change of {coverage.title()} by State and Age Group: {year}"
    fig.update_layout(
        width=PAGE_WIDTH,
        height=max(960, 28 * len(names) + 340),
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(family="Arial, sans-serif", color="#222", size=11),
        margin=dict(l=150, r=40, t=100, b=170),
        title=dict(
            text=f"<b>{title}</b>",
            x=0.5, xanchor="center", y=0.99, yanchor="top",
            font=dict(size=15, color=TITLE_DARK), pad=dict(t=10, b=8),
        ),
        xaxis=dict(title="Percent", range=[0, 105], gridcolor="#E6E6E6"),
        yaxis=dict(automargin=True),
        annotations=[
            dict(
                x=0, y=-0.06, xref="paper", yref="paper", xanchor="left", yanchor="top",
                align="left", showarrow=False, font=dict(size=11, color="#222"),
                text=wrap_html(
                    "The United States row is shown in light blue. Margins of error are 90 percent margins of error.<br>"
                    + HEALTH_SOURCE,
                    width=100,
                ),
            )
        ],
    )
    return fig, recs

def county_table_url(rec):
    if rec["state_fips"] == "72":
        return f"https://data.census.gov/table/ACSDP5Y2023.DP02PR?g=050XX00US{rec['fips']}"
    return f"https://data.census.gov/table/ACSDP5Y2023.DP02?g=050XX00US{rec['fips']}"

def irish_tooltip(county, state_rec, us, for_chart=True):
    state_name = state_name_of_county(county["geo_name"]) or ""
    state_pop = f"{fmt_count(state_rec['irish_count'])} (+/- {fmt_count(state_rec['irish_count_moe'])})" if state_rec else "Not available"
    moe_label = "90 percent margin of error"
    # The live Tableau tooltip does not say "90 percent". This rebuild adds
    # that phrase so the margin is not described only as "+/-".
    return (
        f"<b>{county['geo_name']}</b><br>"
        f"Percent Irish: {fmt_pct(county['percent'])}% (+/- {fmt_moe(county['percent_moe'])}%)<br>"
        f"Irish population: {fmt_count(county['irish_count'])} (+/- {fmt_count(county['irish_count_moe'])})<br>"
        f"{state_name} Irish population: {state_pop}<br>"
        f"U.S. Irish population: {fmt_count(us['irish_count'])} (+/- {fmt_count(us['irish_count_moe'])})<br>"
        f"U.S. percent is {fmt_pct(us['percent'])}% (+/- {fmt_moe(us['percent_moe'])}%)<br>"
        f"Margins of error are {moe_label}.<br>"
        f"<a href='{county_table_url(county)}'>Access more ancestry data within the American Community Survey "
        f"Selected Social Characteristics for {county['geo_name']}.</a>"
    )

def build_irish_map(us, states, counties, geojson, state_name=None, for_static=False):
    go, _ = _go()
    by_name = {s["geo_name"]: s for s in states}
    if state_name:
        wanted = [c for c in counties if state_name_of_county(c["geo_name"]) == state_name]
        state_rec = by_name.get(state_name)
        header = (
            f"{state_name} Irish ancestry: {fmt_pct(state_rec['percent'])}% "
            f"(+/- {fmt_moe(state_rec['percent_moe'])})"
            if state_rec else state_name
        )
        subtitle = "Irish Ancestry as a Percentage of Each County's Population"
    else:
        wanted = counties
        state_rec = None
        header = "Where Irish Eyes Are Smiling"
        subtitle = "Irish Ancestry as a Percentage of Each County's Population"

    # Split PR for the national inset; keep true coordinates for state zoom.
    pr = [c for c in wanted if c["state_fips"] == "72"]
    rest = [c for c in wanted if c["state_fips"] != "72"]

    def traces_for(records, geo_name):
        fips = [r["fips"] for r in records]
        z = [0.0 if r["percent"] is None else r["percent"] for r in records]
        text = [irish_tooltip(r, by_name.get(state_name_of_county(r["geo_name"])), us) for r in records]
        colors = [irish_bin(r["percent"])[1] for r in records]
        return go.Choropleth(
            geojson=geojson,
            locations=fips,
            z=z,
            featureidkey="properties.GEOID",
            customdata=text,
            hovertemplate="%{customdata}<extra></extra>",
            colorscale=[
                [0.00, "#B3E0A6"],
                [0.25, "#B3E0A6"],
                [0.25, "#7FC572"],
                [0.50, "#7FC572"],
                [0.50, "#5EA654"],
                [0.75, "#5EA654"],
                [0.75, "#378848"],
                [0.999, "#378848"],
                [1.00, "#24693D"],
            ],
            zmin=0,
            zmax=20,
            showscale=False,
            geo=geo_name,
        )

    fig = go.Figure()
    if state_name:
        fig.add_trace(traces_for(wanted, "geo"))
        fig.update_geos(
            fitbounds="locations",
            visible=False,
            showland=True,
            landcolor="white",
            bgcolor="white",
            lakecolor="white",
            subunitcolor="white",
        )
        height, top, bottom = 700, 120, 110
    else:
        fig.add_trace(traces_for(rest, "geo"))
        if pr:
            fig.add_trace(traces_for(pr, "geo2"))
        fig.update_geos(scope="usa", projection_type="albers usa", showlakes=False, bgcolor="white",
                        landcolor="white", subunitcolor="white", domain=dict(x=[0, 0.78], y=[0, 1]))
        fig.update_layout(
            geo2=dict(
                domain=dict(x=[0.80, 0.98], y=[0.04, 0.28]),
                fitbounds="locations",
                visible=False,
                bgcolor="white",
                landcolor="white",
                subunitcolor="#666",
                showframe=True,
                framecolor="#666",
            )
        )
        height, top, bottom = 680, 120, 120

    # Manual legend with colored squares that render in both HTML and PNG.
    legend_y = 0.62
    fig.add_annotation(x=0.82, y=legend_y + 0.07, xref="paper", yref="paper", xanchor="left",
                       text="<b>Percent Irish</b>", showarrow=False, font=dict(size=13, color="#222"))
    for i, (_, label, color) in enumerate(IRISH_BINS):
        fig.add_annotation(
            x=0.82, y=legend_y - i * 0.05, xref="paper", yref="paper",
            xanchor="left", yanchor="middle", showarrow=False,
            text=f"<span style='color:{color};font-size:16px;'>█</span>  {label}",
            font=dict(size=12, color="#222"),
        )
    fig.add_annotation(
        x=0.82, y=0.30 if not state_name else 0.28, xref="paper", yref="paper", xanchor="left",
        text=f"U.S. percent is {fmt_pct(us['percent'])}% (+/- {fmt_moe(us['percent_moe'])})<br>90 percent margin of error.",
        showarrow=False, align="left", font=dict(size=12, color="#222"),
    )
    if not state_name:
        fig.add_annotation(x=0.89, y=0.005, xref="paper", yref="paper", text="Puerto Rico",
                           showarrow=False, font=dict(size=11, color="#222"))

    footer = (
        "Source: U.S. Census Bureau, 2019–2023 American Community Survey 5-Year Estimates, Table DP02.<br>"
        "Margins of error are 90 percent margins of error. They also appear in the data table under the chart."
    )
    if for_static and state_name:
        footer += f"<br>This preview shows {state_name}. The HTML file has a menu to choose a state."
    elif for_static:
        footer += "<br>This preview shows all counties. The HTML file has a menu to choose a state."

    fig.update_layout(
        width=PAGE_WIDTH,
        height=height,
        paper_bgcolor="white",
        margin=dict(l=24, r=24, t=top, b=bottom),
        title=None,
        annotations=list(fig.layout.annotations) + [
            dict(x=0, y=1.16, xref="paper", yref="paper", xanchor="left", yanchor="top",
                 text=f"<b>{header}</b>", font=dict(size=26 if not state_name else 22, color=IRISH_TITLE), showarrow=False),
            dict(x=0, y=1.07, xref="paper", yref="paper", xanchor="left", yanchor="top",
                 text=subtitle, font=dict(size=14, color="#6E6E6E"), showarrow=False),
            dict(x=0, y=-0.06, xref="paper", yref="paper", xanchor="left", yanchor="top", align="left",
                 text=footer, font=dict(size=11, color="#FFFFFF"), showarrow=False),
        ],
        shapes=[
            dict(type="rect", x0=-0.04, x1=1.04, y0=-0.18, y1=-0.03, xref="paper", yref="paper",
                 fillcolor=IRISH_FOOTER, line_width=0, layer="below"),
        ],
    )
    return fig

def build_marriage_intro(grouped, for_static=True):
    """Introduction page: left-hand explainer, U.S. bars with 90 percent MOE labels, and the why-women note."""
    go, _ = _go()
    us11, us21 = grouped["United States"][2011], grouped["United States"][2021]
    fig = go.Figure()

    def bar_label(rate, moe):
        return f"{rate:.1f}<br>(+/- {moe:.1f})"

    def hover(year, kind, rate, moe):
        word = "new marriages" if kind == "marriage" else "divorces"
        return (
            f"{rate:.1f} (+/- {moe:.1f})<br>"
            f"In {year}, there were {rate:.1f} {word} within the past year "
            f"for every 1,000 women aged 15 and over in the United States."
        )

    fig.add_trace(go.Bar(
        x=["Marriage rates", "Divorce rates"],
        y=[us11["marriage_rate"], us11["divorce_rate"]],
        name="2011", marker_color=MARRIAGE_2011,
        text=[
            bar_label(us11["marriage_rate"], us11["marriage_rate_moe"]),
            bar_label(us11["divorce_rate"], us11["divorce_rate_moe"]),
        ],
        textposition="outside", cliponaxis=False,
        hovertext=[
            hover(2011, "marriage", us11["marriage_rate"], us11["marriage_rate_moe"]),
            hover(2011, "divorce", us11["divorce_rate"], us11["divorce_rate_moe"]),
        ],
        hoverinfo="text",
    ))
    fig.add_trace(go.Bar(
        x=["Marriage rates", "Divorce rates"],
        y=[us21["marriage_rate"], us21["divorce_rate"]],
        name="2021", marker_color=MARRIAGE_2021,
        text=[
            bar_label(us21["marriage_rate"], us21["marriage_rate_moe"]),
            bar_label(us21["divorce_rate"], us21["divorce_rate_moe"]),
        ],
        textposition="outside", cliponaxis=False,
        hovertext=[
            hover(2021, "marriage", us21["marriage_rate"], us21["marriage_rate_moe"]),
            hover(2021, "divorce", us21["divorce_rate"], us21["divorce_rate_moe"]),
        ],
        hoverinfo="text",
    ))
    fig.update_layout(
        width=PAGE_WIDTH,
        height=700,
        barmode="group",
        bargap=0.35,
        paper_bgcolor="white",
        plot_bgcolor="#F7F7F7",
        font=dict(family="Arial, sans-serif", color="#222", size=13),
        legend=dict(
            orientation="h", yanchor="top", y=0.47, x=0.76, xanchor="center",
            title=dict(text="Year"), bgcolor="rgba(255,255,255,0)",
        ),
        margin=dict(l=36, r=36, t=72, b=24),
        xaxis=dict(domain=[0.52, 1.0], title=None, anchor="y"),
        yaxis=dict(
            title="(Per 1,000 women aged 15 and over)",
            range=[0, 24],
            gridcolor="#E0E0E0",
            domain=[0.52, 0.84],
            anchor="x",
        ),
        title=dict(
            text="<b>U.S. Marriage and Divorce Rates for Women by State</b>",
            x=0.5, xanchor="center", y=0.985, yanchor="top",
            font=dict(size=22, color="#111"), pad=dict(t=6, b=6),
        ),
        annotations=[
            dict(
                x=0.0, y=0.86, xref="paper", yref="paper", xanchor="left", yanchor="top", align="left",
                text=(
                    "The marriage and divorce rates are the number of<br>"
                    "women who got married or divorced within the past<br>"
                    "12 months in the United States, per 1,000 women<br>"
                    "aged 15 and over.<br><br>"
                    "<i>2,052,806 women married within the last year</i><br>"
                    "<i>÷ 138,041,976 women aged 15 and over ≈ 0.0149</i><br>"
                    "<i>0.0149 × 1,000 = 14.9</i><br><br>"
                    "The national marriage rate for 2021 was <b>14.9</b>.<br>"
                    "That means that 14.9 out of every 1,000 women<br>"
                    "aged 15 and over got married in the past 12 months<br>"
                    "in the United States. The national divorce rate<br>"
                    "for 2021 was <b>6.9</b>."
                ),
                showarrow=False, font=dict(size=12, color="#222"),
            ),
            dict(
                x=0.76, y=0.90, xref="paper", yref="paper", xanchor="center", yanchor="bottom",
                text="<b>Did you know?</b><br>The United States marriage and divorce rates<br>both decreased in the last 10 years.",
                showarrow=False, font=dict(size=13, color="#222"), align="center",
            ),
            dict(
                x=0.76, y=0.415, xref="paper", yref="paper", xanchor="center", yanchor="top", align="center",
                text="(+/- 0.2) Margins of error are shown in parentheses.",
                showarrow=False, font=dict(size=12, color="#222"),
            ),
            dict(
                x=0.0, y=0.36, xref="paper", yref="paper", xanchor="left", yanchor="top", align="left",
                text="<b>Why are the estimates only shown for women?</b><br>" + wrap_html(WHY_WOMEN, width=108),
                showarrow=False, font=dict(size=12, color="#222"),
            ),
            dict(
                x=0.0, y=0.135, xref="paper", yref="paper", xanchor="left", yanchor="top", align="left",
                text=wrap_html(f"{MARRIAGE_DISCLOSURE}<br>{MARRIAGE_SOURCE}", width=108),
                showarrow=False, font=dict(size=11, color="#222"),
            ),
        ],
    )
    return fig


def build_marriage_map(grouped, geojson, kind="marriage", for_static=False):
    go, _ = _go()
    us = grouped["United States"][2021]
    us_rate = us["marriage_rate"] if kind == "marriage" else us["divorce_rate"]
    us_moe = us["marriage_rate_moe"] if kind == "marriage" else us["divorce_rate_moe"]
    label = "Marriage rate" if kind == "marriage" else "Divorce rate"
    records = []
    for name, years in grouped.items():
        if name == "United States" or 2021 not in years:
            continue
        rec = years[2021]
        rate = rec["marriage_rate"] if kind == "marriage" else rec["divorce_rate"]
        moe = rec["marriage_rate_moe"] if kind == "marriage" else rec["divorce_rate_moe"]
        cat, color = map_category(rate, moe, us_rate, us_moe)
        diff = None if rate is None or us_rate is None else rate - us_rate
        more_less = "more" if (diff or 0) > 0 else "fewer"
        word = "marriages" if kind == "marriage" else "divorces"
        tip = (
            f"<b>{name}</b><br>"
            f"{label}: {fmt_pct(rate)} (+/- {fmt_moe(moe)})<br>"
            f"U.S. rate: {fmt_pct(us_rate)} (+/- {fmt_moe(us_moe)})<br>"
            f"In 2021, there were {abs(diff):.1f} {more_less} {word} per 1,000 women aged 15 and over in {name}."
            if diff is not None else f"<b>{name}</b><br>Estimate not available."
        )
        records.append((name, rec.get("geo_id"), rate, color, cat, tip))

    def add(subset, geo_name, fips_ok):
        recs = [r for r in records if fips_ok(r[1])]
        if not recs:
            return
        fig.add_trace(go.Choropleth(
            geojson=geojson,
            locations=[r[1].zfill(2) if r[1] and r[1] != "US" else "" for r in recs],
            z=[0 if r[4] == "No difference" else 1 if r[4] == "Significantly higher" else -1 if r[4] == "Significantly lower" else -2 for r in recs],
            featureidkey="properties.GEOID",
            customdata=[r[5] for r in recs],
            hovertemplate="%{customdata}<extra></extra>",
            colorscale=[[0, MARRIAGE_LOWER], [0.5, MARRIAGE_NODIFF], [1, MARRIAGE_HIGHER]],
            zmin=-1, zmax=1, showscale=False, geo=geo_name,
            marker=dict(line=dict(width=0.4, color="white")),
        ))

    fig = go.Figure()
    add(records, "geo", lambda g: g not in ("72",) and g != "US")
    add(records, "geo2", lambda g: g == "72")
    fig.update_geos(scope="usa", projection_type="albers usa", showlakes=False, bgcolor="#F3F3F3",
                    landcolor="#F3F3F3", subunitcolor="white", domain=dict(x=[0, 0.78], y=[0, 1]))
    fig.update_layout(geo2=dict(domain=dict(x=[0.80, 0.98], y=[0.04, 0.28]), fitbounds="locations",
                                visible=False, bgcolor="#F3F3F3", showframe=True, framecolor="#666"))
    fig.add_annotation(x=0.80, y=0.62, xref="paper", yref="paper", xanchor="left", align="left",
                       text="<b>Difference between<br>state and national estimate</b><br>"
                            f"<span style='color:{MARRIAGE_NODIFF}'>■</span> No difference<br>"
                            f"<span style='color:{MARRIAGE_HIGHER}'>■</span> Significantly higher<br>"
                            f"<span style='color:{MARRIAGE_LOWER}'>■</span> Significantly lower",
                       showarrow=False, font=dict(size=13, color="#222"))
    fig.add_annotation(x=0.89, y=0.005, xref="paper", yref="paper", text="Puerto Rico", showarrow=False, font=dict(size=11))
    fig.update_layout(
        width=PAGE_WIDTH, height=760, paper_bgcolor="#F3F3F3",
        margin=dict(l=20, r=20, t=80, b=150),
        title=dict(text="<b>U.S. Marriage and Divorce Rates for Women by State</b>", x=0.5, xanchor="center", font=dict(size=22, color="#111")),
        annotations=list(fig.layout.annotations) + [
            dict(x=0, y=-0.10, xref="paper", yref="paper", xanchor="left", yanchor="top", align="left",
                 text=wrap_html(f"Showing 2021 {kind} rates. {MARRIAGE_US_EXCLUDES_PR}<br>{MARRIAGE_SOURCE}"),
                 showarrow=False, font=dict(size=11, color="#222")),
        ],
    )
    return fig

def build_marriage_ranking(grouped, kind="marriage", sort="alphabetical"):
    go, _ = _go()
    us = grouped["United States"]
    us_rate = lambda year: us[year]["marriage_rate" if kind == "marriage" else "divorce_rate"]
    us_moe = lambda year: us[year]["marriage_rate_moe" if kind == "marriage" else "divorce_rate_moe"]
    names = [n for n in grouped if 2011 in grouped[n] and 2021 in grouped[n]]

    def rate(name, year):
        rec = grouped[name][year]
        return rec["marriage_rate" if kind == "marriage" else "divorce_rate"]

    def moe(name, year):
        rec = grouped[name][year]
        return rec["marriage_rate_moe" if kind == "marriage" else "divorce_rate_moe"]

    if sort == "2021":
        names.sort(key=lambda n: (-(rate(n, 2021) or -1), n))
    elif sort == "2011":
        names.sort(key=lambda n: (-(rate(n, 2011) or -1), n))
    else:
        names = ["United States"] + sorted([n for n in names if n != "United States"])

    fig = go.Figure()
    y = list(reversed(names))
    for year, color in ((2011, MARRIAGE_2011), (2021, MARRIAGE_2021)):
        xs, symbols, hovers = [], [], []
        for name in y:
            r, m = rate(name, year), moe(name, year)
            xs.append(r)
            if name == "United States":
                sig = False
            else:
                sig = is_significant(r, m, us_rate(year), us_moe(year))
            symbols.append("circle" if sig else "x")
            hovers.append(
                f"{name}, {year}: {fmt_pct(r)} (+/- {fmt_moe(m)}) per 1,000 women aged 15 and over. "
                + ("Significantly different from the U.S. rate." if sig else "Not significantly different from the U.S. rate." if name != "United States" else "U.S. rate (does not include Puerto Rico).")
            )
        fig.add_trace(go.Scatter(
            x=xs, y=y, mode="markers", name=str(year),
            marker=dict(color=color, size=12, symbol=symbols, line=dict(width=1, color=color)),
            hovertext=hovers, hoverinfo="text", showlegend=False,
        ))
    for year, color in ((2011, MARRIAGE_2011), (2021, MARRIAGE_2021)):
        fig.add_trace(go.Scatter(
            x=[None], y=[None], mode="markers", name=str(year),
            marker=dict(size=11, color=color, symbol="square"),
            hoverinfo="skip",
        ))
    fig.update_layout(
        width=PAGE_WIDTH,
        height=max(960, 22 * len(names) + 300),
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(family="Arial, sans-serif", color="#222", size=12),
        legend=dict(orientation="v", y=1, x=1.02, title=dict(text="Year"), itemsizing="constant"),
        margin=dict(l=140, r=180, t=110, b=220),
        title=dict(
            text="<b>U.S. Marriage and Divorce Rates by State</b>",
            x=0.5, xanchor="center", y=0.99, yanchor="top",
            font=dict(size=22), pad=dict(t=10, b=8),
        ),
        xaxis=dict(title="Rate per 1,000 women aged 15 and over", range=[-0.5, 32], gridcolor="#E6E6E6", zeroline=False),
        yaxis=dict(automargin=True),
        annotations=[
            dict(
                x=1.02, y=0.70, xref="paper", yref="paper", xanchor="left", align="left",
                text="<b>Statistically significant<br>difference?</b><br>● Significant<br>✕ Not significant",
                showarrow=False, font=dict(size=12),
            ),
            dict(
                x=0, y=-0.09, xref="paper", yref="paper", xanchor="left", yanchor="top", align="left",
                text=wrap_html(
                    f"{MARRIAGE_US_EXCLUDES_PR}<br>{MARRIAGE_SOURCE}<br>"
                    "2021 American Community Survey 1-year estimates ranking tables:<br>"
                    "https://www.census.gov/programs-surveys/acs/data/data-tables-and-tools/ranking-tables.html",
                    width=92,
                ),
                showarrow=False, font=dict(size=11, color="#222"),
            ),
        ],
    )
    return fig

