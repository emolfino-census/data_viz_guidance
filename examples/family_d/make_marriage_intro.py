#!/usr/bin/env python3
"""Rebuild the marriage and divorce Introduction page.

The left side has the definition, the worked 2021 formula, the national
rates of 14.9 and 6.9, and the full "Why are the estimates only shown for
women?" note, visible in the page rather than only on hover. The right side
has the "Did you know?" line and U.S. bars for 2011 (teal) and 2021 (purple).
There is no state dropdown on this page. This script also writes the combined
three-tab HTML dashboard.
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
    parser = argparse.ArgumentParser(description="Rebuild the marriage introduction page.")
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()
    if args.refresh:
        sys.exit("Use the saved CSV in this delivery. A full --refresh is documented in STEPS.md.")
    grouped = h.marriage_by_geo(h.load_marriage())
    fig = h.build_marriage_intro(grouped, for_static=True)
    out = h.assets_dir() / "marriage-intro.png"
    if h.write_png(fig, out, width=1000, height=fig.layout.height or 800):
        (h.previews_dir() / out.name).write_bytes(out.read_bytes())
        print(f"Wrote {out}")
    h.write_marriage_dashboard(grouped)
    us = grouped["United States"][2021]
    print(f"US 2021 marriage {us['marriage_rate']:.1f} divorce {us['divorce_rate']:.1f}.")


if __name__ == "__main__":
    main()
