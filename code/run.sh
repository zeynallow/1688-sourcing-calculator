#!/usr/bin/env bash
# Run 1688 Sourcing Calculator and get results in one call.
# APIFY_TOKEN=... ./run.sh
curl -s -X POST \
  "https://api.apify.com/v2/acts/zeynallow~china-sourcing-calculator/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "products": ["https://detail.1688.com/offer/676743906283.html"],
    "destinationCountry": "US",
    "quantity": 500
  }'
