"""Local alpha: moderated activity proposals, private event bookings; no messaging."""
import hashlib, hmac, json, time, secrets
from contextlib import closing
from urllib.parse import urlsplit
from accounts import setup

def handle(h,connection,method,admin_token):
    path=urlsplit(h.path).path
    if path not in ('/api/community','/api/bookings','/api/moderation'): return False
    def reply(code,data): h.reply(code,data); return True
    try:
        j={}
        if method=='POST':
            n=int(h.headers.get('Content-Length','0'))
            if not 0<n<=8192:return reply(413,{'error':'Invalid size'})
            j=json.loads(h.rfile.read(n))
            if not isinstance(j,dict):raise ValueError()
        with closing(connection()) as c,c:
            setup(c)
            c.executescript('CREATE TABLE IF NOT EXISTS proposals(id TEXT PRIMARY KEY, owner INTEGER NOT NULL, title TEXT NOT NULL, status TEXT NOT NULL); CREATE TABLE IF NOT EXISTS bookings(owner INTEGER NOT NULL,event TEXT NOT NULL,PRIMARY KEY(owner,event));')
            if path=='/api/moderation':
                if not hmac.compare_digest(h.headers.get('Authorization',''),'Bearer '+admin_token):return reply(401,{'error':'Admin required'})
                if method=='GET':return reply(200,{'items':[dict(id=a,title=b,status=d) for a,b,d in c.execute('SELECT id,title,status FROM proposals')]})
                if method=='POST':
                    if j['status'] not in ('approved','rejected'):raise ValueError()
                    r=c.execute('UPDATE proposals SET status=? WHERE id=?',(j['status'],j['id']));c.commit();return reply(200,{'ok':True}) if r.rowcount else reply(404,{'error':'Not found'})
            if path=='/api/community' and method=='GET':return reply(200,{'items':[dict(id=a,title=b) for a,b in c.execute("SELECT id,title FROM proposals WHERE status='approved'")]})
            auth=h.headers.get('Authorization',''); digest=hashlib.sha256(auth[7:].encode()).hexdigest() if auth.startswith('Bearer ') else ''
            row=c.execute('SELECT user_id FROM sessions WHERE token=? AND expires>?',(digest,int(time.time()))).fetchone()
            if not row:return reply(401,{'error':'Sign in required'})
            owner=row[0]
            if path=='/api/community' and method=='POST':
                title=j['title'].strip()
                if not 3<=len(title)<=160 or any(x in title.lower() for x in ('http','@','www.')):raise ValueError()
                if c.execute("SELECT COUNT(*) FROM proposals WHERE owner=? AND status='pending'",(owner,)).fetchone()[0]>=5:return reply(429,{'error':'Pending limit reached'})
                c.execute('INSERT INTO proposals VALUES(?,?,?,?)',(secrets.token_urlsafe(16),owner,title,'pending'));c.commit();return reply(201,{'status':'pending'})
            if path=='/api/bookings':
                if method=='GET':return reply(200,{'items':[r[0] for r in c.execute('SELECT event FROM bookings WHERE owner=?',(owner,))]})
                if method=='POST':
                    event=j['event']; action=j['action']
                    if not isinstance(event,str) or len(event)>200 or action not in ('book','cancel'):raise ValueError()
                    if action=='book':
                        catalog=json.loads(c.execute('SELECT data FROM catalog WHERE id=1').fetchone()[0]); match=next((r for r in catalog['events'] if r.get('id')==event),None)
                        if not match:return reply(404,{'error':'Event not published'})
                        c.execute('INSERT OR IGNORE INTO bookings VALUES(?,?)',(owner,event))
                    else:c.execute('DELETE FROM bookings WHERE owner=? AND event=?',(owner,event))
                    c.commit();return reply(200,{'ok':True})
            return reply(405,{'error':'Method not allowed'})
    except (ValueError,KeyError,TypeError,AttributeError):return reply(400,{'error':'Invalid request'})
