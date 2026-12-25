# Zillow Detail Scraper Field Reference (71 Fields)

Verified from live RapidAPI response on **2026-12-24** (`POST https://zillow-detail-scraper1.p.rapidapi.com/`).

## Valuation & Rental Yield

| Field | Type | Example |
| --- | --- | --- |
| `price` | integer | `375000` |
| `zestimate` | integer | `369300` |
| `rentZestimate` | integer | `2188` |
| `grossRentalYield` | number | `7` |
| `yieldBasis` | string | `"listPrice"` |
| `priceToRentRatio` | number | `14.3` |
| `pricePerSqft` | integer | `344` |
| `taxAnnualAmount` | integer | `7236` |
| `taxAssessedValue` | integer | `353593` |

## Listing Status & Motivated-Seller Signals

| Field | Type | Example |
| --- | --- | --- |
| `zpid` | string | `"29503576"` |
| `homeStatus` | string | `"FOR_SALE"` |
| `daysOnZillow` | integer | `12` |
| `staleListing` | boolean | `false` |
| `priceCuts` | integer | `0` |
| `priceCutPercent` | number | `0` |
| `isUnderContract` | boolean | `false` |
| `listingUpdated` | string | `"2026-12-19 11:30:42"` |
| `pageViews` / `favorites` | integer | `1857` / `190` |

## Listing Agent & MLS

| Field | Type | Example |
| --- | --- | --- |
| `agentName` | string | `"Jenny Kim"` |
| `agentPhone` | string | `"(512) 971-0299"` |
| `brokerName` | string | `"eXp Realty, LLC"` |
| `brokerPhone` | string | `"(888) 519-7431"` |
| `mlsId` / `mlsName` / `mlsStatus` | string | `"9949157"` / `"Unlock MLS"` / `"Active"` |

## Property Specs, Location, Comps & Risk

- **Property**: `address`, `street`, `city`, `state`, `zip`, `county`, `countyFips`, `neighborhood`, `subdivision`, `parcelId`, `bedrooms`, `bathrooms`, `livingArea`, `lotSize`, `yearBuilt`, `stories`, `homeType`, `facts`, `description`, `photos`, `photoCount`, `floorPlanUrl`, `virtualTourUrl`.
- **History**: `priceHistory[]`, `taxHistory[]`, `lastSoldDate`, optional `zestimateHistory[]` (`includeZestimateHistory: true`).
- **Location & Risk**: `latitude`, `longitude`, `schools[]`, `climateRisk` (`flood`, `femaZone`, `fire`, `wind`, `air`, `heat`), optional `walkScore`, `transitScore`, `bikeScore` (`includeLocationScores: true`).
- **Comparables**: optional `comparables[]` (`maxComparables: 1..10`) and `nearbyHomes[]`.
