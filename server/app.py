"""Local-only CHRONOS content server; no external dependencies."""
import json, sqlite3, os, secrets, hmac
from pathlib import Path
from contextlib import closing
from threading import Lock
from time import monotonic
from collections import deque
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlsplit
from accounts import handle
from access import authorize
from settings import dispatch as settings_handle
from guide import handle as guide_handle
from ai_preview import dispatch as ai_preview_handle
from fund import handle as fund_handle
from community import handle as community_handle
from certificates import handle as cert_handle
ROOT=Path(__file__).resolve().parents[1]
DB=Path(os.environ.get('CHRONOS_DB', str(Path.home()/'.chronos-alpha.sqlite3')))
TOKEN=os.environ.get('CHRONOS_ADMIN_TOKEN') or secrets.token_urlsafe(24)
PUBLIC=('opportunities','organizations','events','labels','resources','announcements','learning','media')
MAX=4*1024*1024
# Loopback only. No trust in proxy-supplied client identity.
AUTH_ATTEMPTS=deque()
AUTH_LOCK=Lock()

def allow_auth_attempt(now=None):
    now=monotonic() if now is None else now
    with AUTH_LOCK:
        while AUTH_ATTEMPTS and AUTH_ATTEMPTS[0]<=now-60: AUTH_ATTEMPTS.popleft()
        if len(AUTH_ATTEMPTS)>=12: return False
        AUTH_ATTEMPTS.append(now); return True


def connection():
    c=sqlite3.connect(DB,timeout=10); c.execute("PRAGMA foreign_keys=ON"); c.execute('CREATE TABLE IF NOT EXISTS catalog (id INTEGER PRIMARY KEY CHECK(id=1), revision INTEGER NOT NULL, data TEXT NOT NULL)'); c.execute('INSERT OR IGNORE INTO catalog VALUES (1,0,?)',(json.dumps({k:[] for k in PUBLIC}),)); c.commit(); return c

def validate(data):
    if not isinstance(data,dict) or set(data)!=set(PUBLIC): raise ValueError('Invalid catalog fields')
    for k,rows in data.items():
        if not isinstance(rows,list) or len(rows)>10000: raise ValueError('Invalid list')
        for r in rows:
            if k=='labels':
                if not isinstance(r,str) or len(r)>200: raise ValueError('Invalid label')
            else:
                if not isinstance(r,dict) or not isinstance(r.get('title'),str) or not r['title'].strip(): raise ValueError('Invalid record')
                if any(not isinstance(v,(str,int,float,bool,list,type(None))) for v in r.values()): raise ValueError('Invalid field')
    return data

