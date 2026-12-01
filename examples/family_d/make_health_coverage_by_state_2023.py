#!/usr/bin/env python3
"""Rebuild Tableau health tab 5: ranked 2023 coverage by state.

Horizontal bars for every state, the District of Columbia, Puerto Rico, and
the United States. The U.S. row is light blue. The dashboard adds Type and
Age dropdowns. The title keeps Tableau's wording, "Percentage Change of ...",
even though this view is a single-year ranking.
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
    parser = argparse.ArgumentParser(description="Rebuild the 2023 ranked coverage bars.")
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()
    if args.refresh:
        sys.exit("Use the saved CSV in this delivery. A full --refresh is documented in STEPS.md.")
    table = h.health_index(h.load_health())
    fig, recs = h.build_ranked_bars(table, coverage="Any coverage", age="All ages", year=2023, for_static=True)
    height = fig.layout.height or 1800
    out = h.assets_dir() / "health-coverage-by-state-2023.png"
    if h.write_png(fig, out, width=1000, height=height):
        (h.previews_dir() / out.name).write_bytes(out.read_bytes())
        print(f"Wrote {out}")
    us = next(r for r in recs if r["geo_name"] == "United States")
    top = recs[0]
    print(f"Top 2023 any coverage: {top['geo_name']} {top['estimate']}; United States {us['estimate']}.")


if __name__ == "__main__":
    main()
