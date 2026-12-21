from pathlib import Path
from html import escape
import json
import hashlib
import shutil
ROOT=Path(__file__).resolve().parent
D=ROOT/'dist'
LANGS=('ja','en')
def read_data(name):
    return json.loads((ROOT/'data'/f'{name}.json').read_text(encoding='utf-8'))
def B2(value):
    return [value[k] for k in LANGS] if value is not None else None
site_data=read_data('site')
home_data=read_data('home')
map_data=read_data('campus_map')
research_data=read_data('research')
PAGES=[x['slug'] for x in site_data['pages']]
JP=[x['title']['ja'] for x in site_data['pages']]
EN=[x['title']['en'] for x in site_data['pages']]
NAME=B2(site_data['name'])
UNI=B2(site_data['affiliation'])
AMSEC=site_data['amsec']
STYLE_VERSION=hashlib.sha256((ROOT/'assets/style.css').read_bytes()).hexdigest()[:10]
def B(ja,en):return [ja,en]
def im(file,alt,lang,full=None,caption=None):
    prefix='../' if lang else ''
    img=f'<img src="{prefix}assets/images/{file}" alt="{escape(alt)}" loading="lazy">'
    if full:img=f'<a href="{prefix}assets/images/{full}" target="_blank" rel="noopener">{img}</a>'
    return f'<figure>{img}'+(f'<figcaption>{caption}</figcaption>' if caption else '')+'</figure>'
def words(items):return '<div class="keywords">'+''.join(f'<span>{escape(x)}</span>' for x in items)+'</div>'
def section(title,content,sub=''):return f'<section class="section"><div class="wrap"><div class="section-head"><h2>{title}</h2><span class="en-label">{sub}</span></div>{content}</div></section>'
def entry(title,body,lang,file=None,full=None,caption=None,id=None,cls=''):
    photo=im(file,title,lang,full,caption) if file else ''
    return f'<article class="entry {cls} {"noimg" if not file else ""}"'+(f' id="{id}"' if id else '')+f'>{photo}<div><h2>{title}</h2>{body}</div></article>'
def paras(*s):return ''.join(f'<p>{x}</p>' for x in s)
def title(t,l):return f'<div class="title"><div class="wrap"><h1>{(JP if l==0 else EN)[PAGES.index(t)]}</h1><p class="sub">{(EN if l==0 else JP)[PAGES.index(t)]}</p></div></div>'
def layout(page,body,l):
    root='../' if l else ''
    nav=''.join(f'<a href="{p}.html" class="{"active" if p==page else ""}"'+(' aria-current="page"' if p==page else '')+f'>{(JP if l==0 else EN)[i]}</a>' for i,p in enumerate(PAGES))
    lang=f'<a href="{root}{page}.html" class="{"active" if not l else ""}" hreflang="ja">JP</a><span>/</span><a href="{root}en/{page}.html" class="{"active" if l else ""}" hreflang="en">EN</a>'
    return f'''<!doctype html><html lang="{"en" if l else "ja"}"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{(JP if not l else EN)[PAGES.index(page)]} | {NAME[l]} — AMSEC</title><meta name="description" content="{NAME[l]} — {AMSEC}"><link rel="stylesheet" href="{root}assets/style.css?v={STYLE_VERSION}"></head><body><a class="skip" href="#main">{"Skip to content" if l else "本文へスキップ"}</a><header class="mast"><div class="wrap head identity-header"><a class="university-mark" href="https://www.gifu-u.ac.jp/{"en/" if l else ""}" aria-label="{"Gifu University official website" if l else "岐阜大学公式サイト"}"><img src="{root}assets/images/tokai-gifu-logo.jpg" alt="東海国立大学機構 / 岐阜大学" width="711" height="165"></a><div class="lab-identity"><a class="affiliation-link" href="https://www.eng.gifu-u.ac.jp/denkidenshi/"><span class="affiliation-line">{B("工学部","Faculty of Engineering")[l]}</span><span class="affiliation-dept">{B("電気電子・情報工学科","Department of Electrical, Electronic and Computer Engineering")[l]}</span><span class="affiliation-course">{B("電気電子コース","Electrical and Electronic Course")[l]}</span><span class="affiliation-group">{escape(site_data["group"][LANGS[l]])}</span></a><img class="lab-symbol" src="{root}assets/images/diamond-anvil-20261221.png" alt="{B("ダイヤモンドアンビルの模式図","Diamond anvil schematic")[l]}" width="542" height="526"><a class="lab-name" href="index.html">{NAME[l]}<span class="lab-expansion">{escape(AMSEC)}</span></a></div><div class="header-controls"><div class="language">{lang}</div><button class="menu" aria-expanded="false" aria-controls="navigation">{"Menu" if l else "メニュー"}</button></div><nav id="navigation" class="nav" aria-label="{"Main navigation" if l else "メインナビゲーション"}">{nav}</nav></div></header><main id="main">{body}</main><footer class="foot"><div class="wrap"><div><strong>{NAME[l]}</strong><br>{UNI[l]}<br>{'1-1 Yanagido, Gifu 501-1193, Japan' if l else '〒501-1193 岐阜県岐阜市柳戸1番1号'}</div><div><a href="access.html">{EN[-1] if l else JP[-1]}</a><br>© 2026 Sasaki–Sakata–Bae Laboratory, Gifu University</div></div></footer><script src="{root}assets/app.js" defer></script></body></html>'''
