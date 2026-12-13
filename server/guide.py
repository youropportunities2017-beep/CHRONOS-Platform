"""Public catalog retrieval only; no external AI or private account access."""
import json,re
from urllib.parse import urlsplit
from contextlib import closing

def handle(h,connection):
    if urlsplit(h.path).path != '/api/guide': return False
    try:
        n=int(h.headers.get('Content-Length','0'))
        if not 0<n<=4096: h.reply(413,{'error':'Invalid size'}); return True
        j=json.loads(h.rfile.read(n)); q=j['query']; role=j.get('role','angie')
        if not isinstance(q,str) or not 1<=len(q.strip())<=300 or role not in ('angie','minji'): raise ValueError()
        terms=set(re.findall(r'\w+',q.casefold()))
        with closing(connection()) as c: catalog=json.loads(c.execute('SELECT data FROM catalog WHERE id=1').fetchone()[0])
        results=[]
        for kind in ('opportunities','organizations','events','resources','learning'):
            for item in catalog[kind]:
                words=set(re.findall(r'\w+',json.dumps(item,ensure_ascii=False).casefold())); score=len(terms & words)
                if score: results.append((score,kind,item))
        results.sort(key=lambda r:-r[0]); h.reply(200,{'mode':'catalog-search','items':[{'kind':k,'title':i['title'],'url':i.get('url',''),'description':str(i.get('description',''))[:500]} for _,k,i in results[:5]]})
    except (ValueError,TypeError,KeyError,AttributeError): h.reply(400,{'error':'Invalid request'})
    return True
