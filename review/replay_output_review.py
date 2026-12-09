"""Replay the four layout corrections and two metadata fixes without API access.

Run from the repository root with a new output folder:
python review/replay_output_review.py --output-root toolkit_runs/output_review
Input CSVs are retained from the supplied Week 7 API run. Its original execution
status is not modified. Visual inspection and full-page accessibility remain
separate from this numerical replay.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INPUTS = ROOT / 'review/evidence/output_review/inputs'
PYTHON = ROOT / 'ACS_Examples_Builder/examples/python'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-root', type=Path, required=True)
    args = parser.parse_args()
    out = args.output_root.resolve()
    if out.exists() and any(out.iterdir()):
        parser.error('Use a new or empty output folder.')
    out.mkdir(parents=True, exist_ok=True)
    jobs = [
        ('bubble_chart', '01_bubble_scatter/bubble_chart.py', 'bubble_chart_data.csv',
         ['--input', str(INPUTS/'bubble_chart_data.csv'), '--states', 'Florida,Georgia,Texas,Virginia']),
        ('scatter_plot', '01_bubble_scatter/scatter_plot.py', 'scatter_plot_data.csv',
         ['--input', str(INPUTS/'scatter_plot_data.csv'), '--states', 'Florida,Georgia,Texas,Virginia']),
        ('nested_categories', '03_components/nested_categories.py', 'nested_categories_acs.csv',
         ['--input-file', str(INPUTS/'nested_categories_acs.csv'), '--states', 'Florida,Georgia']),
        ('stacked_area', '02_time_series/stacked_area.py', 'stacked_area_acs_data.csv',
         ['--input-file', str(INPUTS/'stacked_input.csv'), '--states', 'Florida,Georgia',
          '--years', '2021,2022,2023,2024']),
    ]
    # The retained result table uses state names in `state`; the input schema
    # requires NAME and state FIPS. Keep every source count/MOE unchanged.
    stacked = pd.read_csv(INPUTS/'stacked_area_acs_data.csv', dtype={'state_fips':str})
    converted = stacked.rename(columns={'state':'NAME', 'state_fips':'state'})
    converted.to_csv(out/'stacked_input.csv', index=False)
    records = []
    for name, script, csv_name, flags in jobs:
        flags = [str(out/'stacked_input.csv') if x == str(INPUTS/'stacked_input.csv') else x for x in flags]
        command = [sys.executable, str(PYTHON/script), '--source', 'csv', *flags, '--out', str(out/name)]
        process = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=120)
        (out/f'{name}.log').write_text(process.stdout + process.stderr)
        if process.returncode:
            raise RuntimeError(f'{name} failed; read {out/name}.log')
        expected = pd.read_csv(INPUTS/csv_name)
        actual = pd.read_csv(out/name/csv_name)
        columns = [c for c in expected.columns if c != 'source_url']
        # source_url changes to analyst-provided because this is a saved-data
        # replay. Compare every other original field, including all values.
        pd.testing.assert_frame_equal(expected[columns].reset_index(drop=True),
                                      actual[columns].reset_index(drop=True),
                                      check_dtype=False, check_exact=False, rtol=1e-12, atol=1e-8)
        metadata_ok = None
        if name in ['bubble_chart', 'scatter_plot']:
            metadata = json.loads((out/name/f'{name}_manifest.json').read_text())
            metadata_ok = metadata['api_used'] is False and metadata['live_census_api_execution'] == 'not requested (local input)'
            assert metadata_ok
        records.append({'job':name, 'input':str((INPUTS/csv_name).relative_to(ROOT)),
                        'input_sha256':sha(INPUTS/csv_name), 'source':script,
                        'source_sha256':sha(PYTHON/script), 'analytical_values_unchanged':True,
                        'local_execution_metadata_consistent':metadata_ok,
                        'output_hashes':{p.name:sha(p) for p in sorted((out/name).iterdir()) if p.is_file()}})
        print('PASS', name, 'retained values and input-mode metadata', flush=True)
    report = {'timestamp_utc':datetime.now(timezone.utc).isoformat(),
              'review_type':'AI-assisted saved-data correction and retest; no human approval implied',
              'parent_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
              'worktree_dirty':bool(subprocess.check_output(['git','status','--porcelain'],cwd=ROOT,text=True).strip()),
              'python':platform.python_version(), 'pandas':pd.__version__,
              'original_run_id':'validation_20261201_034300_389013_UTC',
              'original_execution_status':'generated_unreviewed (preserved)',
              'api_requests_made':False, 'jobs':records,
              'limitations':['No independent participant or human author review is claimed.',
                            'Full rendered-site accessibility, source audit and sponsor acceptance remain pending.',
                            'The replay does not replace historical outputs or publish new website assets.']}
    (out/'replay_verification.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__ == '__main__':
    main()
