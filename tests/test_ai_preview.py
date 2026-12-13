import sys,unittest,io,json,sqlite3,tempfile,os
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'server'))
from ai_preview import dispatch
class TestPreview(unittest.TestCase):
 def test_owner_and_draft(self):
  with tempfile.TemporaryDirectory() as t:
   def con():return sqlite3.connect(Path(t)/'db')
   with con() as c:
    c.execute('CREATE TABLE catalog(id,revision,data)');c.execute('INSERT INTO catalog VALUES(1,7,?)',(json.dumps({'opportunities':[{'title':'Demo'}]}),))
   class H:
    path='/api/ai-preview'
    def reply(self,s,d):self.result=(s,d)
   def call(method='POST',auth='Bearer secret',**kw):
    h=H();raw=json.dumps(dict(kind='opportunities',index=0,revision=7,lang='hy',role='angie')|kw).encode();h.headers={'Authorization':auth,'Content-Length':str(len(raw))};h.rfile=io.BytesIO(raw);dispatch(h,con,'secret',method);return h.result
   with patch.dict(os.environ,{'CHRONOS_LOCAL_AI_MODEL':''}):
    self.assertEqual(call(auth='')[0],401);self.assertEqual(call()[0],503)
   with patch.dict(os.environ,{'CHRONOS_LOCAL_AI_MODEL':'test'}),patch('ai_preview.generate',return_value='Draft') as gen:
    self.assertEqual(call(revision=6)[0],409);self.assertEqual(call(index=-1)[0],400);self.assertEqual(call()[1]['draft'],'Draft');gen.assert_called_once()
