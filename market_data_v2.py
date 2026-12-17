"""Daily OHLC history for multi-asset paper trading (Yahoo Finance via yfinance)."""
import pandas as pd
import yfinance as yf

def history(symbol, period='6mo'):
    frame = yf.download(symbol, period=period, interval='1d', auto_adjust=True, progress=False, threads=False)
    if frame is None or frame.empty: raise ValueError(f'No market data for {symbol}')
    if isinstance(frame.columns, pd.MultiIndex): frame.columns = frame.columns.get_level_values(0)
    frame = frame[['Open','High','Low','Close','Volume']].dropna(subset=['Close']).copy()
    if len(frame) < 30: raise ValueError(f'Insufficient candles for {symbol}')
    return frame
