import json,os
from pathlib import Path
from datetime import datetime,timezone
def new_portfolio():return {'cash':100.0,'positions':{},'trades':[],'equity_history':[],'last_processed':{},'created_at':datetime.now(timezone.utc).isoformat()}
def load(path):
    p=Path(path)
    if not p.exists():return new_portfolio()
    data=json.loads(p.read_text())
    if not {'cash','positions','trades','equity_history','last_processed'}.issubset(data):raise ValueError('Invalid portfolio')
    return data
def save(path,data):
    p=Path(path);p.parent.mkdir(parents=True,exist_ok=True);t=p.with_suffix('.tmp');t.write_text(json.dumps(data,indent=2));os.replace(t,p)
def equity(p,prices):return float(p['cash'])+sum(float(v['quantity'])*float(prices.get(k,v['last_price'])) for k,v in p['positions'].items())
