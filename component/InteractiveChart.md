---
layout: default
title: Interactive Chart 
permalink: interactivechart.html
description: "Guidance for building interactive Census Bureau charts that are clear, accessible, and approved for release."
tags:
  - Informational
---

# Interactive Chart

## Purpose and Overview

Interactive data visualizations have become an essential way to deliver information to the public. They allow simplified designs and responsive layouts while highlighting essential information and reducing clutter. There are many considerations when creating a new interactive visualization. Review the "Guidelines and Best Practices for Interactive Data Visualizations" located here [interactive data visualizations guidelines (Jan 2023)](https://uscensus.sharepoint.com/:b:/r/sites/adcom/data-visualization-hub/Documents/Guidelines%20%26%20Best%20Practices/interactive%20data%20visualizations%20guidelines%20(Jan%202023).pdf?csf=1&web=1&e=TuqZfW) for more information. The following recommendations come from that document, and we refer readers to the original document for further examples and clarification.

## When This Guidance Applies

Apply this guidance whenever a chart, map, or dashboard lets users hover, click, filter, or make selections, such as Tableau dashboards and interactive web charts on census.gov.

In addition to the guidance provided in this section, relevant guidance can also be found in the Agency Logo, Axes, Colors, Grids, Legends, Source, Titles, Typography, Mobile Design, Section 508, and Showing Uncertainty sections.

## Essential Requirements

* Where applicable, interactive information products shall have the Census Bureau DMS and DRB numbers included on the data visualization the same way that a source statement would be included.
* Visualization creators must get approval for the visualization through the program area. This includes Division Chief or Assistant Division Chief, subject matter experts (SMEs), and statistical SMEs. For data from other agencies, agency approvals are needed, including their preferred referencing.
* When applicable, measures of uncertainty (such as margins of error or coefficients of variation) must be available through a pop-up or a link to another location, and the type of error term must be named.
* Every interactive chart must also offer a data table or link to the published tables, so users who cannot use the interactive features can still get the information.

## Recommended Practices

* Use the most recently released vintage of the data unless showing trends or a historical overview.
* Ensure the visualization works for mobile users. See the Mobile Design section.
* Ensure the maximum width matches the census.gov template and the expected user's device.
* Use a 1000-pixel width to fit on a normal visualization page with no horizontal scrollbar, or a 770-pixel width to fit on a blog post or an America Counts story. There is no restriction on height, but 600 pixels is recommended so users can see the entire visualization on a desktop or laptop without scrolling.
* Use fixed dashboard sizing instead of automatic sizing.
* To share the data behind the visualization, link to existing tables already released on data.census.gov or to the data on the Census program area site. Creators who still want a download option must submit examples of the downloaded tables for review to make sure the data and naming follow Census Bureau standards, best practices, and disclosure rules.
* Use short, clear titles with keywords that help search engines, because interactive visualizations are usually standalone products.
* Use plain language, define all acronyms, and avoid jargon and bureaucratic language.
* Hyperlink every full web address shown in the visualization.
* Tell users up front what they can hover over, click, or select.
* Make sure all buttons, navigation, and filters work, and can be reached with a keyboard.
* Complete a review of the user experience and usefulness of the visualization.

## Practices to Avoid

* Do not use automatic dashboard sizing, which can break the layout on different screens.
* Do not show margins of error without saying what they are, such as a 90 percent margin of error.
* Do not offer data downloads that have not been reviewed for Census Bureau standards and disclosure rules.
* Do not hide essential information, such as the source, notes, or error terms, only in hover pop-ups.
* Do not add interactive features that make the chart harder to use without adding information.

## Census Data Examples

***Example 1:*** Where Irish Eyes Are Smiling

[![Map titled Where Irish Eyes Are Smiling showing Irish ancestry as a percentage of each county's population, from 2019 to 2023 American Community Survey 5-year estimates. Counties are shaded in five green bands from less than 5.0 percent to 20.0 percent or more. Darker counties cluster in the Northeast, especially New England, and in parts of the upper Midwest and Mountain West. The U.S. percent is 9.4 percent, plus or minus 0.1 percent.](assets/InteractiveChart1.png)](https://public.tableau.com/views/IrishEyes/National?:embed=y&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)

This chart is a good example of the following:

* The user has a clear indicator at the top that other detailed geography can be displayed by making a selection and clicking a button.
* On hover, estimates and margins of error are displayed along with a link to the detailed data tables the visualization comes from. The data aren't downloadable directly from the visualization; they link to the previously released tables.
* This visualization displays previously released estimates, so the DRB and DMS numbers are not necessary, but a full link to the data source is provided.

This chart could be improved:

* The margin of error is shown for the U.S. total, but users must hover to see county margins of error, and the Map does not say they are 90 percent margins of error.

***Example 2:*** Health Insurance Coverage and Type by State

[![Interactive dashboard titled Health Insurance Coverage and Type by State comparing 2019 and 2023 for all ages in the United States. Paired bars show the percentage with each coverage type, such as any coverage at 90.8 percent in 2019 and 92.1 percent in 2023. A second panel shows percentage point differences, with asterisks marking statistically significant changes. Tabs at the top switch years and comparisons, and drop-down menus filter by state and age group.](assets/InteractiveChart2.png)](https://public.tableau.com/views/HealthInsuranceCoverageandTypebyState/TypebyAgeandStatebarsCO?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)

The bar charts in this example can show different age groups and geographies using the selections at the top of the visualization.

This chart is a good example of the following:

* The DMS and DRB numbers are clearly displayed in the notes.
* The notes explain that an asterisk marks statistically significant differences.
* A source statement at the bottom identifies the year and program the data come from.
* On hover, margins of error are displayed, and the notes button defines the term margin of error.

  
***Example 3:*** U.S. Marriage and Divorce Rates for Women by State

[![Introduction page of the U.S. Marriage and Divorce Rates for Women by State dashboard, with definitions, a worked example, and a bar chart comparing national marriage and divorce rates in 2011 and 2021.]({{ '/component/assets/InteractiveChart3.png' | relative_url }})](https://public.tableau.com/app/profile/us.census.bureau/viz/MarriageandDivorceRatesbyState2011and2021/IntroDASH)

This chart is a good example of the following:

* The starting page explains a lot up front, including notes saying that hovering provides more information.
* The error term is clearly defined as a margin of error.
* The DRB number is clearly displayed in the notes.
* The visualization uses interactivity well without making it harder for the user.


## Developer Implementation

The three examples above stay as the Census Bureau Tableau Public dashboards. The scripts below rebuild those same dashboards in Python, including every tab and control the live Tableau views have, except the Census logos, shamrocks, and branding bands, which are left out. Shared work is split into short themed modules in `examples/family_d/`: `acs_stats.py` for ACS margins of error and the 90 percent significance test, `interactive_styles.py` for colors and the HTML shell, `interactive_data.py` for the saved tables, `interactive_charts.py` for the figure builders, and `interactive_pages.py` for the three dashboards. View scripts still import `interactive_helpers.py`, which brings those modules together. Each view has its own short script. Census can leave this section out without changing the Tableau examples.

The Tableau workbooks themselves cannot be downloaded: Tableau Public reports that data access is turned off. The scripts use the published American Community Survey tables behind the dashboards, saved as CSVs in `examples/family_d/`. The default commands read those saved tables and do not need a Census Data API key. Leave any key out of the program, this page, and the saved tables.

From the repository root, after `pip install -r examples/requirements.txt`:

<pre style="white-space: pre-wrap; overflow: visible;"><code>python3 examples/family_d/make_irish_eyes_map.py
python3 examples/family_d/make_health_coverage_2019_2023.py
python3 examples/family_d/make_health_coverage_2022_2023.py
python3 examples/family_d/make_health_state_matrix_2019_2023.py
python3 examples/family_d/make_health_state_matrix_2022_2023.py
python3 examples/family_d/make_health_coverage_by_state_2023.py
python3 examples/family_d/make_marriage_intro.py
python3 examples/family_d/make_marriage_map.py
python3 examples/family_d/make_marriage_ranking.py</code></pre>

`make_irish_eyes_map.py`, `make_health_coverage_2019_2023.py`, and `make_marriage_intro.py` also write the three combined HTML dashboards used on this page, with keyboard-reachable tabs, menus, and buttons, at a fixed width of 1000 pixels. Each view script writes a static PNG of that view to `assets/family-d/`.

### Example 1: Where Irish Eyes Are Smiling

<a href="{{ '/examples/family_d/make_irish_eyes_map.py' | relative_url }}">Download the Python script</a>. It draws a county choropleth of Irish ancestry as a percentage of the population from the 2019–2023 American Community Survey 5-Year Estimates, Table DP02, variable DP02_0136. Puerto Rico counties and the Puerto Rico statewide total come from the matching DP02PR table. A Select a state menu covers the 50 states, the District of Columbia, and Puerto Rico. Choosing Texas, for example, zooms to that state's counties and shows the header "Texas Irish ancestry: 6.0% (+/- 0.1)". Hovering on a county shows the percent and the Irish population, each with its 90 percent margin of error, the state and U.S. Irish population, the U.S. percent, and a link to the county's ACS DP02 table. The page's noted weakness — that margins of error appeared only on hover and were not labeled 90 percent — is fixed: the chart, the footer, and the data table all say 90 percent margin of error.

The script saves [the interactive map]({{ '/assets/family-d/irish-eyes-ancestry.html' | relative_url }}) and [a static picture of the national view]({{ '/assets/family-d/irish-eyes-ancestry.png' | relative_url }}). The saved table is `examples/family_d/acs_dp02_irish_ancestry_2019_2023.csv`. The published table is [ACSDP5Y2023.DP02](https://data.census.gov/table/ACSDP5Y2023.DP02) on data.census.gov.

![Map titled Where Irish Eyes Are Smiling showing Irish ancestry as a percentage of each county's population, from 2019 to 2023 American Community Survey 5-year estimates. Counties are shaded in five green bands from less than 5.0 percent to 20.0 percent or more. The U.S. percent is 9.4 percent, plus or minus 0.1 percent, labeled as a 90 percent margin of error. Puerto Rico is shown in an inset.]({{ '/assets/family-d/irish-eyes-ancestry.png' | relative_url }})

{% include code-example.html file="irish_eyes_map.py" title="Show Python code for the Irish ancestry county map" %}

### Example 2: Health Insurance Coverage and Type by State

The health dashboard is built from five short scripts plus the shared modules. It includes every Tableau tab: Coverage 2019 and 2023, Coverage 2022 and 2023, the state change matrices for both year pairs, Coverage By State 2023, the Notes text, and the DRB and DMS disclosure line (CBDRB-FY24-POP001-0084, DMS P-7533841). Geography and Age menus, change-type filter buttons, and a Medicaid expansion Yes/No filter (KFF, as of January 2023) are on the matching tabs. Tooltips are written as sentences, such as "The change was statistically significant." The United States row on the ranked-bar view is light blue. Coverage types overlap and do not sum to 100 percent.

Percentage-point differences are computed from the unrounded count ratios and then rounded to one decimal place. An asterisk marks a change that is significant at 90 percent, using the Census Bureau ACS test. The 2019, 2022, and 2023 1-year estimates are treated as independent.

The combined dashboard is [the interactive chart]({{ '/assets/family-d/health-insurance-type.html' | relative_url }}). A static picture of the default 2019 and 2023 view is [here]({{ '/assets/family-d/health-coverage-2019-2023.png' | relative_url }}). The saved table is `examples/family_d/acs_s270_coverage_type_2019_2022_2023.csv`. The published tables are [S2701](https://data.census.gov/table/ACSST1Y2023.S2701), [S2703](https://data.census.gov/table/ACSST1Y2023.S2703), and [S2704](https://data.census.gov/table/ACSST1Y2023.S2704).

![Paired bar charts of health insurance coverage types for all ages in the United States, 2019 and 2023. Any coverage is 90.8 percent in 2019 and 92.1 percent in 2023. A second panel shows percentage-point differences, with an asterisk on statistically significant changes.]({{ '/assets/family-d/health-coverage-2019-2023.png' | relative_url }})

{% include code-example.html file="health_coverage_2019_2023.py" title="Show Python code for the 2019 and 2023 health insurance comparison" %}

### Example 3: U.S. Marriage and Divorce Rates for Women by State

Three short scripts rebuild the Introduction, Map, and Ranking Table tabs. The introduction has the definition, the worked formula 2,052,806 / 138,041,976 ≈ 0.0149 × 1,000 = 14.9, the 2021 national rates of 14.9 and 6.9, and the full "Why are the estimates only shown for women?" note, visible on the page rather than only on hover. The right side has the "Did you know?" line and U.S. bars for 2011 (teal) and 2021 (purple). There is no state dropdown on the introduction. The map is a 2021 state choropleth with Alaska, Hawaii, and Puerto Rico insets and a Marriage/Divorce toggle, colored significantly higher (orange), no difference (gray), or significantly lower (teal) versus the U.S. rate. The ranking table is a dot plot of every state, with a circle when the state's rate differs significantly from the U.S. rate and an X when it does not, plus Marriage/Divorce and sort options. The notes include CBDRB-FY23-0325 and that the U.S. rate does not include Puerto Rico.

The combined dashboard is [the interactive chart]({{ '/assets/family-d/marriage-divorce-rates.html' | relative_url }}). A static picture of the introduction is [here]({{ '/assets/family-d/marriage-intro.png' | relative_url }}). The saved table is `examples/family_d/acs_b12501_b12503_marriage_divorce_2011_2021.csv`. The published tables are [B12501](https://data.census.gov/table/ACSDT1Y2021.B12501) and [B12503](https://data.census.gov/table/ACSDT1Y2021.B12503).

![Introduction view of U.S. marriage and divorce rates for women, with the 2021 worked formula on the left, the why-women note in full, and paired bars for the United States in 2011 and 2021 on the right. The 2021 marriage rate is 14.9 and the divorce rate is 6.9.]({{ '/assets/family-d/marriage-intro.png' | relative_url }})

{% include code-example.html file="marriage_intro.py" title="Show Python code for the marriage and divorce introduction page" %}

## Common Errors and Misinterpretations

| Issue | Why It Matters | Recommended Correction |
|---|---|---|
| Error term not named | Users cannot tell what the uncertainty means. | Label it, such as "90 percent margin of error." |
| Key information only on hover | Mobile, keyboard, and screen reader users may miss it. | Show it in notes or a data table too. |
| Automatic sizing | The layout breaks or scrolls on some screens. | Use fixed sizing at 1000 or 770 pixels wide. |
| Missing DMS or DRB numbers on new estimates | The release cannot be traced to its approval. | Show them like a source statement. |
| Unreviewed data downloads | Data may break naming or disclosure rules. | Link to published tables, or submit downloads for review. |

## Publication Quality Checklist

<ul class="checklist-folds">
  <li>
    <details>
      <summary>The visualization fits the analytical question.</summary>
      <div class="checklist-fold-body">
        <p>This guidance applies when a chart, map, or dashboard lets users hover, click, filter, or make selections. Use the most recently released vintage of the data unless the chart shows trends or a historical overview.</p>
        <p><a href="#when-this-guidance-applies">Read the full section: When This Guidance Applies</a></p>
      </div>
    </details>
  </li>
  <li>
    <details>
      <summary>Relevant alternatives were considered.</summary>
      <div class="checklist-fold-body">
        <p>Interactive features belong in a chart only when they add information. Do not add features that make the chart harder to use, and do not use automatic dashboard sizing.</p>
        <p><a href="#practices-to-avoid">Read the full section: Practices to Avoid</a></p>
      </div>
    </details>
  </li>
  <li>
    <details>
      <summary>Data source, geography, reference period, and units are documented.</summary>
      <div class="checklist-fold-body">
        <p>Where applicable, show the Census Bureau DMS and DRB numbers on the visualization the same way as a source statement, and link every full web address shown in it. Data from other agencies uses that agency's preferred referencing. Source line guidance is on the site-wide <a href="source.html">Sources</a> page.</p>
        <p><a href="#essential-requirements">Read the full section: Essential Requirements</a></p>
      </div>
    </details>
  </li>
  <li>
    <details>
      <summary>Data transformations and aggregation are appropriate.</summary>
      <div class="checklist-fold-body">
        <p>To share the data behind the visualization, link to tables already released on data.census.gov or on the program area site. A download option needs review so the data and naming follow Census Bureau standards, best practices, and disclosure rules.</p>
        <p><a href="#recommended-practices">Read the full section: Recommended Practices</a></p>
      </div>
    </details>
  </li>
  <li>
    <details>
      <summary>Missing values and relevant uncertainty are addressed.</summary>
      <div class="checklist-fold-body">
        <p>When applicable, measures of uncertainty, such as margins of error or coefficients of variation, must be available through a pop-up or a link, and the type of error term must be named, such as a 90 percent margin of error. More on uncertainty is on the site-wide <a href="uncertainty.html">Visualizing Uncertainty</a> page.</p>
        <p><a href="#essential-requirements">Read the full section: Essential Requirements</a></p>
      </div>
    </details>
  </li>
  <li>
    <details>
      <summary>Existing accessibility, scaling, and axes guidance has been followed.</summary>
      <div class="checklist-fold-body">
        <p>All buttons, navigation, and filters must work and be reachable with a keyboard, and the visualization should work for mobile users. Use a fixed width of 1000 pixels for a visualization page or 770 pixels for a blog post or America Counts story. Full requirements are on the site-wide <a href="508.html">508 Compliance</a> and <a href="color.html">Color</a> pages, and axes guidance is on the site-wide <a href="axes.html">Axes</a> page.</p>
        <p><a href="#recommended-practices">Read the full section: Recommended Practices</a></p>
      </div>
    </details>
  </li>
  <li>
    <details>
      <summary>Chart-specific limitations and caveats are explained.</summary>
      <div class="checklist-fold-body">
        <p>Do not put the source, notes, or error terms only in hover pop-ups, and tell users up front what they can hover over, click, or select. Example 1 shows county margins of error only on hover, without saying they are 90 percent margins of error.</p>
        <p><a href="#practices-to-avoid">Read the full section: Practices to Avoid</a></p>
      </div>
    </details>
  </li>
  <li>
    <details>
      <summary>Code examples have been executed and verified.</summary>
      <div class="checklist-fold-body">
        <p>The Developer Implementation section gives shared themed modules and a short Python script for each view of the three Tableau dashboards, the saved tables those scripts use so they can run offline, and the commands that run them. The three combined HTML files have keyboard-reachable tabs and menus. The Tableau examples on the page stay in place, so this code can be left out without changing them.</p>
        <p><a href="#developer-implementation">Read the full section: Developer Implementation</a></p>
      </div>
    </details>
  </li>
  <li>
    <details>
      <summary>The visualization has undergone the appropriate review.</summary>
      <div class="checklist-fold-body">
        <p>Visualization creators must get approval through the program area, including the Division Chief or Assistant Division Chief, subject matter experts, and statistical subject matter experts. Data from other agencies also needs that agency's approval.</p>
        <p><a href="#essential-requirements">Read the full section: Essential Requirements</a></p>
      </div>
    </details>
  </li>
</ul>
 
## Related Pages
 
* [Mobile Design for Interactive Visualizations](mobiledesign.html): layout, touch targets, and scaling for interactive views on small screens.
* [Notes](note.html): do not hide essential caveats only in a hover popup.
* [Uncertainty](uncertainty.html): how to show margins of error in a way readers can still interpret.
* [Color](color.html): contrast for marks, highlights, and controls.
* [508 Compliance](508.html): keyboard access, text alternatives, and other accessibility requirements for interactive displays.
