#!/usr/bin/env python3
"""Rebuild the marriage and divorce Map tab.

A state choropleth with Alaska, Hawaii, and Puerto Rico insets, a
Marriage/Divorce toggle, and colors for significantly higher (orange), no
difference (gray), and significantly lower (teal) versus the 2021 U.S. rate.
The U.S. rate does not include Puerto Rico.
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
    parser = argparse.ArgumentParser(description="Rebuild the marriage and divorce map.")
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()
    if args.refresh:
        sys.exit("Use the saved CSV in this delivery. A full --refresh is documented in STEPS.md.")
    grouped = h.marriage_by_geo(h.load_marriage())
    geojson = h.load_geojson(h.STATE_GEOJSON)
    for kind, name in (("marriage", "marriage-map-marriage.png"), ("divorce", "marriage-map-divorce.png")):
        fig = h.build_marriage_map(grouped, geojson, kind=kind, for_static=True)
        out = h.assets_dir() / name
        if h.write_png(fig, out, width=1000, height=fig.layout.height or 800):
            (h.previews_dir() / name).write_bytes(out.read_bytes())
            print(f"Wrote {out}")
    tx = grouped["Texas"][2021]
    us = grouped["United States"][2021]
    print(f"Texas 2021 marriage {tx['marriage_rate']:.1f} vs US {us['marriage_rate']:.1f}.")


if __name__ == "__main__":
    main()
