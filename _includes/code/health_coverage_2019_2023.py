#!/usr/bin/env python3
"""Rebuild Tableau health tab 1: Coverage 2019 vs 2023.

Paired bars for each coverage type, a change panel, Geography and Age
dropdowns on the combined dashboard, and sentence-style tooltips. Colors
match the Tableau dashboard: light blue for 2019 and dark blue for 2023.
This script also writes the combined five-tab HTML dashboard.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import interactive_helpers as h


def main():
    parser = argparse.ArgumentParser(description="Rebuild the 2019 vs 2023 health insurance comparison.")
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()
    if args.refresh:
        sys.exit("Use the saved CSV in this delivery. A full --refresh is documented in STEPS.md.")
    rows = h.load_health()
    table = h.health_index(rows)
    fig = h.build_coverage_comparison(table, "United States", "All ages", 2019, 2023, h.HEALTH_2019, h.HEALTH_2023, for_static=True)
    out = h.assets_dir() / "health-coverage-2019-2023.png"
    if h.write_png(fig, out, width=1000, height=fig.layout.height or 800):
        (h.previews_dir() / out.name).write_bytes(out.read_bytes())
        print(f"Wrote {out}")
    h.write_health_dashboard(rows, table)
    rec = h.health_lookup(table, "United States", "All ages", "Any coverage", 2023)
    print(f"US all ages any coverage 2023 {rec['estimate']}.")


if __name__ == "__main__":
    main()
