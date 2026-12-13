import json, secrets, hmac
from datetime import date
from urllib.parse import urlsplit, parse_qs
from contextlib import closing

def handle(h, connection, method, token):
    url=urlsplit(h.path)
    if url.path!='/api/certificate': return False
    def reply(code,data):
        h.reply(code,data); return True
    with closing(connection()) as c, c:
        c.execute('CREATE TABLE IF NOT EXISTS certificates (id TEXT PRIMARY KEY, title TEXT NOT NULL, date TEXT NOT NULL, revoked INTEGER DEFAULT 0)')
        if method=='GET':
            ident=parse_qs(url.query).get('id',[''])[0]
            row=c.execute('SELECT title,date,revoked FROM certificates WHERE id=?',(ident,)).fetchone()
            return reply(200,dict(title=row[0],date=row[1],revoked=bool(row[2]))) if row else reply(404,{'error':'Not found'})
        if not hmac.compare_digest(h.headers.get('Authorization',''),'Bearer '+token): return reply(401,{'error':'Unauthorized'})
        try:
            n=int(h.headers.get('Content-Length','0'))
            if not 0<n<=8192: return reply(413,{'error':'Invalid size'})
            data=json.loads(h.rfile.read(n))
            if method=='POST':
                title=data['title'].strip()
                if not 0<len(title)<=300: raise ValueError()
                ident=secrets.token_urlsafe(18)
                c.execute('INSERT INTO certificates(id,title,date) VALUES(?,?,?)',(ident,title,date.today().isoformat()));c.commit()
                return reply(201,{'id':ident})
            if method=='PUT':
                res=c.execute('UPDATE certificates SET revoked=1 WHERE id=?',(data['id'],));c.commit()
                return reply(200,{'ok':True}) if res.rowcount else reply(404,{'error':'Not found'})
        except (ValueError,TypeError,KeyError,AttributeError): return reply(400,{'error':'Invalid request'})
        return reply(405,{'error':'Method not allowed'})
