ASSETS={'crypto':{'enabled':True,'max_allocation':.30,'symbols':['BTC-USD','ETH-USD','SOL-USD']},'stocks':{'enabled':True,'max_allocation':.30,'symbols':['AAPL','MSFT','NVDA']},'etf':{'enabled':True,'max_allocation':.25,'symbols':['VOO','QQQ']},'bonds':{'enabled':True,'max_allocation':.10,'symbols':['BND','SGOV']},'gold':{'enabled':True,'max_allocation':.05,'symbols':['GLD']}}
MAX_POSITION_USD=25.0
MIN_ORDER_USD=2.0
FEE_RATE=.001
SPREAD_RATE=.001
def enabled_assets():
    active={s:k for k,v in ASSETS.items() if v['enabled'] for s in v['symbols']}
    if sum(v['max_allocation'] for v in ASSETS.values() if v['enabled'])>1.0000001:raise ValueError('Exposure limits exceed 100%')
    if len(active)!=sum(len(v['symbols']) for v in ASSETS.values() if v['enabled']):raise ValueError('Duplicate symbols')
    return active
