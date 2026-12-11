import os,re,json,html
from collections import defaultdict
R='/home/claude/fdo-repo'; BASE='https://www.familydayout.com.au/'
D=json.load(open('/home/claude/biz_places.json'))
T=open(R+'/list-your-venue/index.html',encoding='utf-8').read()
e=lambda x:html.escape(x,quote=False)
IND=[
 # slug, type, title, short, who, intro_parents, intro_owners, extra faq
 ("cafes-restaurants","Cafe or restaurant","Family-friendly cafes and restaurants","Cafes and restaurants","cafes and restaurants",
  "Cafes and restaurants across Victoria that families visit, from local cafes near playgrounds to family restaurants and takeaway spots. Pick your council area to see every one.",
  "Run a cafe or restaurant that welcomes kids? Parents search here for places with high chairs, kids' menus, play corners and room for prams. List free and tell them what you offer.",
  ("What should my cafe listing say?","Tell parents what makes it easy with kids: high chairs, a kids' menu, a play corner, pram space, baby change and outdoor seating.")),
 ("indoor-play-centres","Indoor play","Indoor play centres","Indoor play centres","indoor play centres",
  "Indoor play centres, trampoline parks, bowling and other indoor fun across Victoria. Good for rainy, cold and very hot days.",
  "Own an indoor play centre, trampoline park or kids' activity centre? Parents look here when the weather turns. List free, add your passes and prices, and show up on rainy-day pages.",
  ("Can I show my session times and passes?","Yes. Local and Regional plans show opening hours, prices and passes, plus a booking link.")),
 ("climbing-gyms","Climbing","Climbing gyms","Climbing gyms","climbing gyms",
  "Bouldering and rope climbing gyms across Victoria where kids can climb, have a party or join a class.",
  "Run a climbing gym with kids' sessions, classes or parties? Parents of older kids and teens search here. List free and add your kids' programs.",
  ("Can I list kids' classes and holiday programs?","Yes. Add them to your listing, and on paid plans they can also show on our What's on pages.")),
 ("cinemas","Cinema","Cinemas","Cinemas","cinemas",
  "Cinemas across Victoria, including ones with kids' sessions, cheap Tuesdays and sensory-friendly screenings.",
  "Run a cinema? Parents look for kids' sessions, baby sessions and sensory-friendly screenings. List free and tell them what you run.",
  ("Can I list baby or sensory-friendly sessions?","Yes. Add them to your listing so parents searching for them can find you.")),
 ("zoos-farms-wildlife-parks","Zoo, farm or wildlife park","Zoos, farms and wildlife parks","Zoos, farms and wildlife parks","zoos, farms and wildlife parks",
  "Zoos, open farms, animal parks and wildlife sanctuaries across Victoria for a full day out.",
  "Run a farm, animal park or wildlife sanctuary? These are big family days out and parents plan ahead. List free and add your prices, feeding times and school holiday programs.",
  ("Can I add feeding times and school holiday events?","Yes. Add them to your listing, and paid plans can put events on our What's on pages.")),
 ("museums-galleries","Museum or gallery","Museums and galleries","Museums and galleries","museums and galleries",
  "Museums, galleries and science centres across Victoria with things for kids to see and do.",
  "Run a museum, gallery or science centre? Parents look for hands-on spaces, kids' trails and holiday programs. List free and tell them what's on for kids.",
  ("Can I list school holiday programs?","Yes. Add them to your listing, and paid plans can put them on our What's on pages.")),
 ("pools-water-parks","Pool or water play","Pools and water parks","Pools and water parks","pools and water parks",
  "Swimming pools, aquatic centres, water parks and splash pads across Victoria.",
  "Run a pool, aquatic centre, water park or swim school? Parents search here all summer. List free and add your hours, entry prices and lessons.",
  ("Can swim schools list here?","Yes. Swim schools and learn-to-swim programs can list free and add lesson times and prices.")),
 ("shopping-centres","Shopping centre","Shopping centres","Shopping centres","shopping centres",
  "Shopping centres across Victoria with play areas, parents' rooms and kids' events.",
  "Manage a shopping centre? Parents look for indoor play areas, parents' rooms and school holiday events. List free and put your kids' events on What's on.",
  ("Can we promote school holiday events?","Yes. Paid plans can put your events on our What's on pages, linked to your listing.")),
]
CAFE_PAGES={}
def head(title,desc,canon,ld,depth):
    p='../'*depth
    h=T[:T.find('<script type="application/ld+json">')]
    h=re.sub(r'<title>.*?</title>',f'<title>{e(title)}</title>',h)
    h=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{html.escape(desc)}">',h)
    h=re.sub(r'<link rel="canonical" href="[^"]*">',f'<link rel="canonical" href="{canon}">',h)
    h=h.replace('href="../site.css"',f'href="{p}site.css"')
    style=T[T.find('<style>'):T.find('</style>')+8]
    body=T[T.find('</head>'):T.find('<div class="wrap"><nav class="crumbs"')]
    body=body.replace('href="../',f'href="{p}').replace("'../vic/'",f"'{p}vic/'")
    return h+'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>'+style+'<style>.dirlist{display:grid;grid-template-columns:repeat(auto-fill,minmax(16rem,1fr));gap:2px 18px;padding-left:18px;margin-top:4px}.dirlist li{margin-bottom:2px}.indgrid{list-style:none;padding:0;display:grid;gap:10px}@media(min-width:48rem){.indgrid{grid-template-columns:repeat(2,1fr)}}.indgrid li{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:12px 14px}.indgrid a{font-family:var(--f-display);font-size:1.1rem}</style>'+body
