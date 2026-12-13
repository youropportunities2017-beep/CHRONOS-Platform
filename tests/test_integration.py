"""End-to-end HTTP checks against an isolated, disposable SQLite database."""
import sys, unittest, tempfile, threading, http.client, json
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'server'))
import app

class Integration(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup)
        for key,value in [('DB',Path(tmp.name)/'integration.db'),('TOKEN','integration-test-only')]:
            p=patch.object(app,key,value); p.start(); self.addCleanup(p.stop)
        with app.AUTH_LOCK: app.AUTH_ATTEMPTS.clear()
        self.server=app.ThreadingHTTPServer(('127.0.0.1',0),app.Handler)
        self.thread=threading.Thread(target=self.server.serve_forever,daemon=True); self.thread.start()
        self.addCleanup(self.server.server_close); self.addCleanup(self.server.shutdown)
    def req(self,method,path,data=None,token=None):
        headers={}; body=None
        if data is not None: headers['Content-Type']='application/json'; body=json.dumps(data)
        if token: headers['Authorization']='Bearer '+token
        c=http.client.HTTPConnection('127.0.0.1',self.server.server_port,timeout=5)
        try:
            c.request(method,path,body,headers); r=c.getresponse(); raw=r.read()
            return r.status,json.loads(raw) if 'application/json' in r.getheader('Content-Type','') else raw.decode()
        finally: c.close()
    def account(self,name):
        status,data=self.req('POST','/api/register',{'username':name,'password':'test-password-only'})
        self.assertEqual(status,200); return data['token']
    def test_assets(self):
        import re
        status,html=self.req('GET','/'); self.assertEqual(status,200)
        for src in re.findall(r'(?:src|href)="((?:js|css)/[^\"]+)"',html):
            self.assertEqual(self.req('GET','/'+src)[0],200,src)
        self.assertIn('3.0 Closed Beta',html)
        self.assertEqual(self.req('GET','/api/health')[1]['version'],'3.0-closed-beta')
    def test_catalog_conflict_and_visibility(self):
        _,initial=self.req('GET','/api/catalog'); initial['data']['opportunities']=[{'title':'Test opportunity'}]
        self.assertEqual(self.req('PUT','/api/catalog',initial)[0],401)
        self.assertEqual(self.req('PUT','/api/catalog',initial,app.TOKEN)[0],200)
        self.assertEqual(self.req('PUT','/api/catalog',initial,app.TOKEN)[0],409)
        self.assertEqual(self.req('GET','/api/catalog')[1]['data']['opportunities'][0]['title'],'Test opportunity')
    def test_passport_isolation_and_logout(self):
        a=self.account('test_a'); b=self.account('test_b')
        data={k:[] for k in ('saved','projects','applications','capsules','visits')}; data['profile']={}; data['saved']=['private-test']
        self.assertEqual(self.req('PUT','/api/passport',{'revision':0,'data':data},a)[0],200)
        self.assertEqual(self.req('GET','/api/passport',token=a)[1]['data']['saved'],['private-test'])
        self.assertNotIn('private-test',json.dumps(self.req('GET','/api/passport',token=b)[1]))
        self.assertEqual(self.req('POST','/api/logout',{},a)[0],200)
        self.assertEqual(self.req('GET','/api/passport',token=a)[0],401)
    def test_delegated_role(self):
        t=self.account('test_editor'); _,cat=self.req('GET','/api/catalog')
        self.assertEqual(self.req('PUT','/api/catalog',cat,t)[0],403)
        self.assertEqual(self.req('POST','/api/staff',{'username':'test_editor','role':'editor'},app.TOKEN)[0],200)
        self.assertEqual(self.req('PUT','/api/catalog',cat,t)[0],200)
        self.assertEqual(self.req('GET','/api/settings',token=t)[0],403)
        self.assertEqual(self.req('GET','/api/audit',token=app.TOKEN)[1]['items'][0]['actor'],'test_editor')
