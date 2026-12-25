#!/usr/bin/env python3
"""Minimal zero-dependency Python client for Zillow Detail Scraper on RapidAPI."""
from __future__ import annotations

import json
import os
import sys
import urllib.request

RAPIDAPI_HOST = "zillow-detail-scraper1.p.rapidapi.com"
RAPIDAPI_URL = f"https://{RAPIDAPI_HOST}/"


def fetch_homes(homes: list[str], *, max_comparables: int = 3, include_location_scores: bool = True) -> list[dict]:
    api_key = os.environ.get("RAPIDAPI_KEY", "").strip()
    if not api_key:
        raise SystemExit("Set RAPIDAPI_KEY first: https://rapidapi.com/benthepythondev/api/zillow-detail-scraper1")
    payload = json.dumps({
        "homes": homes,
        "maxComparables": max_comparables,
        "includeZestimateHistory": False,
        "includeLocationScores": include_location_scores,
    }).encode("utf-8")
    req = urllib.request.Request(
        RAPIDAPI_URL,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "X-RapidAPI-Key": api_key,
            "X-RapidAPI-Host": RAPIDAPI_HOST,
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=45) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    targets = sys.argv[1:] or [
        "https://www.zillow.com/homedetails/7706-Cloudberry-Cir-Austin-TX-78745/29503576_zpid/"
    ]
    rows = fetch_homes(targets)
    print(json.dumps(rows, indent=2))
