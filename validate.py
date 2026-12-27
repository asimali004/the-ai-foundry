"""Verify the resource index and generated Markdown without network calls."""
from collections import Counter
from pathlib import Path
from build_readme import ROOT, SECTIONS, read_rows, render
rows=read_rows()
assert rows,'Empty index'
assert len({r['repository_id'] for r in rows})==len(rows),'Duplicate repository IDs'
assert len({r['url'].casefold() for r in rows})==len(rows),'Duplicate URLs'
assert set(r['category'] for r in rows)==set(SECTIONS),'Category mismatch'
for i,r in enumerate(rows,1):
 assert int(r['number'])==i and r['repository_id'].isdigit()
 assert r['url']=='https://github.com/'+r['repository']
 assert r['visibility']=='public' and r['archived'].lower()=='false'
 assert r['level'] in ('Beginner','Intermediate','Advanced')
 assert r['verified_utc_date'] and r['verification_method']
 for key in ('stars_at_check','forks_at_check'):
  assert not r[key] or (r[key].isdigit() and int(r[key])>=0)
 assert not (r['stars_at_check'] or r['forks_at_check']) or r['metadata_checked_utc']
assert (ROOT/'README.md').read_text(encoding='utf-8')==render(rows),'README differs; run python3 build_readme.py'
print(f'Validated {len(rows)} distinct resource rows, {len(SECTIONS)} tables, and exact CSV/README parity.')
