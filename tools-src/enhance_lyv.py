# Makes /list-your-venue/ a full page for "list your kids / family business Victoria" searches. Re-runnable (markers kdo-lyv).
import re,json,html,glob,os
from collections import Counter
R='/home/claude/fdo-repo'; f=R+'/list-your-venue/index.html'
D=json.load(open('/home/claude/biz_places.json'))
e=lambda x:html.escape(x,quote=False)
s=open(f).read()
s=re.sub(r'<!--kdo-lyv-->.*?<!--/kdo-lyv-->','',s,flags=re.S)
total=len(D); subs=len([d for d in glob.glob(R+'/vic/*/') if not d.rstrip('/').endswith('-council')])
title='List Your Business Free on Victoria\'s Kids and Family Directory | Family Day Out'
desc=f'List your business free on Family Day Out, Victoria\'s kids and family directory ({total:,} places, {subs:,} suburbs). Show up first in your suburb, from $9 a month.'
s=re.sub(r'<title>.*?</title>',f'<title>{e(title)}</title>',s,1)
s=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{html.escape(desc)}">',s,1)
s=re.sub(r'<h1>List your [^<]*</h1>','<h1>List your business for families in Victoria, free</h1>',s,count=1)
s=re.sub(r'<p class="lede">.*?</p>',f'<p class="lede">Get found by Victorian parents planning a day out with their kids. Family Day Out already lists <b>{total:,}</b> places across <b>{subs:,}</b> suburbs: play centres, cafes, pools, farms, museums, holiday parks, classes and school holiday programs. Listing is free and takes about 5 minutes.</p>',s,1,flags=re.S)
s=s.replace('We list about 25,000 places across Victoria',f'We list about {total//1000*1000:,} places across Victoria')
# --- where your listing shows (after why3)
where=('<!--kdo-lyv--><h2>Where your listing shows up</h2><ol class="steps">'
 '<li><b>Your own page.</b> A full page for your business with your hours, prices, passes, photos, booking link and the questions parents ask. We build it from your website and write it in plain words. <a href="../vic/armstrong-creek/the-parc-armstrong-creek/">See an example</a>.</li>'
 '<li><b>First on your suburb page.</b> Claimed businesses sit in a "Local businesses" box at the top of their suburb page, above the free listings.</li>'
 '<li><b>First on your category pages.</b> For example an indoor play centre shows first on its suburb\'s rainy day page and on our <a href="../business-directory/indoor-play-centres/">indoor play centres directory</a>.</li>'
 '<li><b>In the day planner.</b> When a parent plans a day out, the planner suggests places that suit their kids\' ages, the weather and how far they\'ll drive.</li>'
 '<li><b>In nearby suburbs (paid plans).</b> Local and Regional plans show you, labelled Sponsored, on up to 10 or 20 suburbs you choose, every month while your plan is active.</li>'
 '</ol><!--/kdo-lyv-->')
s=s.replace('</ul><!--kdo-dir-->','</ul>'+where+'<!--kdo-dir-->',1)
# --- after How listing works: good listing + claim vs add + areas
cnt=Counter((d['council'],d['council_url']) for d in D if d['council_url'].startswith('vic/'))
areas='<ul class="chips">'+''.join(f'<li><a class="chip" href="../{u}">{e(c)} <span class="meta">({n:,})</span></a></li>' for (c,u),n in sorted(cnt.items()))+'</ul>'
good=('<!--kdo-lyv--><h2>What makes a good listing</h2><p>Parents decide fast. The listings that get clicks answer their questions before they have to ask:</p><ul>'
 '<li><b>Ages.</b> Who it suits: babies, toddlers, school kids or teens.</li><li><b>Cost.</b> Prices for kids, adults and families, and what\'s free.</li>'
 '<li><b>Times.</b> Opening hours, session times and school holiday hours.</li><li><b>What to bring.</b> Grip socks, swimmers, a waiver, a booking.</li>'
 '<li><b>Getting there.</b> Parking, prams, toilets, baby change and step-free access.</li><li><b>Photos.</b> Real photos of the space, not stock images.</li>'
 '<li><b>Food.</b> A cafe on site, or whether you can bring your own.</li></ul><p>Send us your website and we pull these details out for you.</p>'
 '<h2>Claim or add a new listing?</h2><p>Search your suburb first. If your business is already on Family Day Out, <a href="../claim-your-business/">claim it free</a>. You confirm by sending one email from your business email address, and it\'s usually approved straight away. If it isn\'t there, <a href="../register-your-business/">add a new listing</a>.</p>'
 '<h2>Why list with us</h2><ul><li><b>Built only for families in Victoria.</b> Every page is about days out with kids, so the people who find you are parents nearby.</li>'
 '<li><b>No lock-in.</b> Start free, pay monthly, stop any time.</li><li><b>Honest labels.</b> Paid spots say Sponsored. We never sell reviews or ratings.</li>'
 '<li><b>We do the writing.</b> We build your page from your own website, so you don\'t have to write anything.</li>'
 '<li><b>Your link.</b> Every listing links to your own website.</li></ul>'
 f'<h2>Areas we cover</h2><p>Every council area in Victoria, from Melbourne to the regions. Number of family places we list in each:</p>{areas}<!--/kdo-lyv-->')
