#!/usr/bin/env python3
"""Static build. Run from repo root: python3 build/build.py  (needs Pillow). Output: root html + assets/ + thumbs/"""
import json,os,re,random,shutil,html
from pathlib import Path
from PIL import Image
R=Path(__file__).resolve().parent.parent
C=R/'content'
SITE='Bea Villalobos'
NAV=[('graphics','Graphics'),('shoots','Shoots'),('articles','Articles'),('about',"Let's talk")]
LINES={'globe-telecom':'Commercial project · Globe Telecom'}   # short line per set (edit)
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500&family=Martian+Mono:wght@300;400&display=swap" rel="stylesheet">'
esc=html.escape
def thumb(rel):
    src=C/rel; dst=R/'thumbs'/rel
    if not dst.exists():
        dst.parent.mkdir(parents=True,exist_ok=True)
        im=Image.open(src); im.thumbnail((720,720)); im.save(dst,'WEBP',quality=75)
    return '/thumbs/'+rel
def load(d):
    m=json.load(open(C/d/'meta.json')); ims=m['images']
    # graphics sets start with a Notion title-card screenshot: skip it
    if d.startswith('graphics') and ims and ims[0]['original_name'].startswith('Screenshot_') and len(ims)>1:
        ims=ims[1:]
    return dict(slug=Path(d).name,title=m['title'],props=m.get('properties',{}),
        imgs=['/content/%s/%s'%(d,i['file']) for i in ims],
        th=[thumb('%s/%s'%(d,i['file'])) for i in ims],embeds=m.get('embeds',[]))
def sets(*dirs):
    out=[]
    for g in dirs:
        for p in sorted((C/g).glob('*/meta.json')):
            s=load(str(p.parent.relative_to(C)));s['g']=g.split('/')[-1] if False else g;out.append(s)
    return out
def page(path,title,body,desc='Visuals + story. Portfolio of Bea Villalobos.',data=None,extra='',cls='',head=''):
    nav=''.join('<a href="/%s/"%s>%s</a>'%(k,' class="on"' if path==k else '',v) for k,v in NAV)
    h='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title><meta name="description" content="%s"><meta property="og:title" content="%s"><meta property="og:description" content="%s">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 10 10'><text y='9' font-size='9'>⚪</text></svg>">
