#!/usr/bin/env python3
"""Rebuild the marriage and divorce Ranking Table tab.

A dot plot of every state for 2011 (teal) and 2021 (purple). A filled
circle means the state's rate is significantly different from the U.S.
rate that year; an X means it is not. The dashboard adds a Marriage/Divorce
toggle and sort options (Alphabetical, 2021 ranked, 2011 ranked).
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
    parser = argparse.ArgumentParser(description="Rebuild the marriage ranking dot plot.")
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()
    if args.refresh:
        sys.exit("Use the saved CSV in this delivery. A full --refresh is documented in STEPS.md.")
    grouped = h.marriage_by_geo(h.load_marriage())
    fig = h.build_marriage_ranking(grouped, kind="marriage", sort="alphabetical")
    height = fig.layout.height or 1400
    out = h.assets_dir() / "marriage-ranking.png"
    if h.write_png(fig, out, width=1000, height=height):
        (h.previews_dir() / out.name).write_bytes(out.read_bytes())
        print(f"Wrote {out}")


if __name__ == "__main__":
    main()