s=s.replace('<h2>Questions</h2>',good+'<h2>Questions</h2>',1)
# --- more FAQs
extra=[("How much does it cost to list a business on Family Day Out?","Nothing. The Free plan is $0. Local is $9 a month and Regional is $19 a month, GST included, if you want more photos, hours and prices, a booking link, a Verified badge and sponsored spots in other suburbs."),
 ("Can I list more than one location?","Yes. Each location gets its own page on its own suburb. Tell us all your locations in the form."),
 ("I run a mobile business. Can I list it?","Yes. Party entertainers, mobile farms, swim teachers and other businesses that travel can list with a home suburb and pick the suburbs they cover on a paid plan."),
 ("Can I list an event or school holiday program?","Yes. Events and holiday programs show on our What's on pages and link to your listing. Local includes 2 a month and Regional is unlimited."),
 ("Do you link to my website?","Yes. Every listing links to your own website, and paid listings also show your phone, email and booking link."),
 ("How do I change my details later?","Email hello@familydayout.com.au and we update your page. If your listing is in the business dashboard, you can change it yourself any time.")]
qs=''.join(f'<!--kdo-lyv--><h3>{e(q)}</h3><p>{e(a)}</p><!--/kdo-lyv-->' for q,a in extra)
# insert extras before closing of prose (after last FAQ)
k=s.find('</div>',s.find('<h2>Questions</h2>'))
s=s[:k]+qs+s[k:]
# --- rebuild FAQ schema from page
m=s[s.find('<h2>Questions</h2>'):s.find('</main>')]
pairs=re.findall(r'<h3>(.*?)</h3><p>(.*?)</p>',re.sub(r'<!--/?kdo-lyv-->','',m),flags=re.S)
faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":html.unescape(re.sub('<[^>]+>','',q)),"acceptedAnswer":{"@type":"Answer","text":html.unescape(re.sub('<[^>]+>','',a))}} for q,a in pairs]}
s=re.sub(r'<script type="application/ld+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>','',s,flags=re.S)
s=re.sub(r'<script type="application/ld\+json">\{"@context": ?"https://schema.org", ?"@type": ?"FAQPage".*?</script>','',s,flags=re.S)
svc=[{"@context":"https://schema.org","@type":"Service","name":"Business listing on Family Day Out","serviceType":"Online business directory listing for kids and family businesses","areaServed":{"@type":"State","name":"Victoria, Australia"},
  "provider":{"@type":"Organization","name":"Family Day Out","url":"https://www.familydayout.com.au/","email":"hello@familydayout.com.au"},
  "url":"https://www.familydayout.com.au/list-your-venue/",
  "offers":[{"@type":"Offer","name":"Free","price":"0","priceCurrency":"AUD"},
   {"@type":"Offer","name":"Local","price":"9","priceCurrency":"AUD","priceSpecification":{"@type":"UnitPriceSpecification","price":"9","priceCurrency":"AUD","unitText":"MONTH"}},
   {"@type":"Offer","name":"Regional","price":"19","priceCurrency":"AUD","priceSpecification":{"@type":"UnitPriceSpecification","price":"19","priceCurrency":"AUD","unitText":"MONTH"}}]},faq]
s=re.sub(r'<script type="application/ld\+json" id="kdo-lyv-ld">.*?</script>','',s,flags=re.S)
s=s.replace('</head>','<script type="application/ld+json" id="kdo-lyv-ld">'+json.dumps(svc,ensure_ascii=False)+'</script></head>',1)
open(f,'w').write(s)
mm=s[s.find('<main'):s.find('</main>')]
print('words',len(re.sub(r'<[^>]+>',' ',mm).split()),'faqs',len(pairs),'FAQPage scripts',s.count('"FAQPage"'))
