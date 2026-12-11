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
 ("holiday-parks","Holiday park","Family holiday parks","Holiday parks","holiday parks",
  "Family holiday parks across Victoria with pools, jumping pillows, playgrounds and cabins, grouped by region.",
  "Run a holiday park or caravan park? Families plan their summer and school holiday stays here. List free and add your cabins, kids' facilities and holiday activities.",
  ("Can I show our kids' club and holiday activities?","Yes. Add them to your listing, and paid plans can put holiday events on our What's on pages.")),
]
FORM={"cafes-restaurants":"Cafe or restaurant","indoor-play-centres":"Indoor play","climbing-gyms":"Climbing","cinemas":"Cinema","zoos-farms-wildlife-parks":"Zoo, farm or wildlife park","museums-galleries":"Museum or gallery","pools-water-parks":"Pool or water play","shopping-centres":"Shopping centre","holiday-parks":"Holiday park"}
# industries with no listings yet: add-a-listing page only
NEW=[("swim-schools","Swim schools","swim school","Swim school","Parents look for swim lessons near home, class times, ages and prices. Show them yours.",["Lesson levels and ages","Class times and terms","Prices and trial lessons","Pool location, parking and change rooms"]),
 ("party-venues-entertainers","Kids party venues and entertainers","party venue or entertainer","Party venue or entertainer","Parents plan kids' birthdays weeks ahead and search by suburb. Show your party packages, prices and what's included.",["Party packages and prices","Ages and group sizes","What's included (food, host, invites)","Areas you travel to"]),
 ("kids-classes-activities","Kids classes and activities","kids class or activity","Kids class","Dance, music, art, coding, martial arts, gymnastics and sport. Parents search for classes near home that suit their kids' ages.",["Classes, ages and levels","Term dates and times","Prices and free trials","Where you run classes"]),
 ("school-holiday-programs","School holiday programs","school holiday program","School holiday program","Parents book holiday programs every term. Get your program in front of them before the holidays start.",["Dates, times and ages","Daily activities","Prices, CCS approval and before/after care","Booking link"])]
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
def othercats(cur,p):
    return '<ul class="chips">'+''.join(f'<li><a class="chip" href="{p}business-directory/{x[0]}/">{e(x[2])}</a></li>' for x in IND if x[0]!=cur)+'</ul>'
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
          f'<h2>For business owners</h2><p>{e(io)}</p>'+btns(p,who)+f'<p class="meta">See what your listing can include: <a href="{p}list-your-venue/{slug}/">List your {e(who)}</a>.</p>'+PLANS.replace('{p}',p)+lst+faqhtml(F)+
          f'<h2>Other categories</h2>'+othercats(slug,p)+f'<p class="meta"><a href="{p}business-directory/">See the full business directory</a>.</p></div>')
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
      +btns(p,'')+'<h2>Browse by category</h2>'+grid+'<h2>List your business by industry</h2><ul class="chips">'+''.join(f'<li><a class="chip" href="{p}list-your-venue/{x[0]}/">{e(x[2])}</a></li>' for x in IND)+''.join(f'<li><a class="chip" href="{p}list-your-venue/{n[0]}/">{e(n[1])}</a></li>' for n in NEW)+'</ul>'+PLANS.replace('{p}',p)+faqhtml(F)+'</div>')
write(f'{R}/{url}index.html',head('Kids and Family Business Directory Victoria: List Your Business Free | Family Day Out',desc,BASE+url,ld,depth)+crumbs([("Business directory",None)],depth)+main+foot(depth))
print(counts.keys(),total)

# ---- add-a-listing pages per industry ----
from urllib.parse import quote
ALL=[(x[0],x[2],x[4],FORM[x[0]],x[6],None,True) for x in IND]+[(n[0],n[1],n[2],n[3],n[4],n[5],False) for n in NEW]
for slug,title,who,opt,why,fields,hascat in ALL:
    depth=2;p='../../';url=f'list-your-venue/{slug}/'
    n=counts.get(slug,(0,0))[1]
    fields=fields or ["Name, address, category and a short description","Opening hours and prices","Photos (1 free, up to 20 on paid plans)","Booking link, phone and email","Toilets, parking, prams and access details"]
    F=[(f"How do I add my {who} to Family Day Out?",f"Click \"Add my listing\", fill in the form (it takes about 5 minutes) and pick a plan. We check it by hand and build your page from your own website, in our words. Most listings go live within two business days."),
       ("Is it free?","Yes. The Free plan costs nothing. Local is $9 a month (up to 10 suburbs) and Regional is $19 a month (up to 20 suburbs), GST included, with no lock-in."),
       ("Where will my listing show?","On your own page, first on your suburb page and its matching category page, and in our business directory. Paid plans also show you, labelled Sponsored, on the suburbs you pick."),
       ("How do I pay for a paid plan?","Monthly by card or direct debit. If a payment fails, your listing moves back to Free and stays live."),
       ("Can I change my details later?","Yes. Email hello@familydayout.com.au and we update your page.")]
    if hascat and n: F.insert(2,("Is my business already listed?",f"We list {n:,} {who} already. Check the directory page for yours. If it's there, claim it free instead of adding a new one."))
    crumbs_i=[("List your business","list-your-venue/"),(title,None)]
    h1=f"List your {who} on Family Day Out"
    desc=f"Add your {who} to Family Day Out, Victoria's kids and family directory. List free, or show up first in your suburbs from $9 a month."
    ld=[{"@context":"https://schema.org","@type":"WebPage","name":h1,"url":BASE+url,"description":desc},faqld(F),bc(crumbs_i)]
    cta=f'<div class="btns"><a class="plan-btn" href="{p}register-your-business/?type={quote(opt)}">Add my listing free</a><a class="ghost" href="{p}claim-your-business/">Claim a listing that&#8217;s already here</a></div>'
    main=(f'<main><div class="prose" style="max-width:none"><h1>{e(h1)}</h1><p class="lede">{e(why)} List free in about 5 minutes.</p>'+cta+
      '<h2>What your listing shows parents</h2><ul>'+''.join(f'<li>{e(x)}</li>' for x in fields)+'</ul>'
      '<h2>How it works</h2><ol class="steps"><li><b>Send your details.</b> Fill in the form and pick a plan.</li><li><b>We check it.</b> A real person checks your website and details.</li><li><b>We build your page.</b> We take the details from your website and write them up for parents in plain words.</li><li><b>You go live.</b> Your listing shows first on your suburb page, its category page and the business directory.</li></ol>'
      +PLANS.replace('{p}',p)+faqhtml(F)+
      (f'<p>See who is listed now: <a href="{p}business-directory/{slug}/">{e(title)} directory</a>.</p>' if hascat else '')+
      '<h2>Other industries</h2><ul class="chips">'+''.join(f'<li><a class="chip" href="{p}list-your-venue/{a[0]}/">{e(a[1])}</a></li>' for a in ALL if a[0]!=slug)+'</ul></div>')
    write(f'{R}/{url}index.html',head(f'{title}: List Your Business Free | Family Day Out',desc,BASE+url,ld,depth)+crumbs(crumbs_i,depth)+main+foot(depth))
print('add-listing pages',len(ALL))
