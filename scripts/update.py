"""Collect public RSS/Atom headlines; never copy full articles."""
import concurrent.futures, datetime as dt, json, pathlib, re, urllib.request, urllib.parse, calendar, html, unicodedata
import feedparser
ROOT=pathlib.Path(__file__).resolve().parents[1]
UTC=dt.timezone.utc
sources=json.loads((ROOT/'sources.json').read_text(encoding='utf-8'))
file=ROOT/'data.js'
try: old=json.loads(file.read_text(encoding='utf-8').removeprefix('window.SALON_DATA = ').strip().removesuffix(';'))
except (OSError,ValueError): old={}
def clean(s): return ' '.join(html.unescape(re.sub(r'<[^>]+>',' ',str(s or ''))).split())
def normalized(s): return ''.join(c for c in unicodedata.normalize('NFKD',s.casefold()) if c.isalnum())
def url_for(s):
    p=urllib.parse.urlsplit(s)
    if p.scheme not in ('http','https') or not p.netloc: return ''
    query=urllib.parse.urlencode([(k,v) for k,v in urllib.parse.parse_qsl(p.query,keep_blank_values=True) if not k.startswith('utm_') and k not in ('ref','source','fbclid')])
    return urllib.parse.urlunsplit((p.scheme,p.netloc,p.path,query,''))
def collect(s):
    if not s['feed']: return s['id'],[],{'ok':None,'message':'Direct link only'}
    try:
        req=urllib.request.Request(s['feed'],headers={'User-Agent':'MySalonRSS/1.0 (public feed reader)','Accept':'application/rss+xml, application/atom+xml, application/xml, text/xml, */*'})
        with urllib.request.urlopen(req,timeout=22) as response:
            raw=response.read(6_000_001)
            if len(raw)>6_000_000: raise ValueError('Feed exceeds size limit')
        f=feedparser.parse(raw)
        if not f.version and not f.entries: raise ValueError('Response is not a recognizable RSS or Atom feed')
        results=[]
        for e in f.entries[:100]:
            title=clean(e.get('title')); link=url_for(e.get('link','')); author=clean(e.get('author',''))
            if not title or not link: continue
            if s.get('match') and normalized(s['match']) not in normalized(author): continue
            stamp=e.get('published_parsed') or e.get('updated_parsed')
            date=dt.datetime.fromtimestamp(calendar.timegm(stamp),UTC).isoformat().replace('+00:00','Z') if stamp else None
            results.append({'source':s['id'],'title':title,'url':link,'date':date,'author':author or s['name']})
        return s['id'],results,{'ok':True,'message':f'{len(results)} matching headlines received' + (' (check author filter if unexpectedly empty)' if not results and s.get('match') else '')}
    except Exception as e: return s['id'],[],{'ok':False,'message':f'{type(e).__name__}: {str(e)[:150]}'}
if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool: result=list(pool.map(collect,sources))
    current={s['id'] for s in sources}; merged={a['url']:a for a in old.get('articles',[]) if a['source'] in current}
    status={}
    for sid,items,st in result:
        status[sid]=st; print(sid,st['message'])
        for a in items: merged[a['url']]=a
    articles=[]
    for sid in current:
        articles.extend(sorted((a for a in merged.values() if a['source']==sid),key=lambda a:a.get('date') or '',reverse=True)[:50])
    articles.sort(key=lambda a:a.get('date') or '',reverse=True)
    now=dt.datetime.now(UTC).isoformat().replace('+00:00','Z')
    data={'updated':now,'sources':sources,'articles':articles,'status':status,'seed':False}
    file.write_text('window.SALON_DATA = '+json.dumps(data,ensure_ascii=True)+';\n',encoding='utf-8')
    print(f'{len(articles)} retained headlines; {sum(x[2]["ok"] is True for x in result)} successful feeds')
