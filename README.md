The dollar lost 7% of its value against other currencies in 2025, its worst year since 2007, though 2017 was close behind. In 2026, up to 18 December, it won back 5%. This dataset has the Federal Reserve's dollar indexes for every business day since January 2006.

A dollar index sums up many exchange rates in one number. The Fed weighs each currency by how much the United States trades with that country, so the euro, the Mexican peso, the Canadian dollar and the Chinese yuan count most.

## What stands out

- **The peak was 130 on 13 January 2025.** The dollar was then 52% stronger than at its low of July 2011.
- **It fell for a year**, to 117 on 29 January 2026, the lowest since July 2023.
- **It rose 7% from there to 18 December 2026.**
- **The swings were bigger against rich countries' currencies.** Against those the dollar fell 8% in 2025, a little less than in 2017, and rose 7% in 2026. Against emerging economies' currencies it fell 6% and rose 3%.

## Data

- `data/daily.csv`: one row per business day, with the broad index and separate ones for advanced and emerging economies. January 2006 = 100. Higher means a stronger dollar.

## Caveats

- **This is not the DXY.** [The index traders usually quote](https://www.ice.com/publicdocs/ICE_USDX_Brochure.pdf) covers six currencies, more than half of it the euro, with weights that date from 1973 and changed only when the euro arrived. This one is wider and follows today's trade.
- **History moves a little.** The Fed updates the weights about once a year, and past values can change slightly.
- **Not adjusted for inflation.** For that, by country, see [effective exchange rates](https://datahub.io/core/effective-exchange-rates).
- **Yearly changes compare the last business day of each year.** The 2026 figures here run to 18 December.
- **For single currencies**, see [exchange rates](https://datahub.io/core/exchange-rates).

## Source and licence

Federal Reserve Board, [H.10 Foreign Exchange Rates, dollar indexes](https://www.federalreserve.gov/releases/h10/summary/), retrieved 26 December 2026. In the [public domain](https://www.federalreserve.gov/disclaimer.htm); the Board asks to be cited. We renamed the columns and left out holidays.

## Upkeep

Updated weekly: the Fed publishes the past week's daily values on Monday, or on Tuesday after a holiday, and a job fetches and checks them. Figures quoted here and in the chart text are as of 18 December 2026.
