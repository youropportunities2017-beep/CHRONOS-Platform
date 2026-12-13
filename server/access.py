"""Local alpha delegated roles; owner token is the only role administrator."""
import hashlib,hmac,time,json
from contextlib import closing
from urllib.parse import urlsplit
from accounts import setup
ROLES={'editor':{'catalog'},'moderator':{'moderation'},'finance':{'fund'},'educator':{'certificate'},'world_manager':{'settings'}}
def schema(c):
    setup(c)
    c.execute('CREATE TABLE IF NOT EXISTS staff_roles(user_id INTEGER PRIMARY KEY REFERENCES users(id), role TEXT NOT NULL)')
    c.execute('CREATE TABLE IF NOT EXISTS admin_audit(id INTEGER PRIMARY KEY, created INTEGER NOT NULL, actor TEXT NOT NULL, action TEXT NOT NULL, status INTEGER NOT NULL)')
def permission(method,path):
    if path in ('/api/settings','/api/moderation'): return path[5:]
    if (method,path) in [('PUT','/api/catalog'),('POST','/api/fund'),('POST','/api/certificate'),('PUT','/api/certificate')]: return path[5:]
def identity(c,auth,owner):
    if hmac.compare_digest(auth,'Bearer '+owner): return ('owner','owner')
    if not auth.startswith('Bearer '): return (None,None)
    digest=hashlib.sha256(auth[7:].encode()).hexdigest()
    row=c.execute('SELECT users.username,staff_roles.role FROM sessions JOIN users ON users.id=sessions.user_id LEFT JOIN staff_roles ON users.id=staff_roles.user_id WHERE sessions.token=? AND expires>?',(digest,int(time.time()))).fetchone()
    return tuple(row) if row else (None,None)
def audit(connection,actor,action,status):
    with closing(connection()) as c,c:
        schema(c);c.execute('INSERT INTO admin_audit(created,actor,action,status) VALUES(?,?,?,?)',(int(time.time()),actor,action,status))
def authorize(h,connection,owner,method,run):
    path=urlsplit(h.path).path; scope=permission(method,path)
    if not scope and path not in ('/api/staff','/api/audit'): return run()
    auth=h.headers.get('Authorization','')
    with closing(connection()) as c,c:
        schema(c);actor,role=identity(c,auth,owner)
    if not actor: return h.reply(401,{'error':'Sign in required'})
    if role!='owner' and (not scope or scope not in ROLES.get(role,set())): return h.reply(403,{'error':'Permission denied'})
    if not scope: return manage(h,connection,method,path,actor)
    # Existing handlers still validate the owner credential; substitute only after scoped authorization.
    original=h.reply; status=[]
    def reply(code,data): status.append(code); return original(code,data)
    h.reply=reply
    if role!='owner': h.headers.replace_header('Authorization','Bearer '+owner)
    try: return run()
    finally:
        h.reply=original
        if role!='owner': h.headers.replace_header('Authorization',auth)
        if method!='GET' and status and 200<=status[0]<300: audit(connection,actor,method+' '+path,status[0])
def manage(h,connection,method,path,actor):
    try:
        with closing(connection()) as c,c:
            schema(c)
            if path=='/api/audit' and method=='GET':
                return h.reply(200,{'items':[dict(zip(('id','created','actor','action','status'),r)) for r in c.execute('SELECT * FROM admin_audit ORDER BY id DESC LIMIT 100')]})
            if path=='/api/staff' and method=='GET':
                return h.reply(200,{'roles':list(ROLES),'items':[dict(username=u,role=r) for u,r in c.execute('SELECT username,role FROM staff_roles JOIN users ON users.id=user_id ORDER BY username')]})
            if path=='/api/staff' and method=='POST':
                n=int(h.headers.get('Content-Length','0'))
                if not 0<n<=4096:return h.reply(413,{'error':'Invalid size'})
                j=json.loads(h.rfile.read(n)); u=j['username']; role=j['role']
                if not isinstance(u,str) or role not in (*ROLES,'none'):raise ValueError()
                row=c.execute('SELECT id FROM users WHERE username=?',(u,)).fetchone()
                if not row:return h.reply(404,{'error':'User not found'})
                if role=='none':c.execute('DELETE FROM staff_roles WHERE user_id=?',row)
                else:c.execute('INSERT INTO staff_roles VALUES(?,?) ON CONFLICT(user_id) DO UPDATE SET role=excluded.role',(row[0],role))
                c.execute('INSERT INTO admin_audit(created,actor,action,status) VALUES(?,?,?,?)',(int(time.time()),actor,'staff '+u+' '+role,200));c.commit()
                return h.reply(200,{'ok':True})
            return h.reply(405,{'error':'Method not allowed'})
    except (ValueError,TypeError,KeyError,AttributeError):return h.reply(400,{'error':'Invalid request'})
