// Run 1688 Sourcing Calculator from Node.js
// npm install apify-client
// APIFY_TOKEN=... node run.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    products: ['https://detail.1688.com/offer/676743906283.html'],
    destinationCountry: 'US',
    quantity: 500,
    // shippingRates: { air: { perKg: 5.2, min: 40 }, sea: { perCbm: 180 } },
};

const run = await client.actor('zeynallow/china-sourcing-calculator').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();

for (const item of items) {
    console.log(item.title);
    console.log('  USD/unit:', item.unitPriceUSDAtQuantity);
    console.log('  shipping:', item.shippingOptions);
    console.log('  cheapest landed:', item.cheapestOption);
}
