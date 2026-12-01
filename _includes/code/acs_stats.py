"""ACS numeric helpers: margins of error, the 90 percent significance test, and number formatting."""
from __future__ import annotations

import math


def to_int(value):
    if value in (None, "", ".", "-"):
        return None
    try:
        number = int(value)
    except (TypeError, ValueError):
        try:
            number = int(float(value))
        except (TypeError, ValueError):
            return None
    if number <= -111111111:
        return None
    return number

def to_float(value):
    if value in (None, "", ".", "-"):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    if number <= -111111111:
        return None
    return number

def moe_of_sum(moes):
    parts = [m for m in moes if m is not None]
    if not parts:
        return None
    return math.sqrt(sum(m * m for m in parts))

def percent_and_moe(num, num_m, den, den_m):
    """ACS formula for a percentage and its 90 percent margin of error."""
    if num is None or den is None or den == 0:
        return None, None
    percent = 100.0 * num / den
    if num_m is None or den_m is None:
        return percent, None
    se_n = num_m / 1.645
    se_d = den_m / 1.645
    p = num / den
    inside = se_n**2 - p**2 * se_d**2
    if inside < 0:
        inside = se_n**2 + p**2 * se_d**2
    se_p = 100.0 * math.sqrt(inside) / den
    return percent, 1.645 * se_p

def rate_and_moe(num, num_m, den, den_m, per=1000.0):
    """Rate per 1,000 and its 90 percent margin of error (ACS ratio formula)."""
    if num is None or den is None or den == 0:
        return None, None
    rate = per * num / den
    if num_m is None or den_m is None:
        return rate, None
    se_n = num_m / 1.645
    se_d = den_m / 1.645
    p = num / den
    inside = se_n**2 - p**2 * se_d**2
    if inside < 0:
        inside = se_n**2 + p**2 * se_d**2
    se_r = per * math.sqrt(inside) / den
    return rate, 1.645 * se_r

def is_significant(est_a, moe_a, est_b, moe_b):
    """True when |b - a| / sqrt(moe_a^2 + moe_b^2) > 1, the ACS 90 percent test."""
    if None in (est_a, moe_a, est_b, moe_b):
        return False
    denom = math.sqrt(moe_a**2 + moe_b**2)
    if denom == 0:
        return False
    return abs(est_b - est_a) / denom > 1

def fmt_count(value):
    return "Not available" if value is None else f"{value:,}"

def fmt_pct(value, digits=1):
    return "Not available" if value is None else f"{value:.{digits}f}"

def fmt_moe(value, digits=1):
    return "Not available" if value is None else f"{value:.{digits}f}"

def unrounded_percent(rec):
    if rec is None or rec.get("count") is None or not rec.get("universe"):
        return None
    return 100.0 * rec["count"] / rec["universe"]

def coverage_change(rec_a, rec_b):
    """Difference (b minus a) from unrounded percents; significance from published values."""
    a_u = unrounded_percent(rec_a) if rec_a else None
    b_u = unrounded_percent(rec_b) if rec_b else None
    if a_u is None or b_u is None:
        diff = None
    else:
        diff = b_u - a_u
    sig = is_significant(
        rec_a["estimate"] if rec_a else None,
        rec_a["moe"] if rec_a else None,
        rec_b["estimate"] if rec_b else None,
        rec_b["moe"] if rec_b else None,
    )
    rounded = None if diff is None else round(diff, 1)
    return {"diff": diff, "diff_rounded": rounded, "significant": sig}

