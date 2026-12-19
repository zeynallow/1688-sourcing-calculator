"""Run 1688 Sourcing Calculator from Python.

pip install apify-client
export APIFY_TOKEN=...   (https://console.apify.com/settings/integrations)
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "products": [
        "https://detail.1688.com/offer/676743906283.html",
        "854163617743",  # a bare offer ID works too
    ],
    "destinationCountry": "US",
    "quantity": 500,
    # Optional: your forwarder's rates for the full landed cost
    # "shippingRates": {"air": {"perKg": 5.2, "min": 40}, "sea": {"perCbm": 180}},
}

run = client.actor("zeynallow/china-sourcing-calculator").call(run_input=run_input)

for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item.get("title"))
    print("  USD/unit at quantity:", item.get("unitPriceUSDAtQuantity"))
    print("  cost before shipping:", json.dumps(item.get("costBeforeShipping")))
    for opt in item.get("shippingOptions", []):
        print("  ", opt["method"], "chargeable kg:", opt.get("chargeableWeightKg"), "CBM:", opt.get("cbm"))
    print("  cheapest landed:", item.get("cheapestOption"))
