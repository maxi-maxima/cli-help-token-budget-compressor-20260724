import unittest
from main import compress
class T(unittest.TestCase):
 def test_risk(self):
  c=compress('Usage: x\n  --force delete things\n')
  self.assertIn('--force', c['risk_flags'])
if __name__=='__main__': unittest.main()
