# Combined Census guidance with executed ACS additions

Prepared for Maya R. Jackson, November 14, 2026; R delivery updated December 7, 2026. Status: proposed sponsor-review contribution; publication checks remain.

The ten assigned pages now display **28 original illustrations plus 12 ACS figures**. The original examples retain their varied datasets, dates and teaching purposes. ACS supplies a separate reproducible teaching workflow. All 28 original image files are active under their original filenames, and their bytes are unchanged.

## Start the review

Read Section 7 on each page: original examples first, additional ACS demonstration second, then how they work together. Section 7.2 includes actual figures, source/period/universe notes, interpretation, selected values, and links to readable HTML tables and CSV downloads. Keep the repository directory structure when reviewing or submitting it: an individual Markdown file cannot carry its image assets by itself.

- `review/PAGE_AND_ASSET_INDEX.md`: ten-page inventory and preview links.
- `review/previews/`: static HTML reading copies, with local assets resolved. These are reviewer previews, not a production Jekyll build.
- `review/baseline_originals/`: unchanged original Census Markdown pages.
- `review/proposed_before_combination/`: proposed guidance used in the combination.
- `review/diffs/`: exact original-to-current differences.
- `review/page_inventory.json`: page/figure/data mapping and original asset hashes.
- `assets/examples/`: integrated ACS PNG/SVG, data, tables and supplied per-job metadata.
- `review/evidence/ACS_Actual_Results/`: unchanged files extracted from the supplied results ZIP.
- `review/evidence/RUN_ALL_ACS_EXAMPLES_v03_executed.ipynb`: the supplied notebook with saved outputs. It has no execution counters; the results ZIP contains the completed-run record.
- `ACS_Examples_Builder/`: supplied Python workflow. Its additional Small Multiples job is retained as supporting material; this package edits only the ten assigned website pages.
- `ACS_Examples_Builder/examples/r/`: ten saved-CSV/data.frame R counterparts, a shared runner, and documented replay inputs. The [R guide](../ACS_Examples_Builder/examples/r/README.md) and [input provenance](../ACS_Examples_Builder/examples/r/data/provenance.json) identify the current implementation and sources.

## Historical supplied-run evidence and layout changes

The supplied run completed November 10, 2026 UTC. All eleven runner jobs, including the ten assigned examples, report `generated_unreviewed`. This execution status is preserved in the evidence. Integration review adds sixteen saved-data checks: income interval arithmetic and cross-page agreement, poverty ratios, chained dollar conversions, population partitions, boxplot summaries and histogram frequencies. All passed. The checks establish consistency of the supplied files; they do not constitute a fresh API retrieval or a full independent source audit.

Four ACS figures were rebuilt from the supplied CSVs to separate labels/legends and footers. The two stacked-area figures now share a 0–25 million scale. No values were changed. The unchanged run outputs remain in the evidence directory. `review/rebuild_reviewed_acs_layouts.py` reproduces these four layouts without API access. `review/ACS_LAYOUT_REVIEW.json` records the changes and the versions used.

The readable data tables add captions and explicit row/column header associations. Image alternatives and interpretation appear beside each figure. This improves the review package but does not establish Section 508 conformance.

## Current ten-page implementation evidence

The delivered R scope covers all ten assigned examples using saved CSV and R data.frame inputs. The nine-addition comparison suite passed 71 check groups, and Histogram passed its separate 19 groups. Both languages execute in these comparisons; all ten saved-data R jobs also completed through the shared runner. R API/Excel acquisition is not implemented.

At implementation commit `8eb3762d90b6d7b9a1a28ed9be79936c860759dc`, [fork run 47875861841](https://github.com/MJacksDON/data_viz_guidance/actions/runs/47875861841) and [sponsor PR run 47875883587](https://github.com/emolfino-census/data_viz_guidance/actions/runs/47875883587) passed all four validation jobs. The fork run tests the submitted head; the sponsor pull-request run tests its temporary merge checkout. These are computational and build results, not deployment or sponsor acceptance. For a later documentation commit, consult that commit's actual workflow result.

The original published Nested Categories result CSV omits raw B03002 child counts and DP03 counts. A separate, complete supplied export is now preserved as [nested_categories.csv](../ACS_Examples_Builder/examples/r/data/nested_categories.csv), with its source and transformations in the input provenance record. It supports the executed Python/R raw-count replay; the original published CSV and historical evidence have not been replaced. No MOE is asserted for the derived private/public overlap.

## Remaining work before publication

- Review the published pages with assistive technology and complete contrast, noncolor, text resize/reflow, reading-order and keyboard checks where applicable. Original illustrations also require review; their preservation is not a conformance endorsement.
- Review the complete Nested Categories replay inputs and their provenance against the website's figure, table, and downloadable results. Refresh those published assets together only after review; do not treat the older plotted-result CSV as the complete raw input.
- All ten assigned examples now have verified CSV/data.frame R counterparts. The [R guide](../ACS_Examples_Builder/examples/r/README.md) links sources, inputs, outputs, and executed Python/R evidence: 71 check groups for the nine additions plus 19 for Histogram. R API/Excel acquisition remains outside the delivered R scope; independent participant use, full accessibility evaluation, and sponsor acceptance remain separate.
- Keep the Jekyll build and selected-link checks passing for the actual submitted commit, then review rendered pages under the configured `/data_viz_guidance` base URL. A passing validation build does not publish the site; confirm sponsor merge and a separate successful deployment before claiming the new pages are live.
- Obtain sponsor review of the proposed guidance, source interpretation and publication choices.

## Retained original improvements

Original text and visuals are preserved alongside clearer selection, statistical and accessibility guidance. The world-population area illustration is identified as stacked; the original histogram’s demographic-analysis high/middle/low series are distinguished from ACS MOEs; insurance examples retain their separate dates; interval overlap is not treated as a universal significance test; and original min–max boxplot whiskers are distinguished from the ACS 1.5 × IQR convention. Do not merge values across these different sources or relabel a historical image as a new ACS output.

## Reproduce the integrated review

From this repository root, run:

```sh
python review/check_supplied_acs_data.py
python review/rebuild_reviewed_acs_layouts.py
```

These commands use the included real-data CSVs and require Python, pandas, NumPy and Matplotlib. They make no API requests. The supplied notebook and builder support a separate new retrieval using the analyst's own credentials. API keys must not be saved in source, notebooks, logs or manifests.