home_intro=B2(home_data['intro'])
home_extra=B2(home_data['extra'])
home_long=B2(home_data['long'])
research=[(B2(x['title']),B2(x['description']),x['image'],B2(x['caption'])) for x in research_data['topics']]
topics=[[x['card_title'][lang] for x in research_data['topics']] for lang in LANGS]
news=sorted(read_data('news'),key=lambda x:x['date'],reverse=True)
def home(l):
    r='../' if l else ''
    hero=f'<section class="hero"><div class="wrap hero-grid"><div><h1>{NAME[l]}</h1>{paras(home_intro[l],home_extra[l])}<p class="affil">{UNI[l]}<br>{AMSEC}</p><div class="actions"><a class="btn" href="research.html">{B("研究内容を見る","Explore research")[l]}</a><a class="btn secondary" href="staff.html">{B("教員紹介","Faculty members")[l]}</a></div></div><div><div class="hero-img"><img src="{r}assets/images/experiment.png" alt="{B("研究室のレーザー実験とDAC電気抵抗測定","Original laboratory laser experiment and DAC electrical resistance measurement")[l]}"></div></div></div></section>'
    cards=[]
    for i,(t,b,f,c) in enumerate(research):
        image=f'<div class="img"><img src="{r}assets/images/{f}" alt="{escape(c[l])}" loading="lazy"></div>' if f else ''
        desc=research_data['topics'][i]['card_description'][LANGS[l]]
        cards.append(f'<article class="research-card {"" if f else "theme"}">{image}<div class="body"><h3>{topics[l][i]}</h3><p>{desc}</p><a href="research.html#topic{i+1}">{B("研究内容","Research")[l]}</a></div></article>')
    ns='<div class="news">'+''.join(f'<div class="news-row"><time class="date" datetime="{n["date"]}">{n["date"].replace("-",".")}</time><span><a href="{escape(n["source"],quote=True)}">{escape(n["title"][LANGS[l]])}</a></span></div>' for n in news)+'</div>'
    return hero+section(B('研究内容','Research')[l],'<div class="cols">'+''.join(cards)+'</div>','Research' if not l else '')+section(B('新着情報','News')[l],ns,'News' if not l else '')+section(B('研究室について','About the laboratory')[l],f'<div class="intro">{paras(*home_long[l].split(chr(10)+chr(10)))}</div>')
def research_page(l):
    overview=B2(research_data['overview'])
    ex=B2(research_data['computational_detail'])
    cards=[]
    for i,(t,b,f,c) in enumerate(research):
        body=paras(b[l])+(paras(ex[l]) if i==2 else '')
        card=entry(t[l],body,l,f,full=f if i==2 else None,caption=c[l] if c else None,id=f'topic{i+1}')
        cards.append(card)
    return title('research',l)+f'<div class="wrap main"><div class="intro"><h2>{B("概要","Overview")[l]}</h2>{paras(overview[l],home_extra[l])}</div><div class="entries">{"".join(cards)}</div></div>'
eq=[(B2(x['title']),B2(x['description']),x['image'],x['full_image'],B2(x['caption'])) for x in read_data('equipment')]
def equipment(l):
    cards=[entry(t[l],b[l] if '<ul>' in b[l] else paras(b[l]),l,f,full,c[l] if c else None) for t,b,f,full,c in eq]
    return title('equipment',l)+f'<div class="wrap main"><div class="entries">{"".join(cards)}</div></div>'
