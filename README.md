# Festive Stock Planner

A free web tool that helps small online sellers in India decide **how much stock to order before Big Billion Days, Great Indian Festival and Diwali, and when to order it**.

It has two parts:

1. **Demand explorer.** Five years of weekly Google Trends data (Dec 2021 to Dec 2026) for 19 product categories, showing how demand jumps in the sale weeks and in the run-up to Diwali.
2. **Stock planner.** A seller enters their normal weekly sales, cost, price, current stock and supplier lead time. The planner simulates 4,000 festive seasons, each built from one of the five real seasons in the data, and recommends the order size that maximises expected profit, the order-by date and the chance of selling out.

## Key findings from the data

- **Gift hampers** have the biggest jump: about 2.9× normal in Diwali week, well after the big sales end.
- **Kurtas** jump the most in the sale weeks themselves (about 1.7×), then climb to 2.1× until Diwali.
- **Smartphones, earbuds and laptops** spike in the sale weeks, then fall *below* normal until Diwali, because buyers who waited for a deal have already bought.
- **Toys** don't rise at all during the festive season.

## How it works

- **Normal level:** the median of the 12 weeks ending a month before each sale (roughly June to August).
- **Jumps:** sale weeks (first two weeks), sale end to Diwali, and peak week, each divided by normal. Each category's headline number is the median across five seasons (2022–2026).
- **Data cleaning:** three terms (smartwatch, sneakers, lehenga) were dropped because they show identical multi-week jumps of up to 15× at the same weeks, which points to a Google data glitch. Two glitch weeks in Feb 2026 for home décor, toys and cookware were smoothed.
- **Planner model:** the newsvendor model from operations research. The best stock level is where the chance of selling out equals `overage cost / (overage cost + underage cost)`. Demand is simulated with Monte Carlo: each run bootstraps a real season, adds a small random nudge, and draws weekly sales from a gamma distribution with the variability the seller chooses.

## Files

| File | What it is |
|---|---|
| `index.html` | The whole website: one file, no build step needed to run it |
| `data/trends_raw.json` | Raw weekly Google Trends values for 22 terms |
| `data/site_data.json` | Cleaned data and computed jumps used by the site |
| `scripts/fetch_trends.js` | Pulls the raw data from Google Trends (run in the browser console) |
| `scripts/build.py` | Cleans the data, computes the jumps and rebuilds `index.html` from `scripts/template.html` |

To rebuild after changing the data: `python3 scripts/build.py`

## Limits

Search interest isn't sales: it shows when and how much people look. The planner lets sellers adjust for this, or use their own past sales instead. It covers one order before the season, not restocking during it.

## Sources

Google Trends (India); sale dates from Flipkart announcements reported by FoneArena, Business Standard and Beebom; Diwali dates from Drik Panchang; market size from Redseer Strategy Consultants. Full links are on the site's "How it works" section.

Built by Samarth Agarwal.
