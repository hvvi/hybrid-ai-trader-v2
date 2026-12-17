# Hybrid AI Trader 2.0: isolated multi-asset paper-trading prototype

This is a **standalone V2 prototype**, not a verified patch of the existing hvvi/hybrid-ai-trader repository. The original repo could not be fetched in this environment. **Do not replace existing files or workflows blindly.**

## What it does
- Configurable asset universe and category caps in `assets.py`.
- Yahoo Finance daily candles for crypto, stocks, ETFs, bond ETFs, and gold ETFs.
- Fractional **simulated** buys, simple spread/fee estimates, long-only EMA crossover signals, decision logs.
- Separate V2 paper portfolio starting at $100; never modifies legacy AI Trader or Algorithmic Trader state.
- No real broker connections or orders. No AI/Groq integration yet.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-v2.txt
python -m unittest discover -s tests -p 'test_v2.py'
python run_v2.py
```

Results: `data/v2_paper_portfolio.json` and `data/v2_decisions.jsonl`.

## GitHub Actions caveat
`v2-paper.yml` is manual-only by design. Its artifact is downloadable but **not automatically persisted to the next run**. To run scheduled simulations, add reliable state persistence first (e.g. a dedicated state branch, with appropriate permissions and concurrency protection). Do not enable the commented cron until that is done.

## Important limitations
- Prototype uses **daily** signals, not 4-hour signals.
- Equity valuations for assets whose quote fails use the last stored price and may be stale.
- Yahoo Finance is not a brokerage execution feed. Market calendars, stale quotes, corporate actions, taxes, actual spreads, and realistic execution need further modeling.
- For a full migration of the existing AI and algorithmic portfolios, provide the current repository files. Their saved histories must be preserved and migrated explicitly.
