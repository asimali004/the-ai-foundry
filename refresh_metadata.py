"""Refresh public repository metadata in batches; no credentials required."""
import csv, json, time, urllib.parse, urllib.request, urllib.error
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent
P = ROOT / 'resources.csv'
rows = list(csv.DictReader(P.open(encoding='utf-8')))
fields = list(rows[0])
for field in ['forks_at_check','primary_language','license_spdx','metadata_checked_utc']:
    if field not in fields:
        fields.append(field)
cache = ROOT / 'metadata-cache.json'
stamp = datetime.now(timezone.utc).strftime('%Y-%m-%d')
data = json.loads(cache.read_text()) if cache.exists() else {}
data = {k:v for k,v in data.items() if v.get('metadata_checked_utc')==stamp}
def query(batch):
    names = [r['repository'] for r in batch]
    url = 'https://api.github.com/search/repositories?' + urllib.parse.urlencode({'q':' '.join('repo:'+n for n in names),'per_page':100})
    req = urllib.request.Request(url,headers={'Accept':'application/vnd.github+json','User-Agent':'AI-engineering-resource-index'})
    while True:
        try:
            with urllib.request.urlopen(req,timeout=30) as response:
                result = json.load(response)
                return result.get('items',[])
        except urllib.error.HTTPError as exc:
            if exc.code in (403,429) and (exc.headers.get('X-RateLimit-Remaining')=='0' or exc.headers.get('Retry-After')):
                pause = max(2,int(exc.headers.get('Retry-After','0')),int(exc.headers.get('X-RateLimit-Reset',time.time()))-int(time.time())+2)
                print('Rate-limit wait:',pause,flush=True);time.sleep(pause)
            elif exc.code in (414,422) and len(batch)>1:
                mid=len(batch)//2
                return query(batch[:mid])+query(batch[mid:])
            else: raise
        except (TimeoutError,urllib.error.URLError) as exc:
            print('Retry:',exc,flush=True);time.sleep(5)
def refresh(batch):
    found=query(batch)
    by_id={str(x['id']):x for x in found}
    for r in batch:
        aid=r['repository_id']
        x=by_id.get(aid)
        if x:
            assert x['full_name'].casefold()==r['repository'].casefold()
            data[aid]={'stars_at_check':x['stargazers_count'],'forks_at_check':x['forks_count'],'last_push_utc':x.get('pushed_at') or '', 'primary_language':x.get('language') or '', 'license_spdx':(x.get('license') or {}).get('spdx_id') or '', 'metadata_checked_utc':stamp}
    cache.write_text(json.dumps(data,indent=1))
    print(len(data),'/',len(rows),'verified metadata records',flush=True)
missing=[r for r in rows if r['repository_id'] not in data]
for i in range(0,len(missing),80):
    refresh(missing[i:i+80])
still=[r for r in rows if r['repository_id'] not in data]
for i in range(0,len(still),12):
    refresh(still[i:i+12])
for r in rows:
    if r['repository_id'] not in data:
        try:
            with urllib.request.urlopen('https://api.github.com/repositories/'+r['repository_id'],timeout=15) as f:
                x=json.load(f)
            if str(x['id'])==r['repository_id'] and x['full_name'].casefold()==r['repository'].casefold():
                data[r['repository_id']]={'stars_at_check':x['stargazers_count'],'forks_at_check':x['forks_count'],'last_push_utc':x.get('pushed_at') or '', 'primary_language':x.get('language') or '', 'license_spdx':(x.get('license') or {}).get('spdx_id') or '', 'metadata_checked_utc':stamp}
        except (urllib.error.URLError,TimeoutError) as e:
            print('Metadata unavailable for',r['repository'],e)
    r.update(data.get(r['repository_id'],{}))
    for f in fields:r.setdefault(f,'')
tmp=P.with_suffix('.csv.tmp')
with tmp.open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
tmp.replace(P)
print('Complete:',sum(bool(r['metadata_checked_utc']) for r in rows),'missing:',[r['repository'] for r in rows if not r['metadata_checked_utc']],flush=True)
