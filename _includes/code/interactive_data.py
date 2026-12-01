"""Saved-table loaders and lookup helpers for the Interactive Chart rebuilds."""
from __future__ import annotations

import csv
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from acs_stats import to_float, to_int
from interactive_styles import IRISH_BINS, IRISH_MISSING, family_dir

IRISH_CSV = "acs_dp02_irish_ancestry_2019_2023.csv"
HEALTH_CSV = "acs_s270_coverage_type_2019_2022_2023.csv"
MARRIAGE_CSV = "acs_b12501_b12503_marriage_divorce_2011_2021.csv"
MEDICAID_CSV = "medicaid_expansion_jan2023.csv"
COUNTY_GEOJSON = "cb_2023_us_county_20m_simplified.geojson"
STATE_GEOJSON = "cb_2023_us_state_20m_simplified.geojson"

TYPE_COVERAGES = [
    "Any coverage",
    "No coverage",
    "Any private coverage",
    "Any public coverage",
]
SUBTYPE_COVERAGES = [
    "Direct-purchased coverage",
    "Employer-sponsored coverage",
    "Medicaid coverage",
    "Medicare coverage",
    "TRICARE coverage",
    "VA coverage",
]
COVERAGE_ORDER = TYPE_COVERAGES + SUBTYPE_COVERAGES
MATRIX_COVERAGES = [
    "Any coverage",
    "No coverage",
    "Any private coverage",
    "Employer-sponsored coverage",
    "Direct-purchased coverage",
    "TRICARE coverage",
    "Any public coverage",
    "Medicaid coverage",
    "Medicare coverage",
    "VA coverage",
]
AGE_ORDER = [
    "All ages",
    "Under 19 years",
    "19 to 64 years",
    "65 years and over",
]
AGE_DISPLAY = {
    "All ages": "All ages",
    "Under 19 years": "Under 19 years",
    "19 to 64 years": "19 to 64 years",
    "65 years and over": "Adults 65 years or over",
}
AGE_TITLE = {
    "All ages": "All Ages",
    "Under 19 years": "Under 19 Years",
    "19 to 64 years": "Ages 19 to 64",
    "65 years and over": "Adults 65 Years or Older",
}

# ACS subject-table row IDs used when --refresh is passed.
S2701_AGES = [
    ("001", "All ages"),
    ("011", "Under 19 years"),
    ("012", "19 to 64 years"),
    ("013", "65 years and over"),
]
SUBTYPE_ROWS = {
    "Direct-purchased coverage": ("S2703", {"All ages": "006", "Under 19 years": "007", "19 to 64 years": "008", "65 years and over": "009"}),
    "Employer-sponsored coverage": ("S2703", {"All ages": "002", "Under 19 years": "003", "19 to 64 years": "004", "65 years and over": "005"}),
    "TRICARE coverage": ("S2703", {"All ages": "010", "Under 19 years": "011", "19 to 64 years": "012", "65 years and over": "013"}),
    "Medicaid coverage": ("S2704", {"All ages": "006", "Under 19 years": "007", "19 to 64 years": "008", "65 years and over": "009"}),
    "Medicare coverage": ("S2704", {"All ages": "002", "Under 19 years": "003", "19 to 64 years": "004", "65 years and over": "005"}),
    "VA coverage": ("S2704", {"All ages": "010", "Under 19 years": "011", "19 to 64 years": "012", "65 years and over": "013"}),
}
FINE_PRIVATE_PUBLIC = {
    "Under 19 years": ["017", "018"],
    "19 to 64 years": ["019", "020", "021", "022", "023"],
    "65 years and over": ["024", "025"],
}

POSTAL = {
    "Alabama": "AL", "Alaska": "AK", "Arizona": "AZ", "Arkansas": "AR",
    "California": "CA", "Colorado": "CO", "Connecticut": "CT", "Delaware": "DE",
    "District of Columbia": "DC", "Florida": "FL", "Georgia": "GA", "Hawaii": "HI",
    "Idaho": "ID", "Illinois": "IL", "Indiana": "IN", "Iowa": "IA",
    "Kansas": "KS", "Kentucky": "KY", "Louisiana": "LA", "Maine": "ME",
    "Maryland": "MD", "Massachusetts": "MA", "Michigan": "MI", "Minnesota": "MN",
    "Mississippi": "MS", "Missouri": "MO", "Montana": "MT", "Nebraska": "NE",
    "Nevada": "NV", "New Hampshire": "NH", "New Jersey": "NJ", "New Mexico": "NM",
    "New York": "NY", "North Carolina": "NC", "North Dakota": "ND", "Ohio": "OH",
    "Oklahoma": "OK", "Oregon": "OR", "Pennsylvania": "PA", "Puerto Rico": "PR",
    "Rhode Island": "RI", "South Carolina": "SC", "South Dakota": "SD",
    "Tennessee": "TN", "Texas": "TX", "Utah": "UT", "Vermont": "VT",
    "Virginia": "VA", "Washington": "WA", "West Virginia": "WV",
    "Wisconsin": "WI", "Wyoming": "WY", "United States": "US",
}