def foot(depth):
    f=T[T.find('</main></div>'):]
    return f.replace('href="../',f'href="{"../"*depth}')
def crumbs(items,depth):
    p='../'*depth
    return '<div class="wrap"><nav class="crumbs" aria-label="Breadcrumb">'+''.join(f'<span><a href="{p}{u}">{e(n)}</a></span>' if u else f'<span>{e(n)}</span>' for n,u in items)+'</nav>'
def bc(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[dict({"@type":"ListItem","position":i+1,"name":n},**({"item":BASE+u} if u else {})) for i,(n,u) in enumerate(items)]}
def faqld(F): return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in F]}
def faqhtml(F): return '<h2>Questions businesses ask</h2><dl class="faq">'+''.join(f'<dt>{e(q)}</dt><dd>{e(a)}</dd>' for q,a in F)+'</dl>'
PLANS=('<h2>Plans</h2><div class="tblwrap"><table class="plans"><thead><tr><th>Plan</th><th>Free</th><th>Local</th><th>Regional</th></tr>'
 '<tr class="pr"><th>Price</th><td><b>$0</b></td><td><b>$9</b> a month</td><td><b>$19</b> a month</td></tr></thead><tbody>'
 '<tr><th scope="row">Listing with name, address, short description and website link</th><td><span class="y">✓</span></td><td><span class="y">✓</span></td><td><span class="y">✓</span></td></tr>'
 '<tr><th scope="row">Photos</th><td>1</td><td>Up to 10</td><td>Up to 20</td></tr>'
 '<tr><th scope="row">Phone, email, booking link, hours and prices</th><td><span class="n">–</span></td><td><span class="y">✓</span></td><td><span class="y">✓</span></td></tr>'
 '<tr><th scope="row">✔ Verified badge</th><td><span class="n">–</span></td><td><span class="y">✓</span></td><td><span class="y">✓</span></td></tr>'
 '<tr class="hl"><th scope="row">Sponsored spot on suburb pages (labelled Sponsored)</th><td><span class="n">–</span></td><td>Up to 10 suburbs</td><td>Up to 20 suburbs</td></tr>'
 '<tr><th scope="row">Featured on suburb pages and the home page</th><td><span class="n">–</span></td><td><span class="n">–</span></td><td><span class="y">✓</span></td></tr>'
 '</tbody></table></div><p class="meta">Prices include GST. No lock-in. <a href="{p}list-your-venue/">See every plan feature</a>.</p>')
def btns(p,who):
    return f'<div class="btns"><a class="plan-btn" href="{p}register-your-business/">List your business free</a> <a class="ghost" href="{p}claim-your-business/">Claim a listing that&#8217;s already here</a></div>'
def common_faq(who):
    return [(f"How do I list my business in the {who} directory?",f"Click \"List your business free\", fill in the form and pick your plan. We check your details by hand, then build your listing from your own website in our words. Most listings go live within two business days."),
     ("Is my business already listed?","It may be. Search your suburb or look through the list on this page. If you find it, click \"Claim\" on the page to take it over and fix the details for free."),
     ("How much does it cost?","Listing is free. Local is $9 a month and Regional is $19 a month (GST included), with more photos, hours, prices, a booking link, a Verified badge and sponsored spots on suburb pages."),
     ("Do you link to my website?","Yes. Every listing links to the business's own website."),
     ("Can I cancel a paid plan?","Yes, any time. Paid features stay on until the end of the period you've paid for, then your listing moves to Free.")]
