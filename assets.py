"""Allowed assets and category exposure limits. No trade execution here."""
ASSETS = {
    "crypto": {"enabled": True, "max_allocation": 0.30, "symbols": ["BTC-USD", "ETH-USD", "SOL-USD"]},
    "stocks": {"enabled": True, "max_allocation": 0.30, "symbols": ["AAPL", "MSFT", "NVDA"]},
    "etf": {"enabled": True, "max_allocation": 0.25, "symbols": ["VOO", "QQQ"]},
    "bonds": {"enabled": True, "max_allocation": 0.10, "symbols": ["BND", "SGOV"]},
    "gold": {"enabled": True, "max_allocation": 0.05, "symbols": ["GLD"]},
}
MAX_POSITION_USD = 25.0
FEE_RATE = 0.001
SPREAD_RATE = 0.001
MIN_ORDER_USD = 2.0

def validate_assets():
    total = sum(v['max_allocation'] for v in ASSETS.values() if v['enabled'])
    if total > 1.0000001: raise ValueError('Category allocations exceed 100%')
    seen=set()
    for name, category in ASSETS.items():
        if not 0 <= category['max_allocation'] <= 1: raise ValueError(name)
        for symbol in category['symbols']:
            if symbol in seen: raise ValueError(f'Duplicate ticker: {symbol}')
            seen.add(symbol)

def enabled_assets():
    validate_assets()
    return {symbol: name for name, cat in ASSETS.items() if cat['enabled'] for symbol in cat['symbols']}
