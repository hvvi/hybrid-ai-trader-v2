"""Safe separate V2 paper portfolio; never edits legacy portfolio files."""
import json
import os
from pathlib import Path
from datetime import datetime, timezone

def now(): return datetime.now(timezone.utc).isoformat()
def new_portfolio(): return {'cash': 100.0, 'positions': {}, 'trades': [], 'equity_history': [], 'last_processed': {}, 'created_at': now()}
def load(path):
    path=Path(path)
    if not path.exists(): return new_portfolio()
    data=json.loads(path.read_text(encoding='utf-8'))
    required={'cash','positions','trades','equity_history','last_processed'}
    if not required.issubset(data): raise ValueError(f'Invalid V2 portfolio: {path}')
    return data
def save(path, data):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_suffix(path.suffix+'.tmp')
    temp.write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding='utf-8')
    os.replace(temp,path)
def equity(p, prices):
    return float(p['cash'])+sum(float(v['quantity'])*float(prices.get(k,v['last_price'])) for k,v in p['positions'].items())
