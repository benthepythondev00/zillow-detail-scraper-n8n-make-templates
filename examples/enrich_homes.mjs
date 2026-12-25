#!/usr/bin/env node
/**
 * Minimal zero-dependency Node.js 18+ client for Zillow Detail Scraper on RapidAPI.
 * Subscribe: https://rapidapi.com/benthepythondev/api/zillow-detail-scraper1
 */
const RAPIDAPI_HOST = "zillow-detail-scraper1.p.rapidapi.com";
const RAPIDAPI_URL = `https://${RAPIDAPI_HOST}/`;

async function fetchHomes(homes) {
  const apiKey = (process.env.RAPIDAPI_KEY || "").trim();
  if (!apiKey) {
    throw new Error("Set RAPIDAPI_KEY first: https://rapidapi.com/benthepythondev/api/zillow-detail-scraper1");
  }
  const resp = await fetch(RAPIDAPI_URL, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "X-RapidAPI-Key": apiKey,
      "X-RapidAPI-Host": RAPIDAPI_HOST,
    },
    body: JSON.stringify({
      homes,
      maxComparables: 3,
      includeZestimateHistory: false,
      includeLocationScores: true,
    }),
  });
  if (!resp.ok) {
    throw new Error(`HTTP ${resp.status}: ${await resp.text()}`);
  }
  return resp.json();
}

const targets = process.argv.slice(2);
const homes = targets.length
  ? targets
  : ["https://www.zillow.com/homedetails/7706-Cloudberry-Cir-Austin-TX-78745/29503576_zpid/"];

fetchHomes(homes)
  .then((rows) => console.log(JSON.stringify(rows, null, 2)))
  .catch((err) => {
    console.error(err.message);
    process.exit(1);
  });
