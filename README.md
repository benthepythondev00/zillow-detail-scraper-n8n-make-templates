# Zillow Detail Scraper n8n Workflows & Make.com Blueprints (MIT)

**Zillow Detail Scraper n8n & Make Templates** is a free, MIT-licensed pack of 4 import-ready n8n JSON workflows, 4 Make.com scenario blueprints, and zero-dependency cURL/Node/Python snippets for [Zillow Detail Scraper on RapidAPI](https://rapidapi.com/benthepythondev/api/zillow-detail-scraper1). Enrich up to 20 US homes per request (by Zillow URL, ZPID, or street address) with 71 structured fields including price, Zestimate, rent Zestimate, gross rental yield, stale-listing flags, price and tax history, listing agent phone, schools, climate risk, comparables, and Walk Score.

Maintained by **benthepythondev** | Last updated: **2026-12-24**

## Which templates are included?

| Use case | n8n workflow (JSON) | Make.com blueprint (JSON) | What it outputs |
| --- | --- | --- | --- |
| Single-home enrichment quickstart | [`workflows/n8n/zillow-single-home-enrichment-quickstart.json`](workflows/n8n/zillow-single-home-enrichment-quickstart.json) | [`workflows/make/zillow-single-home-enrichment-quickstart.blueprint.json`](workflows/make/zillow-single-home-enrichment-quickstart.blueprint.json) | Normalized 22-field underwriting record + comps count |
| Batch 20-home address & CRM/Sheets enricher | [`workflows/n8n/zillow-batch-address-sheet-enricher.json`](workflows/n8n/zillow-batch-address-sheet-enricher.json) | [`workflows/make/zillow-batch-address-sheet-enricher.blueprint.json`](workflows/make/zillow-batch-address-sheet-enricher.blueprint.json) | Flat CRM/Sheets rows with agent contact & flood risk |
| Daily stale-listing & high-yield deal alerts | [`workflows/n8n/zillow-stale-price-cut-deal-alerts.json`](workflows/n8n/zillow-stale-price-cut-deal-alerts.json) | [`workflows/make/zillow-stale-price-cut-deal-alerts.blueprint.json`](workflows/make/zillow-stale-price-cut-deal-alerts.blueprint.json) | Filtered Slack/Webhook alerts (`staleListing`, `priceCuts > 0`, or `grossRentalYield >= 6.5%`) |
| On-demand webhook comps underwriting endpoint | [`workflows/n8n/zillow-comps-underwriting-report.json`](workflows/n8n/zillow-comps-underwriting-report.json) | [`workflows/make/zillow-comps-underwriting-report.blueprint.json`](workflows/make/zillow-comps-underwriting-report.blueprint.json) | Subject vs. median comparable price/sqft spread JSON |

## How do I import and run a template in 3 minutes?

### Option A: n8n (Cloud or self-hosted)

1. Subscribe to [Zillow Detail Scraper on RapidAPI](https://rapidapi.com/benthepythondev/api/zillow-detail-scraper1) (Basic tier is `$0/mo` for 10 hard-capped requests).
2. In n8n, open **Workflows -> Import from File** and select any `.json` file from [`workflows/n8n/`](workflows/n8n/).
3. Set `RAPIDAPI_KEY` in your n8n environment variables (or replace `={{ $env.RAPIDAPI_KEY }}` in the HTTP Request node header) and click **Test workflow**.

### Option B: Make.com

1. In Make, open **Scenarios -> Create a new scenario -> More (...) -> Import Blueprint** and upload any `.blueprint.json` file from [`workflows/make/`](workflows/make/).
2. Open the first HTTP module, replace `YOUR_RAPIDAPI_KEY` in the `X-RapidAPI-Key` header, and click **Run once**.

### Option C: Copy-paste cURL, Python, or Node.js

```bash
export RAPIDAPI_KEY="YOUR_RAPIDAPI_KEY"
curl -sS -X POST "https://zillow-detail-scraper1.p.rapidapi.com/" \
  -H "Content-Type: application/json" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY}" \
  -H "X-RapidAPI-Host: zillow-detail-scraper1.p.rapidapi.com" \
  -d '{
    "homes": ["https://www.zillow.com/homedetails/7706-Cloudberry-Cir-Austin-TX-78745/29503576_zpid/"],
    "maxComparables": 3,
    "includeZestimateHistory": false,
    "includeLocationScores": true
  }'
```

Ready-to-run scripts: [`examples/curl_quickstart.sh`](examples/curl_quickstart.sh), [`examples/enrich_homes.py`](examples/enrich_homes.py), [`examples/enrich_homes.mjs`](examples/enrich_homes.mjs).

## What does live sample output look like?

Captured live from `POST https://zillow-detail-scraper1.p.rapidapi.com/` on **2026-12-24T14:28:03Z** for `7706 Cloudberry Cir, Austin, TX 78745`. Full 71-field JSON: [`examples/live-sample-response.json`](examples/live-sample-response.json). Field reference: [`docs/field-reference.md`](docs/field-reference.md).

```json
{
  "zpid": "29503576",
  "address": "7706 Cloudberry Cir, Austin, TX 78745",
  "homeStatus": "FOR_SALE",
  "price": 375000,
  "zestimate": 369300,
  "rentZestimate": 2188,
  "grossRentalYield": 7,
  "priceToRentRatio": 14.3,
  "pricePerSqft": 344,
  "bedrooms": 3,
  "bathrooms": 2,
  "livingArea": 1090,
  "daysOnZillow": 12,
  "staleListing": false,
  "taxAnnualAmount": 7236,
  "walkScore": 60,
  "agentName": "Jenny Kim",
  "agentPhone": "(512) 971-0299"
}
```

## How much does Zillow Detail Scraper cost on RapidAPI?

| Plan | Price | Monthly quota | Limit type |
| --- | ---: | ---: | --- |
| Basic | $0/mo | 10 requests | Hard cap |
| Pro | $4.99/mo | 359 requests | Soft (overage at plan rate) |
| Ultra (Recommended) | $29.99/mo | 2,162 requests | Soft (overage at plan rate) |
| Mega | $99.99/mo | 7,210 requests | Soft (overage at plan rate) |

Full live pricing: https://rapidapi.com/benthepythondev/api/zillow-detail-scraper1

## Frequently asked questions

**How many homes can I enrich per workflow call?**
Up to 20 Zillow URLs, ZPIDs, or US street addresses in a single `homes[]` array, counting as 1 RapidAPI request.

**Are comparables, Zestimate history, and Walk Score charged extra?**
No. Setting `maxComparables` (0-10), `includeZestimateHistory: true`, or `includeLocationScores: true` adds those fields to the same response at no extra charge.

**Is there an MCP server for Claude Desktop, Cursor, and Windsurf?**
Yes. Use the companion zero-dependency MIT MCP wrapper: [benthepythondev00/zillow-detail-scraper-mcp](https://github.com/benthepythondev00/zillow-detail-scraper-mcp).

## Local validation

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT License — see [`LICENSE`](LICENSE).
