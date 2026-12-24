[Beranda](https://solusindotama.com)   [Blog](/blog/)   [Layanan](https://solusindotama.com/#services)   [Kontak](https://solusindotama.com/#contact)   [Konsultasi Gratis](https://solusindotama.com/#contact)

eCommerce25 Desember 2026

# Shopee and Tokopedia into Zoho: one stock figure, books that match

How to connect marketplace orders, stock and payouts to Zoho Inventory and Zoho Books in Indonesia.

## The problem is not only stock

Admins open two dashboards, copy orders and update stock one item at a time. At month end, finance receives payouts that do not equal sales because marketplace fees and tax have already been deducted.

| Symptom | Effect
| Stock updated by hand | The same item can be sold twice
| Orders retyped | Wrong SKU, quantity or price
| Payouts booked as sales | Revenue, fees and tax get mixed

## What Zoho offers today

Zoho Inventory has  [built-in sales channel integrations](https://www.zoho.com/ca/inventory/help/integrations/sales-channel.html)  for channels such as Amazon, eBay, Etsy and Shopify. In the documentation we checked (25 December 2026), Shopee and Tokopedia are not listed. Both are connected through a third-party connector or an API integration.

For Tokopedia there is an important change:  [the Tokopedia Open API has been terminated](https://partner.tiktokshop.com/docv2/page/vh1mgiuw)  and integrations moved to TikTok Shop Partner Center, with a migration deadline of 30 September 2025. Check any older integration that still relies on the Tokopedia API. Shopee uses the  [Shopee Open Platform](https://open.shopee.com) , which requires app registration and per-shop authorisation.

## The architecture we suggest

Zoho Inventory is the only source of the stock figure. Zoho Books receives the financial transactions. A connecting layer in front talks to each marketplace.Marketplace to Zoho integration flow

### Three routes

| Route | Fits when | Watch out for
| File import from Seller Center | Volume is small and you want a quick start | Stock does not sync automatically
| Connector or omnichannel app | Standard process, fast go-live | Confirm support for Shopee and Tokopedia Indonesia, including payout data
| Custom API integration | Many SKUs, bundles, several warehouses, own rules | Needs maintenance when APIs change

### Which data moves where

| Data | Direction | In Zoho
| Products and SKUs | Mapped once, then maintained | Items in Inventory
| New and cancelled orders | Marketplace to Zoho | Sales Order
| Available stock | Zoho to marketplace | Stock per warehouse
| Shipment and tracking | Both ways, depending on courier service | Package and Shipment
| Returns | Marketplace to Zoho | Sales Return and Credit Note
| Payouts and deductions | Marketplace to Zoho | Payments and expenses in Books

## Booking payouts in Zoho Books

Record the sale at its gross value, not at the cash received. Book each deduction on its own, and treat the marketplace balance as a clearing account until you withdraw it to the bank.Illustration for one order without VAT. Confirm the treatment with your tax adviser.

On PPh 22. According to the  [Directorate General of Taxes](https://www.pajak.go.id/en/press-releases/pemungutan-pph-pasal-22-melalui-marketplace-mulai-dilaksanakan-1-oktober-2026) , since 1 October 2026 appointed marketplaces, including Shopee and Tokopedia, collect 0.5% of gross turnover (excluding VAT and luxury goods sales tax). The amount can be credited against the current year or count towards final income tax. Individual taxpayers with annual turnover up to IDR 500 million are exempt once they file the required statement. The start date moved more than once; see also  [the Director General’s remarks on DDTCNews](https://news.ddtc.co.id/berita/nasional/1824132/djp-segera-ungkap-realisasi-pph-22-marketplace-akhir-november)  (Indonesian).

## Size the API capacity before you build

The  [Zoho Inventory API](https://www.zoho.com/inventory/api/v1/introduction/)  allows 100 requests per minute per organisation. The daily limit depends on the plan:

| Plan | Requests per day
| Free | 1,000
| Standard | 2,000
| Professional | 5,000
| Premium / Enterprise | 10,000

As an illustration: if one order takes 4 API calls, the Professional plan handles about 1,250 orders a day, before any stock sync calls. Check campaign-day peaks, queue requests and send only stock changes.

## Data security

- Request only the API permissions you use, and store tokens encrypted, never in a spreadsheet.
- Keep only the buyer data you need. Follow platform rules and Indonesia’s Personal Data Protection Law.
- Log every sync so differences can be traced.
- Limit who can change SKU and account mappings.

## Start in 4 steps

- Clean up SKUs: one code per product in Zoho and in every shop, including bundle rules.
- Choose the source warehouse and a safety stock for marketplaces.
- Pilot one shop with a few SKUs. Reconcile orders, stock and payouts over one payout cycle.
- Add the second shop, then switch on automated bookkeeping once differences can be explained.

## Frequently asked questionsWill stock sync instantly?

It depends on the connector, API limits and campaign load. Keep a safety stock.Is Zoho Books alone enough?

For bookkeeping, yes. For multi-warehouse stock, shipments and sales channels, Zoho Inventory fits better.Must every order become an invoice?

Not always. A daily summary per shop is an option at high volume, as long as tax invoice and audit needs are met.What about TikTok Shop?

Tokopedia and TikTok Shop share the same Partner Center, so design for both at once.

## Want marketplace stock and books in order?

The first consultation is free. We map your shops, SKUs, order volume and accounts. [Book a free consultation](https://solusindotama.com/#contact)

marketing@sttindo.com

[

M](https://solusindotama.com/about/muljo-witono/)

[Muljo Witono](https://solusindotama.com/about/muljo-witono/)

CEO, PT Solusindo Total Teknikatama · 9 Years Zoho Implementation · ZOHO Authorized Partner Indonesia

Muljo leads PT Solusindo Total Teknikatama, a Zoho Authorized Partner based in Jakarta. With 9 years implementing Zoho CRM, Books, Analytics, Desk, and One for Indonesian enterprises, he specialises in end-to-end digital transformation for mid-market companies.

[← Kembali ke Blog](/blog/)   [Beranda Solusindo →](https://solusindotama.com)

© 2026 PT Solusindo Total Teknikatama  [← Semua Artikel](/blog/)
