import sys,unittest,sqlite3,tempfile,hashlib,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'server'))
from access import schema,identity,permission,ROLES,audit
class TestAccess(unittest.TestCase):
 def test_roles(self):
  with tempfile.TemporaryDirectory() as t:
   conn=lambda:sqlite3.connect(Path(t)/'x.db')
   with conn() as c:
    schema(c);c.execute("INSERT INTO users(username,salt,digest) VALUES('test','x','x')");c.execute('INSERT INTO sessions VALUES(?,?,?)',(hashlib.sha256(b'test-token').hexdigest(),1,int(time.time())+100));c.execute("INSERT INTO staff_roles VALUES(1,'editor')")
    self.assertEqual(identity(c,'Bearer test-token','owner-key'),('test','editor'))
    self.assertEqual(identity(c,'Bearer owner-key','owner-key'),('owner','owner'))
    self.assertEqual(identity(c,'Bearer wrong','owner-key'),(None,None))
    self.assertIn(permission('PUT','/api/catalog'),ROLES['editor'])
    self.assertNotIn(permission('POST','/api/fund'),ROLES['editor'])
   audit(conn,'test','PUT /api/catalog',200)
   with conn() as c:self.assertEqual(c.execute('SELECT actor FROM admin_audit').fetchone()[0],'test')
