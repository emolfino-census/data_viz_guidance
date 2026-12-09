"""Execute Python and R against identical inputs and compare Histogram contracts.

Requires Rscript on PATH (or --rscript). Uses saved data, never the Census API.
Writes a reproducible report and all eight outputs for both languages per run.
"""
from __future__ import annotations

import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys
from datetime import datetime, timezone

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PYTHON = ROOT / "ACS_Examples_Builder/examples/python/04_distributions/histogram.py"
R = ROOT / "ACS_Examples_Builder/examples/r/04_distributions/histogram.R"
INPUT = ROOT / "assets/examples/histogram/histogram_county_data.csv"
STATES = ["Florida", "Georgia", "Virginia"]
FILES = ["histogram_acs.png", "histogram_acs.svg", "histogram_county_data.csv",
         "histogram_bins.csv", "histogram_summary.csv", "histogram_alt_text_draft.txt",
         "histogram_data_table.html", "histogram_manifest.json"]


class Tables(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tables, self.rows, self.row, self.cell = [], None, None, None
        self.scoped_headers = 0

    def handle_starttag(self, tag, attrs):
        if tag == "table": self.rows = []
        elif tag == "tr" and self.rows is not None: self.row = []
        elif tag in {"td", "th"} and self.row is not None:
            self.cell = ""
            if tag == "th" and dict(attrs).get("scope") in {"row", "col"}:
                self.scoped_headers += 1

    def handle_data(self, data):
        if self.cell is not None: self.cell += data

    def handle_endtag(self, tag):
        if tag in {"td", "th"} and self.cell is not None:
            self.row.append(self.cell)
            self.cell = None
        elif tag == "tr" and self.row is not None:
            self.rows.append(self.row)
            self.row = None
        elif tag == "table" and self.rows is not None:
            self.tables.append(self.rows)
            self.rows = None


def frame(path):
    return pd.read_csv(path, dtype={"state": str, "county": str, "GEOID": str})


def compare_frames(a, b):
    pd.testing.assert_frame_equal(a, b, check_dtype=False, check_exact=True)


def execute(rscript, language, source, states, width, output, year=2024):
    command = ([sys.executable, str(PYTHON)] if language == "python" else [rscript, str(R)])
    command += ["--source", "csv", "--input-file", str(source), "--states", *states,
                "--year", str(year), "--bin-width", str(width), "--output-dir", str(output)]
    return subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=120)