def read_comment_csv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as handle:
        return list(csv.DictReader(line for line in handle if not line.startswith("#")))

def write_comment_csv(path: Path, comments: list[str], fields: list[str], rows: list[dict]):
    with path.open("w", encoding="utf-8", newline="") as handle:
        for line in comments:
            handle.write(line + "\n")
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

def safe_api(url, params):
    """Call the Census API. The key is never added to the error text."""
    shown = urllib.parse.urlencode(params)
    query = dict(params)
    key = os.environ.get("CENSUS_API_KEY")
    if key:
        query["key"] = key
    request = urllib.request.Request(
        f"{url}?{urllib.parse.urlencode(query)}",
        headers={"User-Agent": "data-viz-guidance-example"},
    )
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            return json.loads(response.read().decode())
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"Census API HTTP {exc.code} for {url}?{shown}") from None
    except urllib.error.URLError:
        raise RuntimeError(f"Census API connection error for {url}?{shown}") from None

def require_key():
    if not os.environ.get("CENSUS_API_KEY"):
        sys.exit("Set CENSUS_API_KEY in the environment before using --refresh.")

def load_irish():
    rows = []
    for rec in read_comment_csv(family_dir() / IRISH_CSV):
        rows.append(
            {
                "geo_name": rec["geo_name"],
                "sumlevel": rec["sumlevel"],
                "state_fips": rec["state_fips"],
                "county_fips": rec.get("county_fips") or "",
                "fips": rec["fips"],
                "irish_count": to_int(rec.get("irish_count")),
                "irish_count_moe": to_int(rec.get("irish_count_moe")),
                "percent": to_float(rec.get("percent")),
                "percent_moe": to_float(rec.get("percent_moe")),
            }
        )
    return rows

def load_health():
    rows = []
    for rec in read_comment_csv(family_dir() / HEALTH_CSV):
        rows.append(
            {
                "year": int(rec["year"]),
                "geo_name": rec["geo_name"],
                "sumlevel": rec["sumlevel"],
                "geo_id": rec["geo_id"],
                "age_group": rec["age_group"],
                "coverage": rec["coverage"],
                "estimate": to_float(rec.get("estimate")),
                "moe": to_float(rec.get("moe")),
                "count": to_int(rec.get("count")),
                "count_moe": to_int(rec.get("count_moe")),
                "universe": to_int(rec.get("universe")),
                "universe_moe": to_int(rec.get("universe_moe")),
                "source": rec.get("source", ""),
            }
        )
    return rows

def load_marriage():
    rows = []
    for rec in read_comment_csv(family_dir() / MARRIAGE_CSV):
        rows.append(
            {
                "year": int(rec["year"]),
                "geo_name": rec["geo_name"],
                "sumlevel": rec["sumlevel"],
                "geo_id": rec["geo_id"],
                "women_15plus_b12501": to_int(rec.get("women_15plus_b12501")),
                "women_15plus_b12501_moe": to_int(rec.get("women_15plus_b12501_moe")),
                "married_last_year": to_int(rec.get("married_last_year")),
                "married_last_year_moe": to_int(rec.get("married_last_year_moe")),
                "women_15plus_b12503": to_int(rec.get("women_15plus_b12503")),
                "women_15plus_b12503_moe": to_int(rec.get("women_15plus_b12503_moe")),
                "divorced_last_year": to_int(rec.get("divorced_last_year")),
                "divorced_last_year_moe": to_int(rec.get("divorced_last_year_moe")),
                "marriage_rate": to_float(rec.get("marriage_rate")),
                "marriage_rate_moe": to_float(rec.get("marriage_rate_moe")),
                "divorce_rate": to_float(rec.get("divorce_rate")),
                "divorce_rate_moe": to_float(rec.get("divorce_rate_moe")),
            }
        )
    return rows

def load_medicaid():
    status = {}
    for rec in read_comment_csv(family_dir() / MEDICAID_CSV):
        status[rec["state"]] = rec["expanded"]
    return status

def load_geojson(name):
    return json.loads((family_dir() / name).read_text(encoding="utf-8"))

def health_index(rows):
    table = {}
    for rec in rows:
        table[(rec["geo_name"], rec["age_group"], rec["coverage"], rec["year"])] = rec
    return table

def health_lookup(table, geo, age, coverage, year):
    return table.get((geo, age, coverage, year))

def marriage_by_geo(rows):
    grouped = {}
    for rec in rows:
        grouped.setdefault(rec["geo_name"], {})[rec["year"]] = rec
    return grouped

def irish_parts(rows):
    us = next(r for r in rows if r["sumlevel"] == "us")
    states = [r for r in rows if r["sumlevel"] == "state"]
    counties = [r for r in rows if r["sumlevel"] == "county"]
    return us, states, counties

def irish_bin(percent):
    if percent is None:
        return "Data not available", IRISH_MISSING
    for cutoff, label, color in IRISH_BINS:
        if percent >= cutoff:
            return label, color
    return IRISH_BINS[-1][1], IRISH_BINS[-1][2]

def state_name_of_county(name):
    if ", " not in name:
        return None
    return name.rsplit(", ", 1)[-1]

