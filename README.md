# BTCUSDT 4H Algorithmic Trading Strategy
### Python | Delta Exchange Global | Quantitative Strategy Research | Backtesting

A rule-based BTCUSDT trading strategy developed in Python and evaluated against approximately five years of historical 4-hour market data.

This project explores how a simple candle-momentum signal, systematic trade execution, fixed risk-to-reward rules, and realistic trading-cost assumptions perform across different Bitcoin market conditions.

The project includes a historical backtest, detailed trade-level records, performance analysis, and a modular Python bot implementation for Delta Exchange API integration.

## Project Highlights

- BTCUSDT perpetual futures strategy
- 4-hour OHLC candle analysis
- Python-based signal generation
- Fixed 1:2 risk-to-reward framework
- Rule-based stop-loss and take-profit placement
- Historical trade-by-trade backtesting
- Trading fee, slippage, funding, and liquidation-cost estimates
- Performance analysis across yearly, monthly, BUY, and SELL trades
- Modular bot architecture with API integration
- Telegram trade-alert functionality
- Dynamic position sizing implemented separately in the bot

## Trading Strategy

The strategy uses candle-body momentum to identify potential trading opportunities.

### Entry Conditions

A candle qualifies when:

`Candle Body % = |Close - Open| / Open × 100`

The candle body percentage must be:

- Greater than 1%
- Less than 3%

**BUY Signal**
- Qualifying bullish candle
- Entry at the next 4-hour candle open
- Stop-loss at the signal candle low
- Take-profit based on a 1:2 risk-to-reward ratio

**SELL Signal**
- Qualifying bearish candle
- Entry at the next 4-hour candle open
- Stop-loss at the signal candle high
- Take-profit based on a 1:2 risk-to-reward ratio

### Backtesting Configuration

| Parameter | Value |
|---|---|
| Market | BTCUSDT |
| Exchange Model | Delta Exchange Global |
| Instrument | BTCUSDT Perpetual |
| Timeframe | 4 Hours |
| Historical Period | Dec 2021 – Dec 2026 |
| Starting Capital | $1,000 |
| Position Size | Fixed 0.04 BTC |
| Risk-to-Reward | 1:2 |
| Leverage Model | 10x Isolated Margin Approximation |
| Entry | Next candle open |
| Stop Loss | Signal candle high / low |
| Overlapping Trades | Allowed |
| Same-Candle SL/TP | Stop-loss assumed first |

## Historical Backtest Results

Results reported by the uploaded Excel backtest:

| Metric | Result |
|---|---:|
| Historical Candles | 10,956 |
| Qualifying Signals | 2,064 |
| Closed Trades | 2,062 |
| Winning Trades | 739 |
| Losing Trades | 1,323 |
| Win Rate | 35.84% |
| Adjusted Gross P&L | $8,465.77 |
| Estimated Total Trading Costs | $995.18 |
| Adjusted Net P&L | $7,470.59 |
| Average Adjusted Net P&L / Trade | $3.62 |
| Adjusted Profit Factor | 1.1233 |
| Estimated Liquidations | 2 |

**Interpretation**

The strategy was profitable in the workbook's modeled historical scenario despite a win rate below 40%, reflecting the use of a 1:2 reward-to-risk structure.

The results also show that trading costs, adverse execution assumptions, and margin exposure materially affect strategy performance. Profitability alone does not establish that the strategy is suitable for live trading.

## Risk Management and Execution Assumptions

The backtest incorporates the following modeled assumptions:

- 0.01% taker fee per side
- 0.02% adverse slippage per order
- Funding-cost proxy of 0.01% per 8-hour settlement
- 10x isolated-margin approximation
- 10% initial margin
- 0.5% maintenance margin
- Estimated liquidation penalty
- Stop-loss priority when both SL and TP are reached within the same candle
- Gap handling based on the candle open

These assumptions are intended to make the backtest more informative than a simple fee-free candle simulation.

## Important Backtesting Limitations

This is a historical simulation, not a verified exchange execution replay.

- Actual historical funding-rate data was not included; funding is modeled using a fixed proxy.
- Historical mark-price data and continuous account-level margin data were not supplied.
- Liquidation is approximated using 4-hour candle wicks rather than Delta Exchange's exact liquidation engine.
- Slippage is modeled and may differ from actual market execution.
- Overlapping positions are allowed without an aggregate portfolio risk cap.
- The reported maximum drawdown of −106.98% highlights significant account-level risk and indicates that the modeled strategy is not ready for live deployment without further risk controls.
- Backtest results may be affected by assumptions, market conditions, and execution limitations.

**The results are not a guarantee of future profitability.**

## Project Structure

```text
Delta-BTC-4H-Trading-Bot/
│
├── main.py
├── config.py
├── delta_api.py
├── market_data.py
├── strategy.py
├── risk_manager.py
├── order_manager.py
├── position_manager.py
├── telegram_alerts.py
├── trade_logger.py
├── requirements.txt
├── .env
├── .gitignore
│
└── BTCUSDT_DELTA_GLOBAL_10X_REALISTIC_BACKTEST.xlsx
```

## Technologies Used

- Python
- Pandas
- Requests
- REST API integration
- Historical OHLC data analysis
- Algorithmic trading logic
- Backtesting and trade-performance analytics
- Excel-based reporting

## Research and Development Goals

Future improvements include:

- Historical funding-rate integration
- Exchange mark-price-based liquidation replay
- Portfolio-level risk limits
- More accurate account equity and margin simulation
- Walk-forward testing
- Parameter sensitivity analysis
- Out-of-sample testing
- Improved live order verification and execution safety
- Automated monitoring and performance reporting