def write(path,s):
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path,'w',encoding='utf-8').write(s)
counts={}
for slug,typ,title,short,who,ip,io,xf in IND:
    rows=[d for d in D if d['type']==typ]
    counts[slug]=(title,len(rows),ip)
    depth=2; p='../'*depth; url=f'business-directory/{slug}/'
    byc=defaultdict(list)
    for r in rows: byc[(r['council'] or 'Other areas',r['council_url'])].append(r)
    F=[xf]+common_faq(who)
    items=[]
    if slug=='cafes-restaurants':
        lst='<h2>Find one near you</h2><ul class="dirlist">'
        for (c,cu),rs in sorted(byc.items()):
            cp=cu+'cafes/' if cu and os.path.exists(f'{R}/{cu}cafes/index.html') else cu
            lst+=f'<li><a href="{p}{cp}">{e(c)}</a> <span class="meta">({len(rs)})</span></li>'
            items.append((f'Cafes and restaurants in {c}',cp))
        lst+='</ul>'
    else:
        lst='<h2>Listed now</h2>'
        for (c,cu),rs in sorted(byc.items()):
            lst+=f'<h3>{e(c)}</h3><ul class="dirlist">'+''.join(f'<li><a href="{p}{r["url"]}">{e(r["name"])}</a> <span class="meta">{e(r["suburb"])}</span></li>' for r in sorted(rs,key=lambda r:r['name']))+'</ul>'
            items+= [(r['name'],r['url']) for r in rs]
    h1=f'{title} directory, Victoria'
    desc=f'{title} in Victoria for families: {len(rows):,} listed. Own one? List your business free on Family Day Out, or upgrade from $9 a month.'
    crumbs_i=[("Business directory","business-directory/"),(title,None)]
    ld=[{"@context":"https://schema.org","@type":"CollectionPage","name":h1,"url":BASE+url,"description":desc},
        {"@context":"https://schema.org","@type":"ItemList","name":h1,"numberOfItems":len(items[:100]),"itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"url":BASE+u} for i,(n,u) in enumerate(items[:100])]},
        faqld(F),bc(crumbs_i)]
    main=(f'<main><div class="prose" style="max-width:none"><h1>{e(h1)}</h1><p class="lede">{e(ip)} We have <b>{len(rows):,}</b> listed so far.</p>'
          f'<h2>For business owners</h2><p>{e(io)}</p>'+btns(p,who)+PLANS.replace('{p}',p)+lst+faqhtml(F)+
          f'<p class="meta">Looking for another kind of business? <a href="{p}business-directory/">See every category</a>.</p></div>')
    write(f'{R}/{url}index.html',head(f'{title} Directory Victoria: List Your Business Free | Family Day Out',desc,BASE+url,ld,depth)+crumbs(crumbs_i,depth)+main+foot(depth))
# hub
depth=1;p='../';url='business-directory/'
total=sum(c for _,c,_ in counts.values())
F=[("What is the Family Day Out business directory?","A directory of Victorian businesses that families visit: cafes and restaurants, indoor play centres, pools, farms, museums, cinemas, climbing gyms and shopping centres. Parents use it to plan a day out with their kids."),
   ("Which businesses can list?","Any Victorian business, club or group that families visit or that runs kids' activities, including classes, swim schools, party venues and holiday programs."),
   ("My category isn't here. Can I still list?","Yes. Pick the closest type on the form, or \"Other kids' activity\". We add new categories as listings come in.")]+common_faq('business')[1:]
desc=f'Victoria\'s kids and family business directory: {total:,} cafes, restaurants, play centres, pools, farms, museums and more. List your business free.'
ld=[{"@context":"https://schema.org","@type":"CollectionPage","name":"Kids and family business directory, Victoria","url":BASE+url,"description":desc},
    {"@context":"https://schema.org","@type":"ItemList","name":"Business categories","numberOfItems":len(IND),"itemListElement":[{"@type":"ListItem","position":i+1,"name":counts[s][0],"url":BASE+f'business-directory/{s}/'} for i,(s,*_) in enumerate(IND)]},
    faqld(F),bc([("Business directory",None)])]
grid='<ul class="indgrid">'+''.join(f'<li><a href="{p}business-directory/{s}/">{e(t)}</a><br><span class="meta">{c:,} listed</span><br>{e(ip)}</li>' for s,(t,c,ip) in counts.items())+'</ul>'
main=('<main><div class="prose" style="max-width:none"><h1>Kids and family business directory, Victoria</h1>'
      f'<p class="lede">Businesses that Victorian families visit, sorted by category. We list <b>{total:,}</b> so far, each with the details parents ask about. Own one of them, or run a business for families? List it free.</p>'
      +btns(p,'')+'<h2>Browse by category</h2>'+grid+PLANS.replace('{p}',p)+faqhtml(F)+'</div>')
write(f'{R}/{url}index.html',head('Kids and Family Business Directory Victoria: List Your Business Free | Family Day Out',desc,BASE+url,ld,depth)+crumbs([("Business directory",None)],depth)+main+foot(depth))
print(counts.keys(),total)
