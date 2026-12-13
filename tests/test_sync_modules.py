import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'server'))
from settings import validate
class SyncModules(unittest.TestCase):
 def base(self): return {k:{} for k in ('operations','builder','staff','avatar','translations')}
 def test_legacy(self): self.assertEqual(validate(self.base()),self.base())
 def test_protected(self): self.assertEqual(validate(dict(self.base(),modules={'cms':False,'events':False}))['modules'],{'cms':True,'classic':True,'events':False})
 def test_invalid(self):
  for m in ({'unknown':True},{'events':'false'},[]):
   with self.assertRaises(ValueError): validate(dict(self.base(),modules=m))