%s%s<link rel="stylesheet" href="/assets/style.css"></head><body class="%s"><nav><a href="/">%s</a><div class="r">%s</div></nav>
%s%s<script>window.DATA=%s;</script><script src="/assets/app.js"></script></body></html>'''%(
        esc(title),esc(desc),esc(title),esc(desc),FONTS,head,cls,SITE.lower(),nav,body,extra,json.dumps(data or {}))
    out=R/path/'index.html' if path else R/'index.html'
    out.parent.mkdir(parents=True,exist_ok=True);out.write_text(h)
def scatter(items,seed,hrefs=True):
    out=[]
    for k,it in enumerate(items):
        r=random.Random('%s%d'%(seed,k))
        w=r.choice([13,16,19,23]);rot=r.uniform(-3.2,3.2);dy=r.randint(0,9)
        st='width:%dvw;transform:rotate(%.1fdeg);margin-top:%dvh'%(w,rot,dy)
        out.append(it(st))
    return ''.join(out)
def tile(s,st,link=None):
    lab='<span class="lab">%s</span>'%esc(s['title'])
    return '<a class="t" data-g="%s" data-slug="%s" href="#%s" style="%s"><img loading="lazy" src="%s" alt="%s">%s</a>'%(s['g'],s['slug'],s['slug'],st,s['th'][0],esc(s['title']),lab)
def panel_data(ss):
    d={}
    for s in ss:
        e=dict(title=s['title'],line=LINES.get(s['slug'],''),g=s['g'])
        if s['imgs']:e.update(imgs=s['imgs'],th=s['th'])
        yt=[re.search(r'youtu\.be/([\w-]+)',u).group(1) for u in s['embeds'] if 'youtu' in u]
        if yt:e['yt']=yt
        d[s['slug']]=e
    return d
# assets
(R/'assets').mkdir(exist_ok=True)
for f in ('style.css','app.js'):shutil.copy(R/'build'/f,R/'assets'/f)
PANEL='<div id="panel"></div><div id="lb"><img alt=""></div>'
# graphics
G=[s for s in sets('graphics/internships','graphics/organizations','graphics/personal') if s['imgs']]
for s in G:s['g']='design'
I=[s for s in sets('graphics/illustration') if s['imgs']]
for s in I:s['g']='illustration'
gs=G+I
tabs='<div class="tabs"><a href="#" data-g="design">01 design</a><a href="#" data-g="illustration">02 illustration</a></div>'
page('graphics','Graphics | Bea Villalobos',tabs+'<div class="pg"><div class="sc">'+scatter([lambda st,s=s:tile(s,st) for s in gs],'g')+'</div></div>'+PANEL,data=panel_data(gs))
# shoots
P=[s for s in sets('shoots/photo') if s['imgs']]
for s in P:s['g']='photo'
V=[]
for s in sets('shoots/video'):
    yts=[re.search(r'youtu\.be/([\w-]+)',u).group(1) for u in s['embeds'] if 'youtu' in u]
    for n,y in enumerate(yts,1):
        V.append(dict(slug='montage-%d'%n,title='Montage %02d'%n,g='video',imgs=[],th=['https://i.ytimg.com/vi/%s/hqdefault.jpg'%y],embeds=['https://youtu.be/'+y]))
ss=P+V
tabs='<div class="tabs"><a href="#" data-g="photo">01 photo</a><a href="#" data-g="video">02 video</a></div>'
page('shoots','Shoots | Bea Villalobos',tabs+'<div class="pg"><div class="sc">'+scatter([lambda st,s=s:tile(s,st) for s in ss],'s')+'</div></div>'+PANEL,data=panel_data(ss))
# articles
A=json.load(open(R/'build'/'articles.json'))
body='<div class="ar">'
for i,(sec,rows) in enumerate(A.items(),1):
    body+='<section><h3>%02d %s</h3>'%(i,esc(sec.lower()))
    body+=''.join('<a class="row" href="%s" target="_blank" rel="noopener"><b>%s</b><span>%s</span></a>'%(esc(u),esc(t),esc(b)) for t,u,b in rows) if rows else '<span class="lab" style="color:var(--mut)">coming soon</span>'
    body+='</section>'
page('articles','Articles | Bea Villalobos',body+'</div>')
# home
HF='<link href="https://fonts.googleapis.com/css2?family=Bagel+Fat+One&family=Caveat:wght@700&family=DM+Serif+Display:ital@1&family=Fraunces:ital,opsz,wght@1,144,800&family=Gloock&family=Instrument+Serif:ital@1&family=Pacifico&family=Rubik+Mono+One&family=Syne:wght@800&display=swap" rel="stylesheet">'
home=json.load(open(C/'home/meta.json'))['images']
hp=['/content/home/'+i['file'] for i in home]
cov=[s for s in gs+P if s['imgs']]
random.Random('home').shuffle(cov)
items=[]
for p in hp:items.append(('',p,''))
for s in cov[:13]:
    pg='graphics' if s['g'] in('design','illustration') else 'shoots'
    items.append(('/%s/#%s'%(pg,s['slug']),s['th'][0],s['title']))
random.Random('hm').shuffle(items)
cells=''
for k,(href,src,alt) in enumerate(items[:28]):
    r=random.Random('g%d'%k);rot=r.uniform(-4.5,4.5)
    im='<img loading="lazy" src="%s" alt="%s" style="transform:rotate(%.1fdeg)">'%(src,esc(alt),rot)
    cells+=('<a class="g" href="%s">%s</a>'%(href,im)) if href else '<div class="g">%s</div>'%im
body='<div id="bg"><video muted loop playsinline preload="auto" src="/assets/landing.mp4"></video></div><h1 id="nm">Bea Villalobos</h1><div class="hero"></div><div class="bl mono">scroll &darr;</div><div class="scroll"><p class="lead">visuals + story.</p><div class="gd">'+cells+'</div></div>'
page('','Bea Villalobos | visuals + story',body,head=HF,extra='<script>window.HOME=%s</script>'%json.dumps(hp))
# about
me=[p for p in hp if 'self_portrait' in p][0]
body='''<div class="ab"><img src="%s" alt="Bea Villalobos"><div><p class="b">Growth Marketing Analyst at Jia Financing Inc. UPLB Communication Arts, Magna Cum Laude. 3+ years in graphics, writing, and strategy. Open to creative roles in brand growth &amp; storytelling.</p>
<div class="k mono"><a href="mailto:beav@yahoo.com">beav@yahoo.com</a><a href="https://www.linkedin.com/in/beavillalobos" target="_blank" rel="noopener">linkedin</a><a href="https://www.instagram.com/b34vi/" target="_blank" rel="noopener">instagram</a><span>philippines · <span id="lt"></span></span></div></div></div>'''%me
page('about','About & Contact | Bea Villalobos',body,desc='About and contact: Bea Villalobos, growth marketing analyst. Graphics, photo, video and writing.')
print('ok',len(gs),len(P),len(V))
