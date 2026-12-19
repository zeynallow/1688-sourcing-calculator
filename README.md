# 1688 Sourcing Calculator: 1688.com to English, USD prices, chargeable weight & landed cost

[![Run on Apify](https://img.shields.io/badge/Run%20on-Apify-97d700?style=for-the-badge)](https://apify.com/zeynallow/china-sourcing-calculator)

Paste a **1688.com product link** and get back what a buyer actually needs:

- **English title and specs** (no Chinese text to copy into a translator)
- **USD wholesale prices** for every price tier and **every variant (SKU)**
- **Chargeable weight, volumetric weight and CBM**, ready to send to your freight forwarder
- **Cost before shipping**: goods + China domestic freight + your agent fee
- **Full landed cost per unit** when you add your own forwarder's rates (plus duty and VAT)

This repo has example inputs, real example outputs and ready-to-copy code for Python, Node.js, cURL
and AI agents (MCP). The tool itself runs on Apify:
**[apify.com/zeynallow/china-sourcing-calculator](https://apify.com/zeynallow/china-sourcing-calculator)**

> We never guess international shipping prices. They depend on your forwarder, volume and season.
> Without your rates you still get the exact weights and CBM your forwarder needs to quote you.

## Who it's for

- **Amazon FBA, Shopify and dropshipping sellers** checking margins before ordering samples
- **Sourcing agents** quoting clients fast with their own freight rates
- **Importers** comparing 1688 suppliers on delivered cost, not just ex-works price

## Example: what you get

Input (one product, shipping to Germany, 300 units, your own rates):

```json
{
  "products": ["https://detail.1688.com/offer/854163617743.html"],
  "destinationCountry": "DE",
  "quantity": 300,
  "agentFeePercent": 5,
  "dutyPercent": 12,
  "vatPercent": 19,
  "fallbackUnitWeightKg": "0.12",
  "shippingRates": {
    "air": { "perKg": 5.2, "min": 40 },
    "express": { "perKg": 8.5, "min": 25 },
    "EU": { "sea": { "perCbm": 180, "minCbm": 1 } }
  }
}
```

Output (shortened, full file in [`examples/`](examples/)):

```json
{
  "title": "Y2K Ruched Spaghetti Strap Cami Top Vest Women Inner Layer Sweet Style Sleeveless ...",
  "shipsFrom": "Shantou, Guangdong",
  "soldCount": 11275,
  "unitPriceUSDAtQuantity": 1.01,
  "skus": [
    { "nameEn": "Red > One Size 75-125 jin", "priceUSD": 1.01, "stock": 90064,
      "perUnitBeforeShippingUSD": 1.0663, "landedPerUnitUSD": { "method": "air", "usd": 2.24 } }
  ],
  "costBeforeShipping": { "goodsUSD": 304.31, "chinaDomesticFreightUSD": 0.37, "agentFeeUSD": 15.22,
                          "totalBeforeShippingUSD": 319.9, "perUnitBeforeShippingUSD": 1.0663 },
  "shippingOptions": [
    { "method": "air", "chargeableWeightKg": 36.0, "shippingCostUSD": 187.2,
      "landedCost": { "dutyUSD": 59.03, "vatUSD": 104.67, "totalUSD": 670.79, "perUnitUSD": 2.24 } },
    { "method": "sea", "cbm": null, "cbmSource": "unknown (seller published no dimensions)" }
  ],
  "cheapestOption": { "method": "air", "totalUSD": 670.79, "perUnitUSD": 2.24 },
  "exchangeRate": { "cnyPerUsd": 6.7038, "source": "ECB" }
}
```

The rates above are example numbers you would replace with your forwarder's. When the seller does not
publish dimensions, the tool says so instead of inventing a CBM.

| Example | Input | Output |
|---|---|---|
| Food storage bags to the US, 500 units, no rates (weights only) | [input](examples/01-food-bags-us-no-rates.input.json) | [output](examples/01-food-bags-us-no-rates.output.json) |
| Cami top to Germany, 300 units, your rates + duty + VAT | [input](examples/02-cami-top-de-with-rates.input.json) | [output](examples/02-cami-top-de-with-rates.output.json) |

## Run it

1. Open the tool on [Apify](https://apify.com/zeynallow/china-sourcing-calculator) and sign in (free plan works).
2. Paste 1688 links or offer IDs, pick your destination country and order quantity.
3. Optional: add agent fee, duty, VAT and your shipping rates.
4. Click **Start**, then export to JSON, CSV or Excel.

### Ready-made tasks

Start from a preset instead of filling the form yourself:

- [1688 product to English data & USD prices](https://apify.com/zeynallow/china-sourcing-calculator/examples/1688-product-english-usd-prices)
- [1688 chargeable weight & CBM calculator for freight quotes](https://apify.com/zeynallow/china-sourcing-calculator/examples/1688-chargeable-weight-cbm-calculator-for-freight-quotes)
- [1688 to Amazon FBA: price per variant in USD](https://apify.com/zeynallow/china-sourcing-calculator/examples/1688-to-amazon-fba-price-per-variant-in-usd)

### From code

You need an [Apify API token](https://console.apify.com/settings/integrations).

- Python: [`code/run.py`](code/run.py)
- Node.js: [`code/run.mjs`](code/run.mjs)
- cURL: [`code/run.sh`](code/run.sh)

Python in short:

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("zeynallow/china-sourcing-calculator").call(run_input={
    "products": ["https://detail.1688.com/offer/676743906283.html"],
    "destinationCountry": "US",
    "quantity": 500,
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["title"], item["unitPriceUSDAtQuantity"], item["shippingOptions"])
```

### From an AI agent (MCP)

Add the Apify MCP server with only this tool loaded:

```
https://mcp.apify.com?tools=zeynallow/china-sourcing-calculator
```

Then ask your agent things like *"What does this 1688 product cost per unit delivered to Germany at 300 units,
air freight at $5.2/kg?"*. Setup for Claude, Cursor, VS Code and others: [mcp.apify.com](https://mcp.apify.com).

### No-code

Works with Make, Zapier and n8n through their Apify integrations (Run Actor, then get dataset items).

## Your shipping rates format

Rates apply to every destination, a region or a single country (most specific wins):

```json
{
  "air":     { "perKg": 5.2, "min": 40 },
  "EU":      { "sea": { "perCbm": 180, "minCbm": 1 } },
  "US":      { "express": { "perKg": 8.5, "min": 25 } }
}
```

- `express` / `air`: `perKg` on chargeable weight (+ optional `min` in USD)
- `sea` / `rail`: `perCbm` (+ optional `minCbm`)
- Regions: `US`, `CA`, `UK`, `EU`, `AU`, `ME`, `CIS`, `ASIA`, `LATAM`, or any supported country code

## Pricing

Pay per product: you are charged only for products that were fetched and calculated successfully.
A small extra charge applies only when a product needs the browser fallback, and you can turn that off.
Current prices are on the [Apify page](https://apify.com/zeynallow/china-sourcing-calculator).

## Fair use

- Collects only public product data that a signed-out visitor can see. No personal data.
- Do not use it to source counterfeit goods or products that infringe brands or trademarks.
- Prices are what a signed-out visitor sees and can change; confirm with the supplier before ordering.

## FAQ

**Does it work without a 1688 account?** Yes. No login, no cookies.

**Why no default shipping price?** Freight rates vary too much by forwarder, volume and season. A guessed
number would be wrong for most people, so we give exact weights and CBM and let you add your real rates.

**How are titles translated?** A built-in e-commerce dictionary plus an offline translation model, free.
For marketing-grade English you can add your own OpenAI or Anthropic key.

**Taobao or JD.com?** On the roadmap, with keyword search. Open an issue to vote.

## Learn more

- [How to calculate the real landed cost of a 1688.com product (with a worked example)](https://dev.to/zeynallow/how-to-calculate-the-real-landed-cost-of-a-1688com-product-with-a-worked-example-17gp)

## Feedback

Found a product that doesn't parse, or want a field added? [Open an issue](../../issues) with the 1688 link.

---

About the examples: `02-cami-top-de-with-rates.output.json` is a real run exported from Apify on
2026-12-19 (ECB exchange rate). `01-food-bags-us-no-rates.output.json` was produced by the tool's own code from a
saved 1688 page with a fixed example rate (7.1 CNY/USD). Live runs always use the current exchange rate.
