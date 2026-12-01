#!/usr/bin/env python3
"""Rebuild Tableau health tab 2: Coverage 2022 vs 2023.

Same layout as the 2019–2023 comparison, with mauve for 2022 and dark blue
for 2023.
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
    parser = argparse.ArgumentParser(description="Rebuild the 2022 vs 2023 health insurance comparison.")
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()
    if args.refresh:
        sys.exit("Use the saved CSV in this delivery. A full --refresh is documented in STEPS.md.")
    table = h.health_index(h.load_health())
    fig = h.build_coverage_comparison(table, "United States", "All ages", 2022, 2023, h.HEALTH_2022, h.HEALTH_2023, for_static=True)
    out = h.assets_dir() / "health-coverage-2022-2023.png"
    if h.write_png(fig, out, width=1000, height=fig.layout.height or 800):
        (h.previews_dir() / out.name).write_bytes(out.read_bytes())
        print(f"Wrote {out}")
    a = h.health_lookup(table, "United States", "All ages", "Any coverage", 2022)
    b = h.health_lookup(table, "United States", "All ages", "Any coverage", 2023)
    print(f"US all ages any coverage 2022 {a['estimate']} / 2023 {b['estimate']}.")


if __name__ == "__main__":
    main()
