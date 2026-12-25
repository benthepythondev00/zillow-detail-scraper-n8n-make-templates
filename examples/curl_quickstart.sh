#!/usr/bin/env bash
# Copy-paste cURL quickstart for Zillow Detail Scraper on RapidAPI
# Subscribe (free Basic plan: 10 requests/mo): https://rapidapi.com/benthepythondev/api/zillow-detail-scraper1
set -euo pipefail

: "${RAPIDAPI_KEY:?Set RAPIDAPI_KEY first (export RAPIDAPI_KEY=your_key)}"

curl -sS -X POST "https://zillow-detail-scraper1.p.rapidapi.com/" \
  -H "Content-Type: application/json" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY}" \
  -H "X-RapidAPI-Host: zillow-detail-scraper1.p.rapidapi.com" \
  -d '{
    "homes": [
      "https://www.zillow.com/homedetails/7706-Cloudberry-Cir-Austin-TX-78745/29503576_zpid/"
    ],
    "maxComparables": 3,
    "includeZestimateHistory": false,
    "includeLocationScores": true
  }'
