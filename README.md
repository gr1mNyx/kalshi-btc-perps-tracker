# Kalshi BTC Perps Excel Tracker

A read-only Kalshi perpetual-futures market-data bridge for **desktop Excel on macOS and Windows**, with entry simulation, backtesting, and a trading journal.

## Quick start

1. Install Python 3 and desktop Microsoft Excel.
2. Install the dependency: `python -m pip install -r requirements.txt` (on some Macs use `python3`).
3. Open `Kalshi_BTC_Perps_Mac_Windows_Live.xlsx` in Excel.
4. On **Setup**, replace `ENTER_EXACT_BTC_PERPS_TICKER` in cell **B4** with your exact Kalshi BTC perps ticker.
5. In the same folder, run `python kalshi_cross_platform_live.py` (or `python3` on Mac).
6. Watch **Live Quotes!K2** for connection status and **Live Quotes!E2** for the BTC-equivalent quote.

The feed polls the official Kalshi perps **GET** market endpoint every 15 seconds by default. Change the interval with `--seconds 60`. Press Ctrl+C to stop.

## Safety and limitations

- **No order placement** and no account credentials stored.
- Kalshi API access and an exact margin-market ticker are required; connection has not been verified against a live account.
- A live quote is **not** an executable price. Price conversion depends on contract size and underlying multiplier.
- REST polling is near-real-time, not a tick-by-tick WebSocket stream.
- This script requires Excel desktop and a running Python process. Excel web is not supported.
- Entry simulation and backtesting are illustrative, excluding important execution and liquidation risks. Confirm actual contract sizing, funding, margin and fees with Kalshi.
- Avoid committing personal trades, account exports, credentials, private keys, or real account data.

## Project tracking

Use GitHub Issues for bugs and improvements. See [ROADMAP.md](ROADMAP.md) for proposed milestones and [CONTRIBUTING.md](CONTRIBUTING.md) for the workflow.

## References

- [Kalshi Perps API](https://docs.kalshi.com/margin)
- [Kalshi market endpoint](https://docs.kalshi.com/margin-rest/market/get-market)
- [xlwings](https://docs.xlwings.org/en/stable/quickstart.html)
