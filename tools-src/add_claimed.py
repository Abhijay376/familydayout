# Claimed and paid listings show first.
# claimed-listings.json fields: url, name, suburb, suburb_url, category, directory, plan (free|local|regional),
#   payment (none|active|declined|cancelled), paid_until (YYYY-MM-DD), areas (suburb urls they asked for), blurb, tags.
# Free (or paid but not paying): own suburb page + own suburb's matching list page + directory category page.
# Paid and payment active and paid_until not passed: also every suburb in areas (up to 10 Local / 20 Regional),
#   on the suburb page and that suburb's matching category list page, labelled Sponsored.
import json,re,glob,os,html,datetime
R='/home/claude/fdo-repo'
C=json.load(open(R+'/claimed-listings.json'))
today=datetime.date.today().isoformat()
e=lambda x:html.escape(x,quote=False)
LIST_FOR={"Indoor play":["rainy-day"],"Cafe or restaurant":["cafes"],"Pool or water play":["pools"],"Playground":["playgrounds"],"Park":["parks"],
 "Cinema":["rainy-day"],"Climbing":["rainy-day","teens"],"Museum or gallery":["rainy-day"],"Library":["rainy-day"],"Shopping centre":["rainy-day"],
 "Skate, BMX or pump track":["teens"],"Zoo, farm or wildlife park":["school-holidays"],"Beach":["beach"]}
CAT_LABEL={"Indoor play":"Indoor play"}
CSS='.claimed{border:2px solid var(--great);border-radius:16px;padding:12px 14px;margin:14px 0;background:var(--surface)}.claimed h2{margin:0 0 8px;font-size:1.1rem}.claimed .cards{margin:0}.b-claimed{background:var(--great);color:#fff}.b-spons{background:#FFC93C;color:#1a1a1a}'
css=open(R+'/site.css').read()
if '.b-spons{' not in css:
    css=re.sub(r'\n\.claimed\{.*\n','\n',css); open(R+'/site.css','w').write(css+'\n'+CSS+'\n')
def paying(c): 
    lim={'local':10,'regional':20}.get(c.get('plan'),0)
    return lim if (lim and c.get('payment')=='active' and (not c.get('paid_until') or c['paid_until']>=today)) else 0
def card(c,p,spons):
    tags=''.join(f'<span class="ok">{e(t)}</span>' for t in c['tags'])
    b='<span class="badge b-spons">Sponsored</span> ' if spons else ''
    return (f'<li class="card">{b}<span class="badge b-claimed">✔ Claimed by owner</span> <a class="t" href="{p}{c["url"]}">{e(c["name"])}</a>'
            f'<div class="dist">{e(c["category"])} · {e(c["suburb"])} · <a href="{p}{c["directory"]}">More {e(c["category"].lower())}</a></div>'
            f'<div class="icons">{tags}</div><div class="why">{e(c["blurb"])}</div></li>')
def block(items,p,title):
    items=sorted(items,key=lambda x:(not x[1],x[0]['name']))  # sponsored first
    return f'<!--kdo-claimed--><section class="claimed" aria-label="{title}"><h2>{title}</h2><ul class="cards">'+''.join(card(c,p,s) for c,s in items)+'</ul></section><!--/kdo-claimed-->'
def clean(s): return re.sub(r'<!--kdo-claimed-->.*?<!--/kdo-claimed-->','',s,flags=re.S)
def prefix(rel): return '../'*rel.count('/')
# 1. wipe old blocks everywhere they were placed (tracked list), so lapsed payments drop off
TRACK=R+'/claimed-pages.txt'
old=open(TRACK).read().split() if os.path.exists(TRACK) else []
for rel in old:
    f=R+'/'+rel
    if os.path.exists(f):
        s=open(f).read(); t=clean(s)
        if t!=s: open(f,'w').write(t)
# 2. work out where each listing goes
place={}  # rel page -> list of (c, sponsored)
def add(rel,c,sp):
    if os.path.exists(R+'/'+rel): place.setdefault(rel,[]).append((c,sp))
for c in C:
    lim=paying(c)
    subs=[(c['suburb_url'],False)]+[(a,True) for a in c.get('areas',[])[:lim] if a!=c['suburb_url']] if lim else [(c['suburb_url'],False)]
    if lim: subs[0]=(c['suburb_url'],True)
    for su,sp in subs:
        add(su+'index.html',c,sp)
        for lp in LIST_FOR.get(c['category'],[]):
            add(su+lp+'/index.html',c,sp)
    add(c['directory']+'index.html',c,bool(lim))
# 3. write
done=[]
for rel,items in place.items():
    f=R+'/'+rel; s=clean(open(f).read()); p=prefix(rel)
    if rel.startswith('business-directory/'):
        s=s.replace('<h2>Listed now</h2>',block(items,p,'Claimed by the owner')+'<h2>Listed now</h2>',1)
    elif re.fullmatch(r'vic/[^/]+/index.html',rel):
        s=re.sub(r'(<main><h1>.*?</h1>\s*<p class="meta">.*?</p>(?:<!--kdo-spons-->.*?<!--/kdo-spons-->)?)',lambda m:m.group(1)+block(items,p,'Local businesses'),s,count=1,flags=re.S)
        cats=[]
        for c,_ in items:
            if c['directory'] not in cats: cats.append(c['directory']); 
        chips=''.join(f'<li><a class="chip" href="{p}{c["directory"]}">{e(c["category"])}</a></li>' for c in {c['directory']:c for c,_ in items}.values())
        s=s.replace('<ul class="chips"><li>','<ul class="chips"><!--kdo-claimed-->'+chips+'<!--/kdo-claimed--><li>',1)
    else:
        i=s.find('<ul class="cards">')
        if i<0: continue
        s=s[:i]+block(items,p,'Local businesses')+s[i:]
    open(f,'w').write(s); done.append(rel)
open(TRACK,'w').write('\n'.join(sorted(done))+'\n')
# 4. badge on the listing page itself
for c in C:
    f=R+'/'+c['url']+'index.html'; s=open(f).read()
    if 'b-claimed' not in s:
        s=s.replace('<span class="badge b-official">Details from the business</span>','<span class="badge b-claimed">✔ Claimed by owner</span> · <span class="badge b-official">Details from the business</span>',1)
        open(f,'w').write(s)
print('pages',len(done),done)
