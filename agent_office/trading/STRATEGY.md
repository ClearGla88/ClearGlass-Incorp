# Paper trading strategy, v1

Status: **PAPER ONLY.** Real capital allocated: $0. No code in this folder can place an order.

Owner: Trading Analyst agent. Veto: Finance/Risk agent. Approver: SIR.

## Why this track exists

It's research, not income. It goes live only if all four of these are true:

1. The gate in `paper_engine.py report` says PASS.
2. SIR approves in writing the exact capital, platform and start date.
3. The platform is registered with Canadian securities regulators on the day of approval.
4. A tax professional has said how gains will be taxed. The CRA can treat frequent trading as business income. TAX VERIFICATION REQUIRED.

## Instruments and data

| Item | Setting | Label |
|---|---|---|
| Instruments | BTC_USD, ETH_USD spot, long only | Choice |
| Data | Crypto.com Exchange public candles, through the market-data tool connected to this office | VERIFIED: first pull 2026-11-30, 50 x 4h bars each, saved in `data/` |
| Bar size | 4 hours, UTC. Signals use completed bars only; the bar still forming is dropped | Choice |
| Platform registration | Crypto.com Canada (Foris DAX) received restricted dealer registration on 2025-05-08, per the OSC's crypto businesses list | VERIFIED as of that list. Re-check before any live use: [OSC registered platforms](https://www.osc.ca/en/industry/registration-and-compliance/registered-crypto-asset-trading-platforms) |
| Paper account | 1,000 USD notional, since both instruments are USD-priced | ASSUMPTION (default) |

The daily feed returns only 15 bars, too few for a 20-bar breakout. The 4-hour feed returns 50, which is why the bar size is 4 hours. It also produces more trades, so the 30-trade minimum arrives sooner.

## Rules

| Rule | Value |
|---|---|
| Entry signal | Completed bar closes above the highest high of the previous 20 bars AND above the 40-bar simple moving average of closes |
| Paper entry price | Signal bar close (recorded; the next bar's open is logged as a check) |
| Stop | Entry minus 2 x ATR(14) |
| Target | Entry plus 4 x ATR(14) |
| Time stop | Exit after 30 bars (5 days) if neither stop nor target is hit |
| Size | Loss at the stop, fees and slippage included, is at most 1% of paper equity |
| Leverage | None. Size is also capped by available cash |
| Positions | One per instrument, two at most |
| Daily stop | No new entries for the rest of the UTC day after a 3% realized loss |
| Weekly stop | No new entries until Monday 00:00 UTC after a 6% realized loss in the ISO week |
| Fees | 0.50% per side, the highest entry-tier taker rate on Crypto.com's published schedule ([fees page](https://crypto.com/exchange-pro/en-CA/document/fees-limits)). A newer announcement says fees start at 0.075% ([announcement](https://crypto.com/product-news/crypto-com-exchange-reduces-trading-fees-by-up-to-80)). The conservative figure stays until the live fee page is checked |
| Slippage | 0.05% per side. ASSUMPTION |

The 1% cap, both loss stops, the no-leverage cap and the one-per-instrument rule are enforced in code and covered by tests in `../tests/test_paper_engine.py`.

## Costs

Worked from the 2026-11-30 08:00 UTC bar:

| | BTC_USD | ETH_USD |
|---|---|---|
| Close | 59,640.39 | 1,662.65 |
| Stop distance | 2.87% | 3.20% |
| Target distance | 5.75% | 6.40% |
| Loss at stop, costs included | 3.96% of notional | 4.28% of notional |
| Share of that loss that is fees and slippage | 27.4% | 25.3% |
| Net reward-to-risk at target | 1.17 | 1.23 |
| Win rate needed to break even | 46.2% | 44.9% |

At entry-tier fees, about a quarter of every losing trade is cost. A simple breakout system has no edge of its own. The paper period exists to measure whether this one has one after costs. **No result is expected or promised.**

## Go / no-go gate

Run `python3 paper_engine.py report --started-at 2026-11-30T08:17:14Z --now <UTC now>`.

| Check | Threshold |
|---|---|
| Time in paper | At least 30 days |
| Closed trades | At least 30 |
| Mean R, 95% bootstrap lower bound | Above 0 |
| Profit factor after fees | At least 1.2 |
| Max drawdown | At most 10% |
| Rule breaches | Zero |

The verdict is NOT YET until both minimums are met, then PASS or FAIL. A FAIL stops the track. The next version is a new paper test with a new start date. Rules are never edited mid-test.

## Daily routine (Trading Analyst)

1. Pull 4h candles for each instrument and overwrite `data/<INSTRUMENT>_4h.csv`.
2. Run `python3 paper_engine.py scan --now <UTC now>`. Every scan is appended to `scan_log.csv`.
3. If there's a signal, log the paper entry with `open`, and the thesis is the scan line. Paper entries move no money.
4. For open positions, check the bars since entry. Close with `close --reason stop|target|time` at the first level hit.
5. Weekly, paste `report` output into the KPI sheet.

## Log so far

| Scan (UTC) | BTC_USD | ETH_USD |
|---|---|---|
| 2026-11-30 08:17 | No trade: close 59,640.39 is below the 40-bar SMA of 60,006.25 | No trade: close 1,662.65 is below the 40-bar SMA of 1,675.36 |

Paper equity 1,000.00 USD. Trades: 0. Verdict: NOT YET.