faculty_data=read_data('faculty')
profiles=[(B2(x['name']),B2(x['role']),B2(x['description']),B2(x['societies']),x['image'],x['researchmap']) for x in faculty_data]
def faculty(l):
    rows=[]
    for i,(n,role,desc,info,f,url) in enumerate(profiles):
        body=f'<p class="role">{role[l]}</p><h2>{n[l]}</h2>'+paras(*[v for v in (desc[l],info[l]) if v])
        if url:
            links=f'<a href="{url}?lang={"en" if l else "ja"}">researchmap</a>'
            links+=''.join(f'<a href="{escape(url,quote=True)}">{escape(label)}</a>' for label,url in faculty_data[i]['links'].items())
            body+=f'<div class="profile-links">{links}</div>'
        rows.append(f'<article class="entry faculty">'+im(f,n[l],l)+f'<div>{body}</div></article>')
    return title('staff',l)+f'<div class="wrap main"><div class="entries">{"".join(rows)}</div></div>'
def campus_map(l):
    lang=LANGS[l]
    root='../' if l else ''
    image=f'{root}assets/images/{map_data["image"]}'
    markers=''.join(f'<g><circle cx="{b["x"]}" cy="{b["y"]}" r="12" fill="{b["color"]}" stroke="white" stroke-width="2"/><text x="{b["x"]}" y="{b["y"]+4}" text-anchor="middle" fill="white" font-size="12" font-weight="700">{b["id"]}</text></g>' for b in map_data['buildings'])
    svg=f'<svg class="campus-detail" viewBox="{map_data["detail_viewbox"]}" role="img" aria-label="{escape(map_data["intro"][lang],quote=True)}"><image href="{image}" width="{map_data["width"]}" height="{map_data["height"]}"/>{markers}</svg>'
    cards=''.join(f'<article class="map-location"><h3><span class="map-key" style="background:{b["color"]}">{b["id"]}</span>{escape(b["title"][lang])}</h3>'+paras(*[escape(t) for t in b['details'][lang].splitlines()])+'</article>' for b in map_data['buildings'])
    overview=im(map_data['image'],B('岐阜大学公式キャンパスマップ','Official Gifu University campus map')[l],l,map_data['image'])
    return paras(escape(map_data['intro'][lang]))+f'<div class="campus-layout">{svg}<div class="map-locations">{cards}</div></div>'+paras(escape(map_data['note'][lang]))+f'<details class="campus-overview"><summary>{B("キャンパス全体図を開く","Show the full campus map")[l]}</summary>{overview}</details><p class="map-source"><a href="{map_data["source"]}">{B("出典：岐阜大学 公式キャンパスマップ","Source: Gifu University official campus map")[l]}</a> · <a href="{map_data["building_source"]}">{B("工学部公式配置図","Official Engineering building plans")[l]}</a></p>'
def access(l):
    rows=[(B('所属','Affiliation'),UNI[l])]+[(B2(x['label']),x['value'][LANGS[l]]) for x in read_data('access')]
    table='<table class="access-table">'+''.join(f'<tr><th scope="row">{t[l]}</th><td>{b}</td></tr>' for t,b in rows)+'</table>'
    return title('access',l)+f'<div class="wrap main"><div class="intro"><h2>{B("研究室へのアクセス","Laboratory access")[l]}</h2>{table}</div><div class="intro"><h2>{B("岐阜大学 構内図","Gifu University campus map")[l]}</h2>{campus_map(l)}</div></div>'
funcs={'index':home,'research':research_page,'equipment':equipment,'staff':faculty,'access':access}
D.mkdir(parents=True,exist_ok=True)
expected_html={D/(f'en/{slug}.html' if lang=='en' else f'{slug}.html') for lang in LANGS for slug in PAGES}
for stale in set(D.rglob('*.html'))-expected_html:
    stale.unlink()
shutil.copytree(ROOT/'assets',D/'assets',dirs_exist_ok=True)
(D/'.nojekyll').touch()
for l in [0,1]:
    out=D/('en' if l else '')
    out.mkdir(parents=True,exist_ok=True)
    for slug in PAGES:(out/f'{slug}.html').write_text(layout(slug,funcs[slug](l),l),encoding='utf-8')
print('Generated',len(PAGES)*2,'pages')
