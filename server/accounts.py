"""Local alpha accounts. No email, real name, or public profiles required."""
import hashlib, secrets, hmac, json, time, re
from contextlib import closing
KEYS={'profile','saved','projects','applications','capsules','visits'}

def setup(c):
    c.executescript('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT UNIQUE NOT NULL, salt TEXT NOT NULL, digest TEXT NOT NULL, data TEXT NOT NULL DEFAULT "{}", revision INTEGER NOT NULL DEFAULT 0); CREATE TABLE IF NOT EXISTS sessions (token TEXT PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES users(id), expires INTEGER NOT NULL);')

def digest(password,salt):
    return hashlib.scrypt(password.encode(),salt=bytes.fromhex(salt),n=16384,r=8,p=1).hex()

def handle(h,connection,method,path):
    if path not in ('/api/register','/api/login','/api/logout','/api/passport'): return False
    def reply(status,data):
        h.reply(status,data); return True
    try:
        if method in ('POST','PUT'):
            n=int(h.headers.get('Content-Length','0'))
            if not 0<n<=1024*1024:return reply(413,{'error':'Invalid size'})
            j=json.loads(h.rfile.read(n))
            if not isinstance(j,dict):raise ValueError()
        with closing(connection()) as c, c:
            setup(c)
            if method=='POST' and path in ('/api/register','/api/login'):
                u=j['username'].lower(); p=j['password']
                if not re.fullmatch(r'[a-z0-9_]{3,32}',u) or not isinstance(p,str) or not 12<=len(p)<=128:return reply(400,{'error':'Invalid credentials format'})
                if path=='/api/register':
                    salt=secrets.token_hex(16)
                    try: c.execute('INSERT INTO users(username,salt,digest) VALUES(?,?,?)',(u,salt,digest(p,salt)))
                    except __import__('sqlite3').IntegrityError:return reply(409,{'error':'Username unavailable'})
                row=c.execute('SELECT id,salt,digest FROM users WHERE username=?',(u,)).fetchone()
                computed=digest(p,row[1] if row else '0'*32)
                if not row or not hmac.compare_digest(computed,row[2]):return reply(401,{'error':'Invalid credentials'})
                token=secrets.token_urlsafe(32); c.execute('DELETE FROM sessions WHERE expires<=?',(int(time.time()),)); c.execute('INSERT INTO sessions VALUES(?,?,?)',(hashlib.sha256(token.encode()).hexdigest(),row[0],int(time.time())+28800)); c.commit()
                return reply(200,{'token':token,'username':u})
            auth=h.headers.get('Authorization',''); token=hashlib.sha256(auth[7:].encode()).hexdigest() if auth.startswith('Bearer ') else ''
            row=c.execute('SELECT users.id,username,data,revision FROM sessions JOIN users ON users.id=sessions.user_id WHERE token=? AND expires>?',(token,int(time.time()))).fetchone()
            if not row:return reply(401,{'error':'Sign in required'})
            if method=='POST' and path=='/api/logout':
                c.execute('DELETE FROM sessions WHERE token=?',(token,));c.commit();return reply(200,{'ok':True})
            if path=='/api/passport' and method=='GET':return reply(200,{'username':row[1],'data':json.loads(row[2]),'revision':row[3]})
            if path=='/api/passport' and method=='PUT':
                d=j['data']; rev=j['revision']
                if not isinstance(d,dict) or set(d)!=KEYS or type(rev) is not int or not isinstance(d['profile'],dict) or any(not isinstance(d[k],list) for k in KEYS-{'profile'}):raise ValueError()
                res=c.execute('UPDATE users SET data=?,revision=revision+1 WHERE id=? AND revision=?',(json.dumps(d,ensure_ascii=False),row[0],rev))
                if res.rowcount!=1:return reply(409,{'error':'Revision conflict; reload first'})
                c.commit();return reply(200,{'revision':rev+1})
            return reply(405,{'error':'Method not allowed'})
    except (ValueError,KeyError,TypeError,AttributeError):return reply(400,{'error':'Invalid request'})
