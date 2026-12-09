# Review of generated ACS outputs

December 7, 2026. This follow-up corrects the generators behind the four layout findings in the supplied Week 7 run, `validation_20261201_034300_389013_UTC`. It starts from `a87d9490c0d0d13489ea6f266c4ae93102810ff9`. Original execution records retain `generated_unreviewed`.

## Completed correction and retest

| Finding | Correction | Retest evidence and boundary |
|---|---|---|
| Bubble population key circles overlap | Place a proportional size key in a separate panel; adapt key values for small-population selections | [Corrected figure](evidence/output_review/retest/bubble_chart/bubble_chart.png); geometry tests check separation and proportional areas |
| B03002 legend covers Florida bar | Move legend above the bars; retain hatching and directly label percentages | [Corrected figure](evidence/output_review/retest/nested_categories/nested_b03002.png); legend/title/footer geometry checked |
| Florida Stacked Area footer/legend collisions | Reserve footer space and move the legend above the plotting region | [Corrected figure](evidence/output_review/retest/stacked_area/stacked_area_florida.png); both states use a common 0–25 million scale for these inputs |
| Georgia Stacked Area footer/legend collisions | Apply the same layout and comparison scale | [Corrected figure](evidence/output_review/retest/stacked_area/stacked_area_georgia.png); legend/footer geometry checked |
| Bubble/Scatter API status contradicts input mode | New manifests describe the actual completed mode: API execution or local input | Four saved-data replays correctly record no API request; API-branch regression tests use a stubbed response, not a live Census call |

The four corrected images were inspected by the assistant for the recorded collisions. The seven regression tests include the two existing export tests and five new layout/metadata tests. Analytical values in all four replayed jobs match their retained Week 7 result tables, excluding only `source_url`, which correctly changes to `analyst-provided` for the Stacked Area CSV replay. See [replay verification](evidence/output_review/retest/replay_verification.json), [input provenance](evidence/output_review/inputs/provenance.json), and [tests](tests/test_generated_output_review.py).

This is AI-assisted correction and static output inspection. It does not record Maya's author approval, an independent person's review, a screen-reader session, or sponsor acceptance. Current published assets and the original evidence remain unchanged. The corrected generators and retained new outputs are proposed in the handoff branch; publication is separate.

## Reproduce this correction

From the complete repository root, in a Python environment with the documented chart dependencies:

```bash
python -m unittest discover -s review/tests -p "test_*.py"
python review/replay_output_review.py --output-root toolkit_runs/output_review
python review/verify_r_toolkit.py --output-root toolkit_runs/r_toolkit_output_review
```

The last command requires an actual `Rscript` executable. Use a new output directory for each replay. The full Python/R verifier covers nine examples; Histogram retains its separate verifier. Read the actual Actions results for the branch's current commit. Earlier passing runs describe their own commits.

The runner deliberately records `generated_unreviewed` once expected files exist. Neither rerunning it nor a passing arithmetic test changes the original review status. Keep a separate review record and identify the exact reviewed file hashes. Review decisions do not automatically update website figures, tables, or descriptions.

## Maya's author-review checklist

Complete these steps against the four linked corrections before recording author approval:

1. Read the source product/year, variables, geography, units, denominators, and MOE statements. Review the Line Graph's inflation-factor provenance separately; arithmetic multiplication alone does not verify those factors.
2. Inspect the linked figures at a readable size. Confirm that the key/legend/footer collisions are absent and that plotted categories agree with the retained CSV and HTML table. Confirm that county medians are described as county estimates where applicable.
3. Review the proposed pages in the actual site theme. Check meaningful alternatives, table header relationships, contrast, noncolor distinctions, enlargement/reflow, and keyboard behavior where controls exist. Record screen-reader results when performed. Standalone-image inspection does not complete this step.
4. Record reviewer, date, commit, artifact hash, expected/observed behavior, finding, correction, and retest. Mark unchecked items pending. Record an independent reviewer separately.
5. After sponsor approval, publish corresponding figures, tables, downloads, and descriptions together; verify the accepted commit and rendered site. Preserve this run's original execution records.

## Review record awaiting human completion

| Review area | Current evidence | Human decision / reviewer / date |
|---|---|---|
| Four specific layout findings | AI-assisted correction, geometry tests, replay and static inspection complete | Pending |
| Bubble/Scatter execution wording | Generator fix and local/stubbed-API metadata tests complete | Pending |
| ACS source definitions and income conversion factors | Existing provenance and arithmetic evidence retained | Pending |
| Full rendered-page accessibility | No completed full-site or assistive-technology evaluation recorded | Pending |
| Independent maintainer reproduction and task session | No participant outcome recorded | Pending |
| Sponsor acceptance and publication | PR #17 is a proposal until the sponsor records its decision | Pending |

Suggested report wording: “The original execution record retains `generated_unreviewed`. Subsequent numerical review passed 24 checks. A December 7 AI-assisted follow-up corrected and retested four generator layout findings and stale Bubble/Scatter metadata, preserving the analytical values. Human source review, full rendered accessibility evaluation, independent user outcomes, and sponsor acceptance remain pending.”
