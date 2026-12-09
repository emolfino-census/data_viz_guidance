# Sponsor pull request #17

[Open PR #17](https://github.com/emolfino-census/data_viz_guidance/pull/17)

Base: `emolfino-census/data_viz_guidance:main`. Head: `MJacksDON/data_viz_guidance:maya-week8-final-handoff`.

The PR is already submitted. Use the existing PR for review; do not create another PR for these branch updates.

## Current description

## Contribution

This contribution helps analysts and developers move from the Census Data Visualization Guidance website to a reproducible ACS example: choose a chart, follow the guidance, run the matching code, and check the result.

It connects the ten assigned guidance pages with Python and R examples, supporting data and tables, execution instructions, and validation records. Original illustrations and saved website figures remain available; generator corrections and their outputs are documented separately.

## Start the review

1. [Census visualization guidance website](https://emolfino-census.github.io/data_viz_guidance/) — current sponsor baseline.
2. [Toolkit delivery and review package](https://github.com/MJacksDON/data_viz_guidance/blob/maya-week8-final-handoff/review/DELIVERY_PACKAGE.md) — proposed guidance, source/data download, code, evidence, and continuation roadmap.
3. [Guided demonstration instructions](https://github.com/MJacksDON/data_viz_guidance/blob/maya-week8-final-handoff/review/demo/README.md) — prepared walkthrough and optional live Histogram rerun.
4. [Open the guided notebook in Colab](https://colab.research.google.com/github/MJacksDON/data_viz_guidance/blob/3e94cba04a17f1433588cfff838709224d3ad352/review/demo/Census_Polished_Demo.ipynb).

## Validation and versions

- Historical correction/implementation evidence: `38ba6f544876217705d201ee3f8a0e5d28c74bd4`, linked from the delivery index.
- Guided-demo analytical code/data: `f1bebfbee484bf35100a82a25cb0ebbffe5e5f2e`.
- Guided notebook wrapper: `3e94cba04a17f1433588cfff838709224d3ad352`; [validation run 48078361032](https://github.com/MJacksDON/data_viz_guidance/actions/runs/48078361032) completed successfully for that commit.
- Recorded comparisons include 19 Histogram check groups and 71 groups for the other nine examples. These are technical checks, not participant counts.
- Later documentation changes have their own [branch checks](https://github.com/MJacksDON/data_viz_guidance/actions?query=branch%3Amaya-week8-final-handoff); older passes do not validate a later commit.

The Histogram uses 2020–2024 ACS 5-Year B19013 county estimates. The Uncertainty example uses separate 2024 ACS 1-Year state estimates and published 90% margins of error. The demo keeps these products and geographies distinct.

## Review boundaries and requested feedback

R reproduces saved CSV/data.frame inputs; R API/Excel acquisition is outside this implementation. The prepared viewer is a presentation aid, and the optional notebook rerun is separate from deployed website functionality.

Human source/method review, rendered-page accessibility evaluation, an unfamiliar-user task session, and sponsor acceptance/publication remain separate activities. Automated checks do not establish Section 508 conformance or independent user success.

Please review the reproduction instructions, proposed page changes, correction evidence, and next-cohort priorities. The narrated presentation and cumulative academic report are companion materials shared separately with authorized course and sponsor recipients; they are not bundled as public recordings in this repository.

Earlier guidance and readiness contributions were merged through PRs #11 and #15. This PR requests review of the current proposed additions; it does not claim they are already published.
