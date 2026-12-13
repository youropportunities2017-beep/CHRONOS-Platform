"""Append-only public accounting ledger. No payment processing."""
import json, hmac, datetime
from contextlib import closing
from urllib.parse import urlsplit

def handle(h, connection, method, token):
    if urlsplit(h.path).path != '/api/fund': return False
    def reply(code,data): h.reply(code,data); return True
    if method not in ('GET','POST'): return reply(405,{'error':'Method not allowed'})
    try:
        with closing(connection()) as c, c:
            c.execute('CREATE TABLE IF NOT EXISTS fund_ledger(id INTEGER PRIMARY KEY, title TEXT NOT NULL, amount INTEGER NOT NULL CHECK(amount>0), kind TEXT NOT NULL CHECK(kind IN (\'income\',\'expense\')), date TEXT NOT NULL)')
            if method=='POST':
                if not hmac.compare_digest(h.headers.get('Authorization',''),'Bearer '+token): return reply(401,{'error':'Unauthorized'})
                n=int(h.headers.get('Content-Length','0'))
                if not 0<n<=8192: return reply(413,{'error':'Invalid size'})
                j=json.loads(h.rfile.read(n)); title=j['title'].strip(); amount=j['amount']; kind=j['kind']; date=j['date']; datetime.date.fromisoformat(date)
                if not 0<len(title)<=200 or type(amount) is not int or not 0<amount<=10**12 or kind not in ('income','expense'): raise ValueError()
                c.execute('INSERT INTO fund_ledger(title,amount,kind,date) VALUES(?,?,?,?)',(title,amount,kind,date)); return reply(201,{'ok':True})
            rows=[dict(zip(('id','title','amount','kind','date'),r)) for r in c.execute('SELECT id,title,amount,kind,date FROM fund_ledger ORDER BY date DESC,id DESC')]; income=sum(r['amount'] for r in rows if r['kind']=='income'); expense=sum(r['amount'] for r in rows if r['kind']=='expense'); return reply(200,{'items':rows,'income':income,'expense':expense,'balance':income-expense})
    except (ValueError,KeyError,TypeError,AttributeError): return reply(400,{'error':'Invalid ledger entry'})
