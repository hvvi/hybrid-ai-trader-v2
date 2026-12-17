"""Daily EMA trend entry with momentum filter; exits on bearish EMA trend."""
def signal(frame, has_position=False):
    c=frame['Close'].astype(float)
    if len(c)<30: return 'HOLD','Not enough closed candles'
    e12=c.ewm(span=12,adjust=False).mean();e26=c.ewm(span=26,adjust=False).mean()
    price=float(c.iloc[-1]); momentum=price/float(c.iloc[-6])-1
    if has_position and (e12.iloc[-1]<e26.iloc[-1] or price<e26.iloc[-1]):
        return 'SELL','Bearish EMA or price below EMA26'
    if not has_position and e12.iloc[-1]>e26.iloc[-1] and price>e12.iloc[-1] and momentum>0:
        return 'BUY',f'Confirmed uptrend; 5-day momentum {momentum:.2%}'
    return 'HOLD',f'No confirmed entry/exit; momentum {momentum:.2%}'
