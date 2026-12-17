"""Daily long-only paper strategy with transparent rejection logs."""
from assets import ASSETS, MAX_POSITION_USD, MIN_ORDER_USD, FEE_RATE, SPREAD_RATE
from portfolio_v2 import equity

def signal(frame):
    close=frame['Close'].astype(float)
    fast=close.ewm(span=12,adjust=False).mean().iloc[-1]
    slow=close.ewm(span=26,adjust=False).mean().iloc[-1]
    prev_fast=close.ewm(span=12,adjust=False).mean().iloc[-2]
    prev_slow=close.ewm(span=26,adjust=False).mean().iloc[-2]
    if fast > slow and prev_fast <= prev_slow: return 'BUY', 'EMA bullish crossover'
    if fast < slow and prev_fast >= prev_slow: return 'SELL', 'EMA bearish crossover'
    return 'HOLD', f'No crossover; EMA12={fast:.4f}, EMA26={slow:.4f}'

def execute(p, symbol, category, action, price, prices, date):
    if price <= 0: return 'REJECT: invalid price'
    positions=p['positions']; existing=positions.get(symbol)
    total=equity(p,prices)
    if action=='SELL':
        if not existing: return 'HOLD: no position to sell'
        qty=float(existing['quantity']); proceeds=qty*price*(1-SPREAD_RATE/2)*(1-FEE_RATE)
        p['cash']+=proceeds; del positions[symbol]
        p['trades'].append({'time':date,'symbol':symbol,'action':'SELL','quantity':qty,'net_usd':round(proceeds,6)})
        return f'SELL: ${proceeds:.2f}'
    if action!='BUY': return 'HOLD: no buy signal'
    if existing: return 'REJECT: position already open'
    cat=ASSETS[category]
    invested=sum(float(v['quantity'])*float(prices.get(k,v['last_price'])) for k,v in positions.items() if v['category']==category)
    room=max(0.0,total*cat['max_allocation']-invested)
    budget=min(MAX_POSITION_USD,room,float(p['cash'])/(1+FEE_RATE))
    if budget < MIN_ORDER_USD: return f'REJECT: category/cash cap (available ${budget:.2f})'
    buy_price=price*(1+SPREAD_RATE/2); qty=budget/buy_price
    fee=budget*FEE_RATE
    p['cash']-=budget+fee
    positions[symbol]={'quantity':qty,'entry_price':buy_price,'last_price':price,'category':category}
    p['trades'].append({'time':date,'symbol':symbol,'action':'BUY','quantity':qty,'gross_usd':round(budget,6),'fee_usd':round(fee,6)})
    return f'BUY: ${budget:.2f}'
