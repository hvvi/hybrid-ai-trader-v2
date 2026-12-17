import unittest
import pandas as pd
from assets import enabled_assets
from portfolio_v2 import new_portfolio
from trading_v2 import execute, signal
class TestV2(unittest.TestCase):
    def test_assets(self): self.assertIn('VOO',enabled_assets())
    def test_fractional_buy(self):
        p=new_portfolio(); result=execute(p,'BTC-USD','crypto','BUY',50000,{'BTC-USD':50000},'test')
        self.assertTrue(result.startswith('BUY'));self.assertGreater(p['positions']['BTC-USD']['quantity'],0)
    def test_limit(self):
        p=new_portfolio();execute(p,'BTC-USD','crypto','BUY',50000,{'BTC-USD':50000},'test')
        result=execute(p,'ETH-USD','crypto','BUY',1500,{'BTC-USD':50000,'ETH-USD':1500},'test')
        self.assertTrue(result.startswith('BUY'))
    def test_hold(self):
        f=pd.DataFrame({'Close':[100.0]*40});self.assertEqual(signal(f)[0],'HOLD')
if __name__=='__main__':unittest.main()
