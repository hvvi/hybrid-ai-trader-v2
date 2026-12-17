from assets import ASSETS,MAX_POSITION_USD,MIN_ORDER_USD,FEE_RATE,SPREAD_RATE
from portfolio_v2 import equity
def execute(p,symbol,category,action,price,prices,date):
    if price<=0:return 'REJECT: invalid price'
    pos=p['positions'];existing=pos.get(symbol)
    if action=='SELL':
        if not existing:return 'HOLD: no position'
        qty=float(existing['quantity']);proceeds=qty*price*(1-SPREAD_RATE/2)*(1-FEE_RATE)
        p['cash']+=proceeds;del pos[symbol];p['trades'].append({'time':date,'symbol':symbol,'action':'SELL','quantity':qty,'net_usd':round(proceeds,6)})
        return f'SELL: ${proceeds:.2f}'
    if action!='BUY':return 'HOLD: no buy signal'
    if existing:return 'REJECT: already owned'
    total=equity(p,prices)
    invested=sum(float(v['quantity'])*float(prices.get(k,v['last_price'])) for k,v in pos.items() if v['category']==category)
    room=max(0,total*ASSETS[category]['max_allocation']-invested)
    budget=min(MAX_POSITION_USD,room,float(p['cash'])/(1+FEE_RATE))
    if budget<MIN_ORDER_USD:return f'REJECT: category/cash cap ${budget:.2f}'
    qty=budget/(price*(1+SPREAD_RATE/2));fee=budget*FEE_RATE;p['cash']-=budget+fee
    pos[symbol]={'quantity':qty,'entry_price':price*(1+SPREAD_RATE/2),'last_price':price,'category':category}
    p['trades'].append({'time':date,'symbol':symbol,'action':'BUY','quantity':qty,'gross_usd':round(budget,6),'fee_usd':round(fee,6)})
    return f'BUY: ${budget:.2f}'
