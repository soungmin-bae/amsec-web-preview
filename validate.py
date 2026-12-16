"""Offline checks for bilingual content, generated HTML and assets."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from datetime import date
import hashlib
import json

ROOT=Path(__file__).resolve().parent
DIST=ROOT/'dist'
def read(name): return json.loads((ROOT/'data'/f'{name}.json').read_text(encoding='utf-8'))
def check_pairs(item):
    if isinstance(item,dict):
        if 'ja' in item or 'en' in item:
            assert set(('ja','en')) <= item.keys(), f'Missing language: {item}'
            assert isinstance(item['ja'],str) and isinstance(item['en'],str)
        for v in item.values(): check_pairs(v)
    elif isinstance(item,list):
        for v in item: check_pairs(v)
for f in (ROOT/'data').glob('*.json'): check_pairs(json.loads(f.read_text(encoding='utf-8')))
for n in read('news'):
    date.fromisoformat(n['date'])
    assert n['title']['ja'] and n['title']['en']
    assert urlsplit(n['source']).scheme in ('http','https'), n
class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids=set(); self.refs=[]; self.lang=None
        self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='html': self.lang=a.get('lang')
        if 'id' in a: self.ids.add(a['id'])
        for k in ('href','src'):
            if a.get(k): self.refs.append(a[k])
        if tag=='img': assert a.get('alt'), f'Missing image alt: {a}'
slugs=[x['slug'] for x in read('site')['pages']]
expected={DIST/(f'en/{s}.html' if lang=='en' else f'{s}.html') for lang in ('ja','en') for s in slugs}
actual=set(DIST.rglob('*.html'))
assert expected==actual, f'Unexpected HTML: {actual^expected}'
pages={p.resolve():Page(p) for p in expected}
links=0
for p,doc in pages.items():
    lang='en' if p.parent.name=='en' else 'ja'
    assert doc.lang==lang
    assert 'main' in doc.ids and 'navigation' in doc.ids
    for ref in doc.refs:
        u=urlsplit(ref)
        if u.scheme or u.netloc: continue
        assert not u.path.startswith('/'), f'Absolute path would break nested preview: {p}: {ref}'
        target=(p.parent/unquote(u.path)).resolve() if u.path else p
        assert target.is_relative_to(DIST.resolve()), ref
        assert target.exists(), f'{p}: missing {ref}'
        if u.fragment and target in pages:
            assert unquote(u.fragment) in pages[target].ids, f'{p}: missing anchor {ref}'
        links+=1
    counterpart=(DIST/p.name if lang=='en' else DIST/'en'/p.name).resolve()
    assert any((p.parent/unquote(urlsplit(r).path)).resolve()==counterpart for r in doc.refs if not urlsplit(r).scheme and urlsplit(r).path), f'No language counterpart: {p}'
files=list((ROOT/'assets').rglob('*'))
assets=0
for p in files:
    if p.is_file():
        copy=DIST/p.relative_to(ROOT)
        assert copy.is_file() and hashlib.sha256(p.read_bytes()).digest()==hashlib.sha256(copy.read_bytes()).digest(), p
        assets+=1
assert (DIST/'.nojekyll').is_file()
print(f'PASS: {len(pages)} bilingual pages, {links} internal references, {assets} identical source/deployed assets, news sources and paired language data.')
