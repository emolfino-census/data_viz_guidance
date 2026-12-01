#!/usr/bin/env python3
"""Rebuild Tableau health tab 3: state matrix of significant change, 2019 to 2023.

Each cell is a purple up arrow (significant increase), a gray X (no
significant change), or an orange down arrow (significant decrease). The
combined dashboard adds Geography and Age filters, change-type buttons,
and a Medicaid expansion Yes/No filter (KFF, January 2023).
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
    parser = argparse.ArgumentParser(description="Rebuild the 2019-2023 state change matrix.")
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()
    if args.refresh:
        sys.exit("Use the saved CSV in this delivery. A full --refresh is documented in STEPS.md.")
    table = h.health_index(h.load_health())
    medicaid = h.load_medicaid()
    fig, _, _ = h.build_state_matrix(table, medicaid, 2019, 2023, age="All ages", for_static=True)
    out = h.assets_dir() / "health-state-matrix-2019-2023.png"
    if h.write_png(fig, out, width=1000, height=fig.layout.height or 800):
        (h.previews_dir() / out.name).write_bytes(out.read_bytes())
        print(f"Wrote {out}")


if __name__ == "__main__":
    main()
