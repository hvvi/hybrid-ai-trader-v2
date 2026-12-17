# Hybrid AI Trader V2.1 - paper trading

Two independent portfolios (Algorithmic Trader and AI Trader), each starts at $100 if missing. Existing `data/v2_paper_portfolio.json` is retained; do not delete it. No real trading.

## Setup
1. Upload these files over the V2 repo, preserving `data/` already in GitHub. Keep the existing `.gitignore` and `assets.py`.
2. In GitHub Settings > Secrets and variables > Actions, create repository secret `GROQ_API_KEY` with your Groq key. Do not commit the key.
3. Run workflow manually and inspect Actions logs and `data/v2_comparison.md`.
4. Daily cron at 02:23 UTC is enabled; GitHub may delay scheduled runs. Only completed UTC daily candles are used. Stocks/ETFs may have older candles on weekends/holidays.
5. Pip cache uses requirements-v2.txt. Both portfolio files, log and comparison are committed to main.

## Strategy
Algorithmic: buy on confirmed uptrend (EMA12 > EMA26, close > EMA12, positive 5-day momentum), not just the crossover; sell when EMA12 < EMA26 or close < EMA26. AI: Groq GPT OSS 120B BUY/SELL/HOLD from 10 closes and EMA features; API failure -> HOLD. Both use the existing category caps and simulated spread/fee.

## Cautions
This is a standalone V2 extension, not an integration with the original legacy crypto bot. No real orders. No forward-looking backtest. Current runner uses daily data and the prior completed UTC date, but does not model exchange-specific calendar cutoffs or execution slippage precisely. AI calls may cost money. On missing secret, AI stays in cash; after adding secret, the next run can process the last completed candle. If an API fails mid-run, the affected symbol can be retried on next run.

## Local tests
`python -m pip install -r requirements-v2.txt` then `python -m unittest discover -s tests -p 'test_*.py'`.
