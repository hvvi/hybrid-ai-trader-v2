import unittest
from assets import enabled_assets
from portfolio_v2 import new_portfolio
from trading_v2 import execute
class BasicTests(unittest.TestCase):
 def test_assets(self):self.assertIn('VOO',enabled_assets())
 def test_buy(self):
  p=new_portfolio();self.assertTrue(execute(p,'BTC-USD','crypto','BUY',50000,{'BTC-USD':50000},'test').startswith('BUY'))
 def test_category_limit(self):
  p=new_portfolio();execute(p,'BTC-USD','crypto','BUY',50000,{'BTC-USD':50000},'test')
  self.assertTrue(execute(p,'ETH-USD','crypto','BUY',1500,{'BTC-USD':50000,'ETH-USD':1500},'test').startswith('BUY'))
