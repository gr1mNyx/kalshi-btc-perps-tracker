# Project roadmap

## Milestone 1: Reliable read-only market data
- [ ] Confirm exact BTC perpetual ticker and access in demo and production.
- [ ] Verify price conversion against Kalshi contract specifications.
- [ ] Improve API error reporting, retry/backoff, and stale-quote indication.
- [ ] Test open-workbook updates on macOS and Windows.

## Milestone 2: Safer paper testing
- [ ] Separate simulated entries from actual fills.
- [ ] Add spread, slippage, fee, funding, and margin assumptions.
- [ ] Add timestamped paper-trade snapshots and risk-limit alerts.

## Milestone 3: Reproducible research
- [ ] Import historical BTC OHLC data with provenance.
- [ ] Add out-of-sample backtests and drawdown/expectancy metrics.
- [ ] Add automated unit tests for price conversion and formulas.

No automatic real-money execution is planned.
