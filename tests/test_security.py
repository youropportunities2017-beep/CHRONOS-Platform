import sys, unittest, tempfile, threading, http.client, json
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'server'))
import app
class Security(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.patch=patch.object(app,'DB',Path(self.tmp.name)/'test.db'); self.patch.start(); self.addCleanup(self.patch.stop)
        self.server=app.ThreadingHTTPServer(('127.0.0.1',0),app.Handler)
        self.thread=threading.Thread(target=self.server.serve_forever,daemon=True);self.thread.start()
        self.addCleanup(self.server.server_close); self.addCleanup(self.server.shutdown)
    def request(self,method,path,body=None,headers=None):
        c=http.client.HTTPConnection('127.0.0.1',self.server.server_port,timeout=3)
        try:
            c.request(method,path,body,headers or {}); r=c.getresponse(); r.read(); return r.status
        finally:c.close()
    def test_health(self):self.assertEqual(self.request('GET','/api/health'),200)
    def test_host(self):self.assertEqual(self.request('GET','/api/health',headers={'Host':'example.invalid'}),400)
    def test_private(self):self.assertEqual(self.request('GET','/server/app.py'),404)
    def test_origin(self):self.assertEqual(self.request('POST','/api/login','{}',{'Content-Type':'application/json','Origin':'https://example.invalid'}),403)
    def test_type(self):self.assertEqual(self.request('POST','/api/login','{}',{'Content-Type':'text/plain'}),415)
    def test_auth_limit(self):
        with app.AUTH_LOCK:app.AUTH_ATTEMPTS.clear()
        try:
            self.assertTrue(all(app.allow_auth_attempt(100) for _ in range(12))); self.assertFalse(app.allow_auth_attempt(100)); self.assertTrue(app.allow_auth_attempt(160))
        finally:
            with app.AUTH_LOCK:app.AUTH_ATTEMPTS.clear()
