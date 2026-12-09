---
layout: default
title: Boxplot
permalink: boxplot.html
tags: [Distribution, Comparison]
description: "Guidance for accessible boxplots that compare distributions, including reproducible ACS county-income examples."
---

# Boxplot

Also known as: **box-and-whisker plot**.

## Applying this guidance

Apply the [Census Bureau Statistical Quality Standards](https://www2.census.gov/about/policies/quality/quality-standards.pdf), revised September 29, 2026, within their stated scope. The chart-selection advice and implementation checks on this page explain practical design choices; they do not create additional agency mandates. Treat **Essential** items as the core design conditions for this chart, and confirm formal applicability through the program's review process.

Coordinate this page with [Titles and Subtitles]({{ '/title.html' | relative_url }}), [Legends]({{ '/legend.html' | relative_url }}), [Sources]({{ '/source.html' | relative_url }}), and [Visualizing Uncertainty]({{ '/uncertainty.html' | relative_url }}). Keep detailed component guidance in those shared pages rather than duplicating it here.

## 1. Purpose and Overview
A boxplot summarizes a numeric distribution using the first quartile (Q1), median, third quartile (Q3), whiskers, and optionally outlying observations. It supports comparisons of center, spread, skewness, and potential outliers **among groups**. It does not show the full distribution or a density estimate.

## 2. When to Use
### Essential
- Identify the **unit of observation** (for example, counties, *not* households).
- Define Q1, median, Q3, whiskers, and treatment of points beyond the whiskers in the chart note.
- Provide group counts and units, including whether plotted statistics are survey estimates.
- Use common numeric scales when comparing grouped boxplots.

### Avoid
- Do not silently omit outliers, or imply that whisker endpoints always represent minima and maxima.
- Do not describe the distribution of **county median household-income estimates** as the distribution of income across households.
- Do not interpret differences between survey-based boxplots as statistically significant without an appropriate uncertainty method.

## 3. When to Use an Alternative
### Recommended
- Use a histogram or density plot when the full shape or multiple modes matter.
- Use a dot plot for very small groups or when individual observations must be visible.

### Not Recommended
- Avoid boxplots for groups with too few valid observations to interpret quartiles reliably.
- Avoid boxplots when a simple comparison of individual point estimates is the actual analytical question.

## 4. Choosing Between Alternatives
| Question | Preferred display | Reason |
|---|---|---|
| Compare group medians and spreads | Boxplot | Compact summary across groups |
| Identify distribution peaks | Histogram or density plot | Boxplots conceal modes |
| See each observation | Dot/strip plot | Preserves individual values |
| Compare changing values over time | Line graph | Reveals time ordering |

## 5. Data Requirements and Statistical Considerations
- Inputs: one valid quantitative value per observation and one grouping variable.
- Standard demonstration: **2020–2024 ACS 5-Year Detailed Table B19013**, county-level `B19013_001E` median household income and published 90% MOE `B19013_001M`; dollar values are in 2024 inflation-adjusted dollars.
- All valid counties count equally in this **distribution of county estimates**; it is neither household-weighted nor a distribution of individual incomes.
- Exclude invalid or missing estimates explicitly and report the number excluded; preserve corresponding MOEs in the downloadable data table. MOEs of individual county estimates are **not** confidence intervals for calculated boxplot quartiles.
- Quartile conventions can differ between tools. The reproducible example specifies linear-interpolation quartiles (NumPy percentile/R quantile type 7) and the **1.5 × IQR** whisker rule: whiskers end at the most extreme observed values within Q1 − 1.5×IQR and Q3 + 1.5×IQR. Observations beyond them appear as separate points.
- A boxplot's points beyond the whiskers are flags, not evidence of erroneous data; do not remove them automatically.

## 6. Visualization-Specific Considerations and Accessibility
- Label each group and axis; explain outlier points and the whisker rule immediately below the figure.
- Use a shared income axis; do not encode group differences using color alone. Preserve labels in grayscale.
- Provide meaningful alternative text describing groups and structure, plus a keyboard-accessible HTML data table with the county values and summary statistics.
- Review text contrast, resizing at 200%, and screen-reader interpretation of the published page. Generated assets **do not automatically establish Section 508 compliance**.

### Choosing a whisker convention

A minimum-to-maximum boxplot and a 1.5 × IQR boxplot are different valid summaries. Name the convention for every example. The box spans Q1 to Q3 and the median is drawn at its actual value; the median need not be geometrically centered inside the box. Draw whiskers along the value axis in either a horizontal or vertical layout. For the original minimum-to-maximum convention, label the extremes; for the reproducible IQR convention, distinguish whiskers from separately plotted outliers.

Compare groups with equivalent measures, universes, units, and reference periods. A bar chart can compare a few named values, but it does not replace a boxplot's distribution summary merely because the numerical differences are large.

### Design comparison

Use these comparisons to connect each design choice with its effect on interpretation.

| Problematic approach | Why it matters | Preferred approach |
|---|---|---|
| Whiskers are unlabeled or described as a confidence interval | Readers cannot distinguish range, IQR-based limits, and sampling uncertainty | Name the quartile method and whisker rule in the figure note |
| Extreme county estimates are automatically deleted | The distribution is altered without a substantive reason | Display outlying points; investigate them and document any justified exclusions |
| Median of county medians is called state median household income | A summary across counties is confused with the source's household-level state statistic | Label the county-level summary explicitly; retrieve the state statistic separately if needed |

### Checking the published example

Test the chart at its intended display size and with enlarged text. Follow the reading sequence from title to explanation, figure, table, and source. Check that labels and meaningful marks remain distinguishable without color and that any controls can be operated by keyboard with visible focus. Read the explanation and table with a screen reader to confirm that they convey the same measures, units, missing-data conditions, and important relationships as the chart.

Use [automated and manual accessibility testing](https://www.section508.gov/test/testing-overview/) together. A downloadable CSV supplies values but does not replace the chart's explanatory narrative; see [USWDS visualization guidance](https://designsystem.digital.gov/components/data-visualizations/). Record the page/version, tool or assistive technology, result, and corrective action. Apply the sponsor's agreed accessibility baseline rather than treating a palette simulation as a conformance test.

## 7. Original Examples and Additional ACS Demonstration

### 7.1 Original examples and their teaching purpose

The following examples are retained from the Census guidance. Their datasets, periods, universes and design lessons remain distinct. Some illustrate limitations or less-preferred choices; inclusion does not certify every design or its accessibility.

***Example:*** Range of Median Household Income at the County-Level by Region: 2012.

![Regional distributions of county median household-income estimates for 2012; the source note defines whiskers as minimum and maximum.]({{ '/visualization_type/assets/Boxandwhisker1.png' | relative_url }})

This graph is a good example of the following:
* The notes clearly define the whisker and box definitions of each box plot and because it was defined as minimum and maximum for the whiskers, no discussion of outliers and their omission is needed.

**Interpretation note:** The original uses minimum-to-maximum whiskers. The proposed ACS example uses the stated 1.5 × IQR rule with separate outliers. Both can be valid, but the definition must accompany the figure; neither whisker convention is automatically a confidence interval.

### 7.2 Additional ACS demonstration

**2020–2024 ACS county median household-income estimates.** B19013: compare equally weighted county estimates by state using an explicit quartile and whisker convention.

**What this adds:** Adds computation checks and separates a distribution of county medians from household-level income distributions.

**Run evidence:** The supplied November 10, 2026 run generated this example. Saved-data arithmetic and chart layout were reviewed for this package; published-page accessibility testing remains outstanding.

![Boxplots summarize county median household-income estimates in Florida, Georgia, Texas and Virginia. Boxes show quartiles; whiskers use the 1.5 times IQR rule and circles identify counties beyond the whiskers. These are county medians, not household incomes.]({{ '/assets/examples/boxplot/boxplot_acs.png' | relative_url }})

**Source and interpretation:** U.S. Census Bureau, 2020–2024 ACS 5-Year Estimates, Detailed Table B19013, county median household-income estimates in 2024 dollars. Counties and county equivalents each receive equal weight. The supplied run completed November 10, 2026 (UTC).

The export includes 613 valid county or county-equivalent estimates with no excluded income estimates. Quartiles use linear interpolation (type 7); whiskers end at observed values within 1.5 × IQR fences. County MOEs are retained in the CSV and are not confidence limits for the plotted quartiles. Virginia includes independent cities as county equivalents.

**Selected values** (rounded for display; CSV retains exported precision):

| State | Counties/equivalents | Q1 ($) | Median ($) | Q3 ($) | Outlier count |
|---|---|---|---|---|---|
| Florida | 67 | 58,097 | 67,500 | 78,466.50 | 1 |
| Georgia | 159 | 51,131 | 58,239 | 72,111.50 | 4 |
| Texas | 254 | 57,740.25 | 65,034.50 | 72,417 | 15 |
| Virginia | 133 | 57,045 | 68,724 | 87,407 | 5 |

[Read the data tables]({{ '/assets/examples/boxplot/reviewed_data_table.html' | relative_url }}) · [Download boxplot_summary.csv]({{ '/assets/examples/boxplot/boxplot_summary.csv' | relative_url }}) · [Download boxplot_county_data.csv]({{ '/assets/examples/boxplot/boxplot_county_data.csv' | relative_url }})

Implementation: [Python source]({{ '/ACS_Examples_Builder/examples/python/04_distributions/boxplot.py' | relative_url }}). The original illustrations above and the ACS output have separate asset paths and source statements.

### 7.3 How the examples work together

Use the original illustrations to discuss design choices and their source-specific limitations. Use the ACS addition to demonstrate a documented data-to-chart workflow. Do not combine values across examples, imply that they use one dataset, or relabel a historical image as a new ACS output.

## 8. Developer Implementation

The following contract defines the intended behavior of the linked examples. Confirm the files, commands, dependencies, and generated results against the repository before publication.

### 8.1 Data Preparation

**Inputs:** 2020–2024 ACS 5-Year B19013 county median household-income estimates and published county MOEs, grouped by state, with geographic identifiers and annotations.

Give each valid county equal weight. Retain source MOEs separately from the computed distribution summaries. Use type-7 linear-interpolation quartiles in both languages and 1.5 × IQR whiskers ending at observed values inside the fences. Include valid and excluded county counts for each state.

### 8.2 Python

Use the [supplied Python implementation]({{ '/ACS_Examples_Builder/examples/python/04_distributions/boxplot.py' | relative_url }}) and the [ACS example runner]({{ '/ACS_Examples_Builder/build_acs_examples.py' | relative_url }}). The runner maps this page to job `boxplot`. Its dependencies are listed in [requirements.txt]({{ '/ACS_Examples_Builder/requirements.txt' | relative_url }}). Confirm supported input options in the implementation and its accompanying README.

The [executed notebook]({{ '/review/evidence/RUN_ALL_ACS_EXAMPLES_v03_executed.ipynb' | relative_url }}) contains saved outputs from the supplied ACS run. The [run status CSV]({{ '/review/evidence/ACS_Actual_Results/execution_status.csv' | relative_url }}) records generated results. The notebook produces the ACS additions; it does not recreate the historical Census illustrations.

#### Run this example

From the repository root, install the [shared dependencies]({{ '/ACS_Examples_Builder/requirements.txt' | relative_url }}), then run this page's API job with your own activated `CENSUS_API_KEY` supplied through your environment:

```bash
python -m pip install -r ACS_Examples_Builder/requirements.txt
python ACS_Examples_Builder/build_acs_examples.py --only boxplot --output-root ./toolkit_runs/boxplot
```

Inspect `toolkit_runs/boxplot/outputs/boxplot/` and `execution_status.csv`. Compare the generated data with the checks in Section 8.5 before publishing. Use a new output directory for each run. The [toolkit reproduction guide]({{ '/toolkit-reproduction.html' | relative_url }}) identifies the expected filenames, saved-data checks, and file-input alternatives. New generation does not establish accessibility conformance or sponsor acceptance.

### 8.3 R

The [R Boxplot implementation]({{ '/ACS_Examples_Builder/examples/r/04_distributions/boxplot.R' | relative_url }}) runs independently of Python on the same saved Census inputs and analytical definitions. It writes matching output filenames in its selected folder: PNG/SVG figures, CSV data, an HTML table, a draft description, and a manifest. Keep the complete repository, including the shared R helpers.

From the repository root, with R installed:

```bash
Rscript ACS_Examples_Builder/examples/r/04_distributions/boxplot.R --source csv --input-file assets/examples/boxplot/boxplot_county_data.csv --states Florida Georgia Texas Virginia --output-dir toolkit_runs/r_boxplot
```

Use the [ten-page R guide]({{ '/toolkit-r.html' | relative_url }}) for dependencies, input schemas, data.frame examples, and the all-example runner. Inspect the [saved R figure]({{ '/assets/examples/boxplot/r/boxplot_acs.png' | relative_url }}), [R data table]({{ '/assets/examples/boxplot/r/boxplot_data_table.html' | relative_url }}), and [R CSV]({{ '/assets/examples/boxplot/r/boxplot_summary.csv' | relative_url }}). These are additional R results; the existing Python illustrations remain available.

`review/verify_r_toolkit.py` executes Python and R, compares CSV values and shared manifest fields, and checks the R HTML values and invalid-input behavior. The recorded local run passed 71 check groups across these nine examples; Histogram has a separate 19-group verifier. Read the actual `toolkit-r-parity` Actions result for the checked-out commit. Figure styling and runtime metadata may differ.

R supports saved CSV and R data.frame inputs. R API/Excel acquisition is not implemented. Fresh retrieval, independent user reproduction, full Section 508 evaluation, and sponsor acceptance remain separate activities.

### 8.4 Reproducibility and Adaptation

A personal Census API key is required for data queries under the [current Census API guidance](https://www.census.gov/data/developers/guidance/api-user-guide.Query_Limits.html). Read `CENSUS_API_KEY` from the analyst's environment. Do not include keys in source control, saved notebooks, request logs, error messages, or execution manifests; redact the `key` query parameter wherever a request URL is recorded. No shared developer credential or private file path should be required.

For each run, save the validated data, chart PNG/SVG, a semantic HTML table, descriptive-text draft, and a nonsecret manifest in the selected output folder. Include source table/variables, full reference period, geography, units, transformations, exclusions, dependency versions, and retrieval time. Pin or record versions actually tested. For identical inputs, R and Python should reproduce the same analytical values within an explicitly documented tolerance; visual styling need not be pixel-identical.

When changing years or geographies, recheck product coverage, definitions, annotations, and comparability. A successful run does not establish statistical significance or accessibility conformance.

### 8.5 Output Verification

| Check | Expected evidence |
|---|---|
| Summary ordering | Lower whisker ≤ Q1 ≤ median ≤ Q3 ≤ upper whisker for each nonempty group |
| Whiskers and points | Whiskers are actual included values within the IQR fences, not the fences themselves; every point beyond the fences is accounted for |
| Language agreement | Q1, median, Q3, whiskers, and outlier membership match across Python/R within the stated precision; county MOEs are not quartile confidence intervals |

**Source-statement pattern for this example:** U.S. Census Bureau, American Community Survey, 2020–2024 ACS 5-Year Estimates, Detailed Table B19013. Boxplots summarize equally weighted county median household-income estimates in 2024 dollars; they do not show household income distributions. Add the specific source or reproducible request link and actual retrieval date; omit the API key. Identify derived calculations separately from published estimates.

## 9. Common Errors and Misinterpretations
| Error | Better practice |
|---|---|
| Calling every extreme point an error | Explain the outlier rule; investigate context before exclusion |
| Assuming whiskers are minimum/maximum | State the exact convention |
| Interpreting county income medians as household income data | Identify the county as the observation unit |
| Ignoring ACS sampling error | Retain county MOEs; do not treat a boxplot as an uncertainty interval |
| Changing scales across panels | Use a consistent axis for comparison |

## 10. Publication Quality Checklist
- [ ] Source, year, geographic universe, units, and observation level appear on the page.
- [ ] Quartile/whisker/outlier conventions are stated and match the code.
- [ ] Valid and excluded county counts are recorded; county MOEs remain available.
- [ ] The actual generated ACS image and HTML data table are included and match the source CSV.
- [ ] Code runs with an analyst's credentials, parameters, and output directory.
- [ ] Keyboard, text alternative, grayscale/noncolor, contrast, and screen-reader checks are documented.

## Related Pages and References
Related: [Histogram]({{ '/histogram.html' | relative_url }}), [Scatter Plot]({{ '/scatterplot.html' | relative_url }}), [Visualizing Uncertainty]({{ '/uncertainty.html' | relative_url }}).

Sources: [Census Bureau ACS 5-Year dataset](https://www.census.gov/data/developers/data-sets/acs-5year.html); [ACS B19013 API variable](https://api.census.gov/data/2024/acs/acs5/variables/B19013_001E.html).

### Standards and Review References

The original Census page and its example assets are preserved in this package; see the review record for the exact baseline and changes.

Use the [September 29, 2026 consolidated Census Statistical Quality Standards](https://www2.census.gov/about/policies/quality/quality-standards.pdf), especially E1-6 (replication documentation), E2-2.3 (visualization requirements), and E3-2.4 (visualization review). Retain review findings and corrections separately from the design checklist.

- [Census API query requirements](https://www.census.gov/data/developers/guidance/api-user-guide.Query_Limits.html).
- [Section 508 testing methods](https://www.section508.gov/test/testing-overview/).
- [USWDS data visualization guidance](https://designsystem.digital.gov/components/data-visualizations/).
