# Ecommerce Operations Report

- Generated at: 2026-06-14T09:49:09
- Total orders: 8
- Exception orders: 4
- Low stock SKUs: 3

## Order Status Summary

| Status | Count |
| --- | ---: |
| exception | 2 |
| paid | 4 |
| pending | 1 |
| shipped | 1 |

## Platform Summary

| Platform | Count |
| --- | ---: |
| Amazon | 3 |
| Shopify | 2 |
| TikTok | 1 |
| eBay | 2 |

## Orders Needing Attention

| OrderId | Platform | Country | Status | Payment | Warehouse | SKU | Qty |
| --- | --- | --- | --- | --- | --- | --- | ---: |
| SO10003 | eBay | DE | paid | unpaid | WH-SZ-02 | SKU-HUB-003 | 1 |
| SO10004 | TikTok | US | exception | paid | WH-SZ-01 | SKU-COVER-004 | 3 |
| SO10006 | Shopify | AU | pending | paid | WH-SZ-01 | SKU-DOCK-005 | 1 |
| SO10008 | eBay | FR | exception | paid | WH-SZ-02 | SKU-HUB-003 | 2 |

## Low Stock Items

| SKU | Warehouse | Product | Available | Safety Stock | Gap |
| --- | --- | --- | ---: | ---: | ---: |
| SKU-CABLE-002 | WH-SZ-01 | USB Cable | 18 | 40 | 22 |
| SKU-HUB-003 | WH-SZ-02 | USB Hub | 9 | 20 | 11 |
| SKU-DOCK-005 | WH-SZ-01 | Docking Station | 6 | 15 | 9 |

## Operations Notes

- Confirm unpaid or pending orders before warehouse fulfillment.
- Prioritize replenishment for SKUs below safety stock.
- In a real WMS/OMS environment, replace CSV input with SQL queries or API calls.
