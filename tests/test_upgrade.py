import unittest,pandas as pd
from strategy_v2 import signal
from ai_v2 import signal as ai_signal
from unittest.mock import patch
class UpgradeTests(unittest.TestCase):
    def test_uptrend_entry_without_fresh_cross(self):
        f=pd.DataFrame({'Close':[100+i for i in range(40)]})
        self.assertEqual(signal(f,False)[0],'BUY')
    def test_no_key_safe_hold(self):
        f=pd.DataFrame({'Close':[100+i for i in range(40)]})
        with patch.dict('os.environ',{'GROQ_API_KEY':''}):self.assertEqual(ai_signal('BTC-USD',f)[0],'HOLD')
    def test_bearish_exit(self):
        f=pd.DataFrame({'Close':[150-i for i in range(40)]})
        self.assertEqual(signal(f,True)[0],'SELL')
if __name__=='__main__':unittest.main()
