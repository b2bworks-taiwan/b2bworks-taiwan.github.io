import json,html,re
from datetime import datetime
E=html.escape;O=json.load(open('orders.json',encoding='utf-8'));M=json.load(open('map.json'))
for o in O:
    assert re.match(r'^\d{4}[A-Z]$',o['id']) and o['src'].startswith('https://') and o['known'] and o['unknown'],o['id'];datetime.fromisoformat(o['dl'])
assert len({o['id'] for o in O})==len(O)
O.sort(key=lambda o:(o['st']!='open',),);j=json.dumps(O,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open('out/data.js','w',encoding='utf-8').write('const ORDERS='+j+';\nconst LAND='+json.dumps(M['d'])+';\n')
A='<h2>海外螺絲扣件採購</h2>'+''.join(f'<article id="d-{o["id"]}"><h3>{E(o["c"])}：{E(o["t"])}</h3><p lang="en">{E(o["en"])}</p><p>買方：{E(o["buyer"])}。截止：{o["dl"][:10]}。適合：{E(o["fit"])}。</p><p>已確認：{E("；".join(o["known"]))}。還不知道：{E("；".join(o["unknown"]))}。</p><p>{E(o["how"])}</p></article>' for o in O)
for a,b in (('index.tpl.html','index.html'),('tracker.tpl.html','tracker.html')):open('out/'+b,'w',encoding='utf-8').write(open(a,encoding='utf-8').read().replace('{{ARTICLES}}',A))
for f in('base.css','lib.js'):open('out/'+f,'w').write(open(f).read())
t=open('en.src.html').read().replace('href="factory.html"','href="index.html"').replace('https://b2bworks-taiwan.github.io/factory.html','https://b2bworks-taiwan.github.io/').replace('<link rel="canonical" href="https://b2bworks-taiwan.github.io/"','<link rel="canonical" href="https://b2bworks-taiwan.github.io/en.html"')
open('out/en.html','w').write(t);print(len(O),'張')
