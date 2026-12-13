"""Versioned administrator settings, isolated from personal data."""
import json,hmac,time
from contextlib import closing
from urllib.parse import urlsplit

def validate(d):
    required={'operations','builder','staff','avatar','translations'}
    if not isinstance(d,dict) or not required <= set(d) or set(d)-required-{'modules'}: raise ValueError('Invalid fields')
    if 'modules' in d:
        allowed=set('classic cms opportunities organizations events calendar passport projects staff resources announcements learning media applications community notifications extensions'.split())
        if not isinstance(d['modules'],dict) or any(k not in allowed or type(v) is not bool for k,v in d['modules'].items()): raise ValueError('Invalid modules')
        d['modules']={**d['modules'],'classic':True,'cms':True}
    if any(not isinstance(v,dict) for v in d.values()): raise ValueError('Invalid settings')
    if len(json.dumps(d,ensure_ascii=False).encode())>250000: raise ValueError('Too large')
    return d

def dispatch(h,connection,method,token):
    path=urlsplit(h.path).path
    if path=='/api/world-settings' and method=='GET':
        with closing(connection()) as c,c:
            c.execute('CREATE TABLE IF NOT EXISTS settings_history (revision INTEGER PRIMARY KEY, created INTEGER NOT NULL, data TEXT NOT NULL)')
            row=c.execute('SELECT revision,data FROM settings_history ORDER BY revision DESC LIMIT 1').fetchone()
            d=json.loads(row[1]) if row else {}
            h.reply(200,{'revision':row[0] if row else 0,'operations':d.get('operations',{}),'modules':d.get('modules')});return True
    if path!='/api/settings': return False
    def reply(s,d): h.reply(s,d); return True
    if not hmac.compare_digest(h.headers.get('Authorization',''),'Bearer '+token): return reply(401,{'error':'Unauthorized'})
    try:
        with closing(connection()) as c,c:
            c.execute('CREATE TABLE IF NOT EXISTS settings_history (revision INTEGER PRIMARY KEY, created INTEGER NOT NULL, data TEXT NOT NULL)')
            if method=='GET':
                rows=c.execute('SELECT revision,created,data FROM settings_history ORDER BY revision DESC LIMIT 30').fetchall()
                return reply(200,{'revision':rows[0][0] if rows else 0,'data':json.loads(rows[0][2]) if rows else None,'history':[{'revision':r[0],'created':r[1]} for r in rows]})
            n=int(h.headers.get('Content-Length','0'))
            if not 0<n<=300000:return reply(413,{'error':'Invalid size'})
            j=json.loads(h.rfile.read(n)); expected=j['revision']
            if type(expected) is not int:raise ValueError()
            c.commit();c.execute('BEGIN IMMEDIATE')
            current=c.execute('SELECT COALESCE(MAX(revision),0) FROM settings_history').fetchone()[0]
            if expected!=current:return reply(409,{'error':'Revision conflict; reload first'})
            if method=='POST':
                row=c.execute('SELECT data FROM settings_history WHERE revision=?',(j['restore'],)).fetchone()
                if not row:return reply(404,{'error':'Version not found'})
                d=validate(json.loads(row[0]))
            else:d=validate(j['data'])
            c.execute('INSERT INTO settings_history VALUES(?,?,?)',(current+1,int(time.time()),json.dumps(d,ensure_ascii=False)));c.commit()
            return reply(200,{'revision':current+1,'data':d})
    except (ValueError,TypeError,KeyError,AttributeError):return reply(400,{'error':'Invalid settings'})
