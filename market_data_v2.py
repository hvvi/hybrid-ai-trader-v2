import pandas as pd
import yfinance as yf
def history(symbol,period='6mo'):
    f=yf.download(symbol,period=period,interval='1d',auto_adjust=True,progress=False,threads=False)
    if f is None or f.empty:raise ValueError('No quotes for '+symbol)
    if isinstance(f.columns,pd.MultiIndex):f.columns=f.columns.get_level_values(0)
    f=f[['Open','High','Low','Close','Volume']].dropna(subset=['Close'])
    if len(f)<30:raise ValueError('Insufficient candles for '+symbol)
    return f