def check_outputs(python_out, r_out, states):
    for directory in [python_out, r_out]:
        for name in FILES:
            assert (directory / name).is_file() and (directory / name).stat().st_size > 0, name
        assert (directory / "histogram_acs.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
        assert "<svg" in (directory / "histogram_acs.svg").read_text()
    for name in ["histogram_county_data.csv", "histogram_bins.csv", "histogram_summary.csv"]:
        compare_frames(frame(python_out / name), frame(r_out / name))
    county = frame(r_out / "histogram_county_data.csv")
    bins = frame(r_out / "histogram_bins.csv")
    summary = frame(r_out / "histogram_summary.csv")
    for state in states:
        group = bins[bins.state == state]
        edges = np.r_[group.bin_lower_inclusive, group.bin_upper_exclusive_except_last.iloc[-1]]
        values = county.loc[(county.state_name == state) & county.valid_income, "median_income"]
        np.testing.assert_array_equal(np.histogram(values, bins=edges)[0], group.county_count)
        assert group.county_count.sum() == summary.set_index("state").loc[state, "valid_counties"]
    pm = json.loads((python_out / "histogram_manifest.json").read_text())
    rm = json.loads((r_out / "histogram_manifest.json").read_text())
    common = ["visualization", "input_mode", "source_metadata", "dataset_year", "states",
              "observation_unit", "metric", "county_rows", "valid_county_rows", "excluded_count",
              "api_key_saved", "manual_section_508_verification", "bin_width_usd",
              "bin_count_reconciled", "common_bins_all_states", "last_bin_right_endpoint_included"]
    assert {k: pm[k] for k in common} == {k: rm[k] for k in common}
    parser = Tables()
    parser.feed((r_out / "histogram_data_table.html").read_text())
    assert len(parser.tables) == 3 and parser.scoped_headers > len(county)
    for table, expected in zip(parser.tables, [summary, bins, county[["NAME", "state_name", "GEOID",
                         "median_income", "moe_90", "valid_income", "valid_moe"]]]):
        assert table[0] == list(expected.columns)
        assert len(table) - 1 == len(expected)
        # Validate every HTML data cell against the generated CSV; labels and IDs
        # remain text, numerical/boolean cells retain their analytical meaning.
        for row, (_, record) in zip(table[1:], expected.iterrows()):
            for actual, value in zip(row, record):
                if pd.isna(value): assert actual == "NaN"
                elif isinstance(value, (bool, np.bool_)): assert actual.lower() == str(value).lower()
                elif isinstance(value, (float, int, np.number)): assert float(actual) == value
                else: assert actual == str(value)
    return rm


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-root", required=True, help="New or empty folder for outputs/report")
    parser.add_argument("--rscript", default=shutil.which("Rscript"))
    args = parser.parse_args()
    if not args.rscript: parser.error("Rscript is required; no R verification was performed.")
    out = Path(args.output_root).resolve()
    out.mkdir(parents=True, exist_ok=True)
    if any(out.iterdir()): parser.error("Output folder must be empty; choose a new directory.")
    checks = {}
    runtime = None
    try:
        for width in [5000, 10000, 20000]:
            dirs = {lang: out / f"bins_{width}" / lang for lang in ["python", "r"]}
            for lang, directory in dirs.items():
                result = execute(args.rscript, lang, INPUT, STATES, width, directory)
                if result.returncode: raise AssertionError(f"{lang} width {width}: {result.stdout}\n{result.stderr}")
            rm = check_outputs(dirs["python"], dirs["r"], STATES)
            runtime = rm["r"]
            assert frame(dirs["r"] / "histogram_summary.csv").set_index("state").valid_counties.to_dict() == {
                "Florida": 67, "Georgia": 159, "Virginia": 133}
            assert rm["valid_county_rows"] == 359 and rm["excluded_count"] == 0
            checks[f"saved_counties_width_{width}_all_outputs_and_parity"] = True

        fixtures = out / "fixtures"
        fixtures.mkdir()
        # Tidy schema, leading-zero GEOIDs, invalid estimates and MOEs, and HTML
        # escaping are tested independently of the saved, all-valid county data.
        data = pd.DataFrame({
            "NAME": ['County <one> & "two"', "B", "C", "D", "E", "F", "G", "H"],
            "state_name": ["Florida"] * 8,
            "GEOID": [f"01{i:03d}" for i in range(1, 9)],
            "median_income": [10000, 20000, 30000, 40000, 50000, -666666666, 0, np.nan],
            "moe_90": [1, 0, -1, np.nan, 5, 6, 7, 8], "year": [2024] * 8})
        tidy = fixtures / "tidy.csv"
        data.to_csv(tidy, index=False)
        dirs = {lang: out / "tidy_invalid_values" / lang for lang in ["python", "r"]}
        for lang, directory in dirs.items():
            result = execute(args.rscript, lang, tidy, ["Florida"], 10000, directory)
            if result.returncode: raise AssertionError(f"{lang} tidy input: {result.stderr}")
        check_outputs(dirs["python"], dirs["r"], ["Florida"])
        html = (dirs["r"] / "histogram_data_table.html").read_text()
        assert "County &lt;one&gt; &amp; &quot;two&quot;" in html and '<one>' not in html
        checks["tidy_schema_sentinels_missing_values_moe_flags_identifiers_html"] = True

        raw = data.rename(columns={"median_income": "B19013_001E", "moe_90": "B19013_001M"}).drop(columns="GEOID")
        raw["state"] = "01"
        raw["county"] = [f"{i:03d}" for i in range(1, 9)]
        raw_file = fixtures / "raw_acs.csv"
        raw.to_csv(raw_file, index=False)
        dirs = {lang: out / "raw_acs_schema" / lang for lang in ["python", "r"]}
        for lang, directory in dirs.items():
            result = execute(args.rscript, lang, raw_file, ["Florida"], 12500, directory)
            if result.returncode: raise AssertionError(f"{lang} raw input: {result.stderr}")
        check_outputs(dirs["python"], dirs["r"], ["Florida"])
        checks["raw_acs_schema_and_nondefault_bin_width"] = True

        # Exact numerical boundaries and their immediately adjacent floating-point
        # neighbours: no R histogram fuzz or right-closed default may change bins.
        edges = np.array([10000., 20000., 30000., 40000.])
        values = np.array([10000., np.nextafter(20000., -np.inf), 20000.,
                           np.nextafter(20000., np.inf), 30000., np.nextafter(40000., -np.inf), 40000.])
        expression = (f"source({json.dumps(str(R))}); "
                      f"cat(count_bins(c({','.join(format(x, '.17g') for x in values)}), "
                      f"c({','.join(str(x) for x in edges)})), sep=',')")
        result = subprocess.run([args.rscript, "-e", expression], capture_output=True, text=True, timeout=30)
        assert result.returncode == 0, result.stderr
        np.testing.assert_array_equal(np.fromstring(result.stdout, sep=",", dtype=int), np.histogram(values, bins=edges)[0])
        checks["exact_edges_adjacent_floats_and_final_upper_endpoint"] = True

        for name, mutate, states, width, year in [
            ("duplicate_geoid", lambda x: pd.concat([x, x.iloc[[0]]], ignore_index=True), ["Florida"], 10000, 2024),
            ("missing_year", lambda x: x.drop(columns="year"), ["Florida"], 10000, 2024),
            ("wrong_release_year", lambda x: x, ["Florida"], 10000, 2023),
            ("malformed_geoid", lambda x: x.assign(GEOID="bad"), ["Florida"], 10000, 2024),
            ("missing_name", lambda x: x.assign(NAME=np.nan), ["Florida"], 10000, 2024),
            ("missing_state", lambda x: x, ["Georgia"], 10000, 2024),
            ("fewer_than_five_valid", lambda x: x.iloc[:4], ["Florida"], 10000, 2024),
            ("zero_width", lambda x: x, ["Florida"], 0, 2024),
            ("negative_width", lambda x: x, ["Florida"], -1, 2024),
            ("nan_width", lambda x: x, ["Florida"], "nan", 2024),
            ("infinite_width", lambda x: x, ["Florida"], "inf", 2024),
            ("excessive_bins", lambda x: x, ["Florida"], 1, 2024),
        ]:
            path = fixtures / f"{name}.csv"
            mutate(data.copy()).to_csv(path, index=False)
            for lang in ["python", "r"]:
                result = execute(args.rscript, lang, path, states, width, out / name / lang, year)
                assert result.returncode != 0, f"{lang} accepted {name}"
            checks[f"reject_{name}_both_languages"] = True

        # The sourceable data.frame entry point exercises the same normalization.
        expression = (f"source({json.dumps(str(R))}); "
                      f"d <- read.csv({json.dumps(str(tidy))}, colClasses='character'); "
                      f"run_histogram(source='dataframe', dataframe=d, states='Florida', "
                      f"output_dir={json.dumps(str(out / 'dataframe' / 'r'))})")
        result = subprocess.run([args.rscript, "-e", expression], capture_output=True, text=True, timeout=60)
        assert result.returncode == 0, result.stderr
        compare_frames(frame(out / "tidy_invalid_values/r/histogram_bins.csv"),
                       frame(out / "dataframe/r/histogram_bins.csv"))
        checks["r_dataframe_entry_point"] = True
    finally:
        def git(*args):
            return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        report = {
            "passed": len(checks) == 19 and all(checks.values()), "checks": checks,
            "check_groups_passed": len(checks), "check_groups_expected": 19,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "git_head": git("rev-parse", "HEAD"), "git_worktree_dirty": bool(git("status", "--porcelain")),
            "source_sha256": {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                              for p in [PYTHON, PYTHON.parent / 'common/county_income.py', R, INPUT, Path(__file__)]},
            "environment": {"r": runtime, "python": platform.python_version(), "pandas": pd.__version__,
                            "numpy": np.__version__},
            "limits": ["Saved-data and synthetic edge/error cases; no Census API retrieval or source-value audit.",
                       "This verifier covers Histogram only; review/verify_r_toolkit.py covers the other nine examples.",
                       "CSV values and common manifest fields match; image styling and runtime metadata may differ.",
                       "No independent participant study, full Section 508 review, deployment, or sponsor acceptance."]}
        (out / "verification.json").write_text(json.dumps(report, indent=2) + "\n")
        print(json.dumps(report, indent=2))
    assert report["passed"], "Incomplete Histogram R verification"


if __name__ == "__main__":
    main()