class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kw): super().__init__(*args,directory=str(ROOT),**kw)
    def reply(self,status,obj):
        b=json.dumps(obj,ensure_ascii=False).encode(); self.send_response(status); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Cache-Control','no-store'); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b)
    def end_headers(self):
        self.send_header("X-Content-Type-Options","nosniff")
        self.send_header("Referrer-Policy","no-referrer")
        self.send_header("X-Frame-Options","DENY")
        self.send_header("Permissions-Policy","camera=(), microphone=(), geolocation=()")
        super().end_headers()
    def static_allowed(self):
        target=Path(self.translate_path(self.path)).resolve()
        return target == ROOT or target == ROOT / "index.html" or (target.is_relative_to(ROOT / "css") and target.suffix == ".css" and target.is_file()) or (target.is_relative_to(ROOT / "js") and target.suffix == ".js" and target.is_file())
    def setup(self):
        self.request.settimeout(15)
        super().setup()
    def parse_request(self):
        if not super().parse_request(): return False
        hosts=self.headers.get_all('Host',[])
        allowed={f'{h}:{self.server.server_port}' for h in ('127.0.0.1','localhost')}
        if self.server.server_port==80: allowed.update(('127.0.0.1','localhost'))
        if len(hosts)!=1 or hosts[0].lower() not in allowed:
            self.reply(400,{'error':'Host denied'}); return False
        return True
    def valid_body(self):
        lengths=self.headers.get_all('Content-Length',[])
        if self.headers.get('Transfer-Encoding') or len(lengths)!=1 or not lengths[0].isascii() or not lengths[0].isdigit():
            self.reply(400,{'error':'Invalid body framing'}); return False
        if len(lengths[0])>8 or not 0<int(lengths[0])<=MAX:
            self.reply(413,{'error':'Invalid size'}); return False
        if self.headers.get_content_type()!='application/json':
            self.reply(415,{'error':'JSON required'}); return False
        return True
    def do_HEAD(self):
        path=urlsplit(self.path).path
        if path not in ("/","/index.html") and not path.startswith(("/css/","/js/")):
            self.send_error(404); return
        if not self.static_allowed():
            self.send_error(403); return
        super().do_HEAD()
    def do_GET(self):
        return authorize(self,connection,TOKEN,"GET",self._do_GET)
    def _do_GET(self):
        if ai_preview_handle(self,connection,TOKEN,"GET"): return
        if settings_handle(self,connection,'GET',TOKEN): return
        if fund_handle(self,connection,'GET',TOKEN): return
        if community_handle(self,connection,'GET',TOKEN): return
        if cert_handle(self,connection,'GET',TOKEN): return
        path=urlsplit(self.path).path
        if handle(self,connection,'GET',path): return
        if path=='/api/catalog':
            with closing(connection()) as c, c: rev,data=c.execute('SELECT revision,data FROM catalog WHERE id=1').fetchone()
            return self.reply(200,{'revision':rev,'data':json.loads(data)})
        if path=='/api/health': return self.reply(200,{'status':'ok','version':'3.0-closed-beta'})
        if path=='/' or path=='/index.html' or path.startswith(('/css/','/js/')):
            if not self.static_allowed(): return self.reply(403,{'error':'Forbidden'})
            return super().do_GET()
        return self.reply(404,{'error':'Not found'})
    def valid_origin(self):
        origin=self.headers.get("Origin")
        if not origin: return True
        return origin == "http://"+self.headers.get("Host", "")
    def do_POST(self):
        if not self.valid_origin(): return self.reply(403,{'error':'Origin denied'})
        if not self.valid_body(): return
        if urlsplit(self.path).path in ('/api/login','/api/register') and not allow_auth_attempt(): return self.reply(429,{'error':'Too many attempts; try later'})
        return authorize(self,connection,TOKEN,"POST",self._do_POST)
    def _do_POST(self):
        if ai_preview_handle(self,connection,TOKEN,"POST"): return
        if settings_handle(self,connection,'POST',TOKEN): return
        if guide_handle(self,connection): return
        if fund_handle(self,connection,'POST',TOKEN): return
        if community_handle(self,connection,'POST',TOKEN): return
        if cert_handle(self,connection,'POST',TOKEN): return
        if not handle(self,connection,'POST',urlsplit(self.path).path): self.reply(404,{'error':'Not found'})
    def do_PUT(self):
        if not self.valid_origin(): return self.reply(403,{'error':'Origin denied'})
        if not self.valid_body(): return
        return authorize(self,connection,TOKEN,"PUT",self._do_PUT)
    def _do_PUT(self):
        if settings_handle(self,connection,'PUT',TOKEN): return
        if cert_handle(self,connection,'PUT',TOKEN): return
        if handle(self,connection,'PUT',urlsplit(self.path).path): return
        if urlsplit(self.path).path!='/api/catalog': return self.reply(404,{'error':'Not found'})
        if not hmac.compare_digest(self.headers.get('Authorization',''), 'Bearer '+TOKEN): return self.reply(401,{'error':'Unauthorized'})
        try:
            n=int(self.headers.get('Content-Length','0'))
            if n<=0 or n>MAX: return self.reply(413,{'error':'Invalid size'})
            j=json.loads(self.rfile.read(n)); data=validate(j['data']); rev=j['revision']
            if type(rev) is not int: raise ValueError('Invalid revision')
            with closing(connection()) as c, c:
                res=c.execute('UPDATE catalog SET revision=revision+1,data=? WHERE id=1 AND revision=?',(json.dumps(data,ensure_ascii=False),rev))
                if res.rowcount!=1: return self.reply(409,{'error':'Revision conflict; reload first'})
            return self.reply(200,{'revision':rev+1})
        except (ValueError, KeyError, TypeError): return self.reply(400,{'error':'Invalid catalog'})

if __name__=='__main__':
    DB.parent.mkdir(parents=True,exist_ok=True)
    with closing(connection()): pass
    port=int(os.environ.get('CHRONOS_PORT','8000')); print(f'http://127.0.0.1:{port}\nAdmin token: {TOKEN}',flush=True)
    ThreadingHTTPServer(('127.0.0.1',port),Handler).serve_forever()
