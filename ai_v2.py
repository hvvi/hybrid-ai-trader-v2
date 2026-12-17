"""Groq advisory signal; failures are HOLD (never silent algorithmic substitution)."""
import json, os, urllib.request, urllib.error
MODEL='openai/gpt-oss-120b'
def signal(symbol,frame,has_position=False):
    key=os.getenv('GROQ_API_KEY','')
    if not key: return 'HOLD','AI unavailable: GROQ_API_KEY not set'
    c=frame['Close'].astype(float)
    fast=c.ewm(span=12,adjust=False).mean().iloc[-1]
    slow=c.ewm(span=26,adjust=False).mean().iloc[-1]
    payload={'model':MODEL,'temperature':0,'response_format':{'type':'json_object'},'max_completion_tokens':300,'messages':[
        {'role':'system','content':'You are a cautious paper-trading analyst. Reply with ONLY JSON object containing action (BUY, SELL or HOLD) and reason (short). No leverage or shorting. Fractional purchases allowed. If no position, do not SELL. Do not predict future prices.'},
        {'role':'user','content':json.dumps({'symbol':symbol,'last_10_closes':[round(float(x),6) for x in c.tail(10)],'ema12':float(fast),'ema26':float(slow),'has_position':has_position})}
    ]}
    try:
        req=urllib.request.Request('https://api.groq.com/openai/v1/chat/completions',data=json.dumps(payload).encode(),headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'},method='POST')
        with urllib.request.urlopen(req,timeout=35) as response: data=json.load(response)
        answer=json.loads(data['choices'][0]['message']['content'])
        action=str(answer.get('action','HOLD')).upper()
        if action not in ('BUY','SELL','HOLD'): raise ValueError('Invalid AI action')
        if action=='SELL' and not has_position: action='HOLD'
        return action,str(answer.get('reason','No explanation'))[:300]
    except urllib.error.HTTPError as exc:
        return (
            "HOLD",
            f"Groq HTTP {exc.code}; request rejected"
        )

    except Exception as exc:
        return (
            "HOLD",
            f"AI error ({type(exc).__name__}); fail closed"
        )

