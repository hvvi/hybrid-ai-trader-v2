"""Two independent $100 paper portfolios, daily closed-candle processing."""
import argparse,json
from datetime import datetime,timezone
from pathlib import Path
from assets import enabled_assets
from market_data_v2 import history
from portfolio_v2 import load,save,equity
from trading_v2 import execute
from strategy_v2 import signal as algo_signal
from ai_v2 import signal as ai_signal

def run():
    parser=argparse.ArgumentParser();parser.add_argument('--data-dir',default='data');args=parser.parse_args()
    directory=Path(args.data_dir);directory.mkdir(parents=True,exist_ok=True)
    paths={'Algorithmic Trader':directory/'v2_paper_portfolio.json','AI Trader':directory/'v2_ai_portfolio.json'}
    portfolios={name:load(path) for name,path in paths.items()}
    prices={};results={name:[] for name in paths};valid=0
    for symbol,category in enabled_assets().items():
        try:
            frame=history(symbol)
            # Discard the current UTC date: daily candle may still be forming.
            dates=frame.index
            frame=frame[[d.date()<datetime.now(timezone.utc).date() for d in dates]]
            if len(frame)<30: raise ValueError('Not enough completed daily candles')
            candle=str(frame.index[-1]);price=float(frame['Close'].iloc[-1]);prices[symbol]=price;valid+=1
            for name,p in portfolios.items():
                if symbol in p['positions']:p['positions'][symbol]['last_price']=price
                if p['last_processed'].get(symbol)==candle:
                    results[name].append({'symbol':symbol,'result':'SKIP: already processed'});continue
                owned=symbol in p['positions']
                action,reason=(algo_signal(frame,owned) if name=='Algorithmic Trader' else ai_signal(symbol,frame,owned))
                outcome=execute(p,symbol,category,action,price,prices,candle)
                # Do not permanently mark AI candle processed if API failed.
                if not (name=='AI Trader' and reason.startswith(('AI error','AI unavailable'))):p['last_processed'][symbol]=candle
                results[name].append({'symbol':symbol,'category':category,'signal':action,'reason':reason,'result':outcome})
        except Exception as exc:
            for name in paths:results[name].append({'symbol':symbol,'result':f'ERROR: {type(exc).__name__}: {exc}'})
    if valid==0:raise RuntimeError('No valid quotes: no portfolio updated')
    timestamp=datetime.now(timezone.utc).isoformat()
    for name,p in portfolios.items():
        value=round(equity(p,prices),6)
        # Only add equity snapshot when at least one new candle was processed.
        if any('signal' in x for x in results[name]):p['equity_history'].append({'time':timestamp,'equity':value})
        save(paths[name],p)
    log=directory/'v2_decisions.jsonl'
    with log.open('a',encoding='utf-8') as f:f.write(json.dumps({'time':timestamp,'strategies':results},ensure_ascii=False)+'\n')
    lines=['# V2 paper portfolio comparison','',f'Updated: {timestamp}','','| Metric | Algorithmic | Groq AI |','|---|---:|---:|']
    a=portfolios['Algorithmic Trader'];b=portfolios['AI Trader']
    for label,fn in [('Equity USD',lambda p:f"${equity(p,prices):.2f}"),('Return from $100',lambda p:f"{equity(p,prices)-100:+.2f}%"),('Cash USD',lambda p:f"${p['cash']:.2f}"),('Trades',lambda p:str(len(p['trades']))),('Open positions',lambda p:str(len(p['positions'])))]:
        lines.append(f'| {label} | {fn(a)} | {fn(b)} |')
    lines+=['','Simulation only. No real orders. Unrealized valuations may use stale quotes if a source fails.']
    (directory/'v2_comparison.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps({'time':timestamp,'portfolios':{name:{'equity':round(equity(p,prices),4),'cash':round(p['cash'],4),'trades':len(p['trades']),'decisions':results[name]} for name,p in portfolios.items()}},indent=2))
if __name__=='__main__':run()
