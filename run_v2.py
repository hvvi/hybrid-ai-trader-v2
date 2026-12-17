"""Independent V2 daily paper-trading runner. Existing AI/algorithmic scripts remain untouched."""
import argparse
import json
from pathlib import Path
from datetime import datetime, timezone
from assets import enabled_assets
from market_data_v2 import history
from portfolio_v2 import load, save, equity
from trading_v2 import signal, execute

def run(path, log_path):
    p=load(path); prices={}; observations=[]
    for symbol, category in enabled_assets().items():
        try:
            frame=history(symbol)
            candle=str(frame.index[-1]); price=float(frame['Close'].iloc[-1]); prices[symbol]=price
            if symbol in p['positions']: p['positions'][symbol]['last_price']=price
            if p['last_processed'].get(symbol)==candle:
                observations.append({'symbol':symbol,'result':'SKIP: candle already processed'});continue
            action, reason=signal(frame)
            result=execute(p,symbol,category,action,price,prices,candle)
            p['last_processed'][symbol]=candle
            observations.append({'symbol':symbol,'category':category,'signal':action,'reason':reason,'result':result})
        except Exception as exc:
            observations.append({'symbol':symbol,'result':f'ERROR: {type(exc).__name__}: {exc}'})
    if not prices: raise RuntimeError('No valid quotes; portfolio not saved')
    p['equity_history'].append({'time':datetime.now(timezone.utc).isoformat(),'equity':round(equity(p,prices),6)})
    save(path,p)
    log=Path(log_path);log.parent.mkdir(parents=True,exist_ok=True)
    with log.open('a',encoding='utf-8') as f:
        f.write(json.dumps({'time':datetime.now(timezone.utc).isoformat(),'decisions':observations},ensure_ascii=False)+'\n')
    print(json.dumps({'equity':p['equity_history'][-1]['equity'],'cash':p['cash'],'decisions':observations},indent=2))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--portfolio',default='data/v2_paper_portfolio.json')
    parser.add_argument('--log',default='data/v2_decisions.jsonl')
    args=parser.parse_args();run(args.portfolio,args.log)
