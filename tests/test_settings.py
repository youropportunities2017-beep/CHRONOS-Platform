import sys,unittest,io,json,sqlite3,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'server'))
from settings import dispatch
class TestSettings(unittest.TestCase):
 def test_history(self):
  with tempfile.TemporaryDirectory() as t:
   connection=lambda:sqlite3.connect(Path(t)/'test.db')
   class H:
    path='/api/settings'
    def reply(self,s,d):self.result=(s,d)
   def req(method,data=None,auth=True):
    h=H();raw=json.dumps(data).encode();h.headers={'Authorization':'Bearer secret' if auth else '', 'Content-Length':str(len(raw))};h.rfile=io.BytesIO(raw);dispatch(h,connection,method,'secret');return h.result
   d={k:{} for k in ['operations','builder','staff','avatar','translations']}
   self.assertEqual(req('GET',auth=False)[0],401)
   self.assertEqual(req('GET')[1]['revision'],0)
   self.assertEqual(req('PUT',{'revision':0,'data':d})[0],200)
   self.assertEqual(req('PUT',{'revision':0,'data':d})[0],409)
   self.assertEqual(req('POST',{'revision':1,'restore':1})[1]['revision'],2)
   self.assertEqual(len(req('GET')[1]['history']),2)
   self.assertEqual(req('PUT',{'revision':2,'data':{}})[0],400)
