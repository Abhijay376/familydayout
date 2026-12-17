# /business/?id=<listing id>: public page for listings added in the business dashboard (live listings only).
import re,os,json
R='/home/claude/fdo-repo'
SB_URL='https://xacvwrgykbwreasmqjxg.supabase.co'; SB_KEY='sb_publishable_dgNNat2KvYjc0-pOOemSrg_El-kKDIk'
IND=json.loads(re.search(r'INDNAME=(\{.*?\})\n',open('/home/claude/tools/build_dashboard.py').read(),re.S).group(1)) if False else None
s=open(R+'/contact/index.html',encoding='utf-8').read()
head=s[:s.find('<body')]
head=re.sub(r'<title>.*?</title>','<title>Local business | Family Day Out</title>',head,flags=re.S)
head=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="A local business for families on Family Day Out: what they offer, where they are and how to book.">',head)
head=re.sub(r'<link rel="canonical" href="[^"]*">','<link rel="canonical" href="https://www.familydayout.com.au/business/">',head)
head=re.sub(r'<script type="application/ld\+json">.*?</script>','',head,flags=re.S)
body=s[s.find('<body'):s.find('<div class="wrap">\n<main>')]
body=re.sub(r'<script type="application/ld\+json">.*?</script>','',body,flags=re.S)
foot=s[s.find('</main></div>'):]
foot=re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>','',foot,flags=re.S)
head=re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>','',head,flags=re.S)
CSS='<style>.biz-photos{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:8px;margin:12px 0}.biz-photos img{width:100%;height:140px;object-fit:cover;border-radius:12px}.biz-facts{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:12px 16px;margin:14px 0}.biz-facts dt{font-weight:700;margin-top:8px}.biz-facts dd{margin:2px 0 0;white-space:pre-line}</style>'
main=('<div class="wrap"><nav class="crumbs" aria-label="Breadcrumb" id="crumbs"><span><a href="../business-directory/">Business directory</a></span></nav>'
 '<main><div class="prose" id="biz"><h1>Loading…</h1></div><div id="kdo-bizev" class="spons" hidden data-p="../" data-n="6" data-h="Upcoming events"></div><script src="../live.js" defer></script></main></div>')
INDN={"indoor-play-centres":"Indoor play","cafes-restaurants":"Cafes and restaurants","swim-schools":"Swim schools","pools-water-parks":"Pools and water parks",
 "kids-classes-activities":"Kids classes","school-holiday-programs":"School holiday programs","party-venues-entertainers":"Party venues and entertainers",
 "zoos-farms-wildlife-parks":"Zoos, farms and wildlife parks","museums-galleries":"Museums and galleries","climbing-gyms":"Climbing gyms","cinemas":"Cinemas",
 "shopping-centres":"Shopping centres","holiday-parks":"Holiday parks","sailing-water-sports":"Sailing and water sports","gaming":"Gaming and video game parties","family-photography":"Family photographers","other":"Other"}
JS=r'''<script>(function(){var U=%U%,K=%K%,IN=%IN%,el=document.getElementById('biz');
function esc(t){return String(t==null?'':t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function safe(u){return /^https?:\/\//i.test(u||'')?u:''}
var id=new URLSearchParams(location.search).get('id')||'';var evb=document.getElementById('kdo-bizev');if(evb&&/^[0-9a-f-]{36}$/i.test(id))evb.setAttribute('data-l',id);
function none(){el.innerHTML='<h1>Listing not found</h1><p>This listing isn\'t live right now. <a href="../business-directory/">Browse the business directory</a>.</p>';var m=document.createElement('meta');m.name='robots';m.content='noindex';document.head.appendChild(m)}
if(!/^[0-9a-f-]{36}$/i.test(id)){none();return}
fetch(U+'/rest/v1/public_listings?id=eq.'+id+'&select=*',{headers:{apikey:K,Authorization:'Bearer '+K}}).then(function(r){return r.ok?r.json():[]}).then(function(a){
 var x=a&&a[0];if(!x){none();return}
 var cat=IN[x.industry]||'',rel=x.sponsored?'sponsored noopener':'nofollow noopener';
 document.title=x.name+(x.suburb?' in '+x.suburb:'')+' | Family Day Out';
 var d=document.querySelector('meta[name=description]');if(d)d.content=(x.description||x.name).slice(0,155);
 var c=document.querySelector('link[rel=canonical]');if(c)c.href='https://www.familydayout.com.au/business/?id='+x.id;
 document.getElementById('crumbs').innerHTML='<span><a href="../business-directory/">Business directory</a></span>'+(cat&&x.industry!=='other'?'<span><a href="../business-directory/'+esc(x.industry)+'/">'+esc(cat)+'</a></span>':'')+'<span>'+esc(x.name)+'</span>';
 var h='<h1>'+esc(x.name)+'</h1><p class="meta">'+esc([x.subcategory||cat,x.suburb].filter(Boolean).join(' · '))+'</p><p>'+
  (x.sponsored?'<span class="badge b-spons">Sponsored</span> ':'')+(x.verified==='yes'?'<span class="badge b-claimed">✔ Verified</span> ':'')+(x.source==='website'?'<span class="badge b-official">Details from their website</span>':'<span class="badge b-official">Details from the business</span>')+'</p>';
 var ph=(x.photos||[]).filter(safe);if(ph.length)h+='<div class="biz-photos">'+ph.map(function(p){return '<img src="'+esc(p)+'" alt="'+esc(x.name)+'" loading="lazy">'}).join('')+'</div>';
 if(x.description)h+='<p class="lede" style="white-space:pre-line">'+esc(x.description)+'</p>';
 if(x.about)h+='<h2>About '+esc(x.name)+'</h2><p style="white-space:pre-line">'+esc(x.about)+'</p>';
 var sv=(x.services||[]).filter(Boolean);if(sv.length)h+='<h2>'+(x.industry==='sailing-water-sports'?'Programs and courses':'Services')+'</h2><ul>'+sv.map(function(t){return '<li>'+esc(t)+'</li>'}).join('')+'</ul>';
 var f='';function row(t,v){if(v)f+='<dt>'+t+'</dt><dd>'+v+'</dd>'}
 row('Address',esc(x.address));row('Suburb',x.suburb_slug?'<a href="../vic/'+esc(x.suburb_slug)+'/">'+esc(x.suburb)+'</a>':esc(x.suburb));
 row('Opening hours',esc(x.hours));row('Prices',esc(x.prices));row('Phone',x.phone?'<a href="tel:'+esc(String(x.phone).replace(/[^0-9+]/g,''))+'">'+esc(x.phone)+'</a>':'');
 row('Email',x.email?'<a href="mailto:'+esc(x.email)+'">'+esc(x.email)+'</a>':'');
 if(f)h+='<dl class="biz-facts">'+f+'</dl>';
 var b='';if(safe(x.booking_url))b+='<a class="plan-btn" href="'+esc(x.booking_url)+'" rel="'+rel+'" target="_blank">Book now</a> ';
 if(safe(x.website))b+='<a class="ghost" href="'+esc(x.website)+'" rel="'+rel+'" target="_blank">Visit website</a>';
 if(b)h+='<div class="btns">'+b+'</div>';
 var fq=(x.faqs||[]).filter(function(q){return q&&q.q&&q.a});if(fq.length)h+='<h2>Questions parents ask</h2><dl class="faq">'+fq.map(function(q){return '<dt>'+esc(q.q)+'</dt><dd>'+esc(q.a)+'</dd>'}).join('')+'</dl>';
 h+='<p class="meta">'+(x.source==='website'?'Details taken from the business&#8217;s own website and written up by Family Day Out.':'Details supplied by the business and checked by Family Day Out.')+' Always check opening hours and prices before you go.'+
  (x.suburb_slug?' More <a href="../vic/'+esc(x.suburb_slug)+'/">things to do with kids in '+esc(x.suburb)+'</a>.':'')+(x.source==='website'?' Own this business? <a href="../claim-your-business/">Claim this listing</a> to update it.':' Own this business? <a href="../dashboard/">Log in to update it</a>.')+'</p>';
 el.innerHTML=h;
 var ld={"@context":"https://schema.org","@type":"LocalBusiness","name":x.name,"description":x.description||undefined,"url":location.href,
  "address":x.address?{"@type":"PostalAddress","streetAddress":x.address,"addressLocality":x.suburb,"addressRegion":"VIC","addressCountry":"AU"}:undefined,
  "image":ph.length?ph:undefined,"telephone":x.phone||undefined,"sameAs":safe(x.website)?[x.website]:undefined};
 if(sv.length)ld.makesOffer=sv.map(function(t){return{"@type":"Offer","itemOffered":{"@type":"Service","name":t}}});
 var s=document.createElement('script');s.type='application/ld+json';s.textContent=JSON.stringify(ld);document.head.appendChild(s);
 if(fq.length){var s2=document.createElement('script');s2.type='application/ld+json';s2.textContent=JSON.stringify({"@context":"https://schema.org","@type":"FAQPage","mainEntity":fq.map(function(q){return{"@type":"Question","name":q.q,"acceptedAnswer":{"@type":"Answer","text":q.a}}})});document.head.appendChild(s2)}
}).catch(none)})();</script>'''
JS=JS.replace('%U%',json.dumps(SB_URL)).replace('%K%',json.dumps(SB_KEY)).replace('%IN%',json.dumps(INDN))
os.makedirs(R+'/business',exist_ok=True)
page=head.replace('</head>',CSS+'</head>',1)+body+main+'\n'+foot.replace('</body>',JS+'</body>',1)
open(R+'/business/index.html','w',encoding='utf-8').write(page)
print(len(page))

# ---- /event/?id=
EJS=r"""<script>(function(){var U=%U%,K=%K%,el=document.getElementById('biz');
function esc(t){return String(t==null?'':t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function safe(u){return /^https?:\/\//i.test(u||'')?u:''}
function own(u){return /^https:\/\/(www\.)?familydayout\.com\.au\//i.test(u||'')?u.replace(/^https:\/\/(www\.)?familydayout\.com\.au\//i,'../'):''}
function d(s){return new Date(s+'T00:00:00').toLocaleDateString('en-AU',{weekday:'long',day:'numeric',month:'long',year:'numeric'})}
var id=new URLSearchParams(location.search).get('id')||'';
function none(){el.innerHTML='<h1>Event not found</h1><p>This event has finished or isn\'t live. <a href="../events/">See what\'s on</a>.</p>';var m=document.createElement('meta');m.name='robots';m.content='noindex';document.head.appendChild(m)}
if(!/^[0-9a-f-]{36}$/i.test(id)){none();return}
fetch(U+'/rest/v1/public_events?id=eq.'+id+'&select=*',{headers:{apikey:K,Authorization:'Bearer '+K}}).then(function(r){return r.ok?r.json():[]}).then(function(a){var e=a&&a[0];if(!e){none();return}
 var when=d(e.starts_on)+(e.ends_on&&e.ends_on!==e.starts_on?' to '+d(e.ends_on):''),biz=own(e.claimed_page)||'../business/?id='+e.listing_id;
 document.title=e.title+(e.suburb?' in '+e.suburb:'')+' | What\'s on | Family Day Out';
 var md=document.querySelector('meta[name=description]');if(md)md.content=(e.description||e.title).slice(0,155);
 var c=document.querySelector('link[rel=canonical]');if(c)c.href='https://www.familydayout.com.au/event/?id='+e.id;
 document.getElementById('crumbs').innerHTML='<span><a href="../events/">What\'s on</a></span><span>'+esc(e.title)+'</span>';
 var h='<h1>'+esc(e.title)+'</h1><p class="meta">'+esc(when)+(e.times?' · '+esc(e.times):'')+'</p><p><span class="badge b-official">From '+esc(e.business)+'</span></p>';
 if(safe(e.photo))h+='<div class="biz-photos"><img src="'+esc(e.photo)+'" alt="'+esc(e.title)+'"></div>';
 if(e.description)h+='<p style="white-space:pre-line">'+esc(e.description)+'</p>';
 var f='<dt>When</dt><dd>'+esc(when)+(e.times?'<br>'+esc(e.times):'')+'</dd>';if(e.price)f+='<dt>Price</dt><dd>'+esc(e.price)+'</dd>';
 f+='<dt>Where</dt><dd><a href="'+biz+'">'+esc(e.business)+'</a>'+(e.suburb?', '+(e.suburb_slug?'<a href="../vic/'+esc(e.suburb_slug)+'/">'+esc(e.suburb)+'</a>':esc(e.suburb)):'')+'</dd>';
 h+='<dl class="biz-facts">'+f+'</dl>';if(safe(e.booking_url))h+='<div class="btns"><a class="plan-btn" href="'+esc(e.booking_url)+'" rel="sponsored noopener" target="_blank">Book now</a></div>';
 h+='<p class="meta">Event details supplied by '+esc(e.business)+'. Always check times and prices before you go. <a href="../events/">More things on</a>.</p>';el.innerHTML=h;
 var ld={"@context":"https://schema.org","@type":"Event","name":e.title,"startDate":e.starts_on,"endDate":e.ends_on||e.starts_on,"description":e.description||undefined,
  "image":safe(e.photo)?[e.photo]:undefined,"eventAttendanceMode":"https://schema.org/OfflineEventAttendanceMode","eventStatus":"https://schema.org/EventScheduled",
  "location":{"@type":"Place","name":e.business,"address":{"@type":"PostalAddress","addressLocality":e.suburb||undefined,"addressRegion":"VIC","addressCountry":"AU"}},
  "organizer":{"@type":"Organization","name":e.business},"offers":safe(e.booking_url)?{"@type":"Offer","url":e.booking_url,"availability":"https://schema.org/InStock"}:undefined};
 var sc=document.createElement('script');sc.type='application/ld+json';sc.textContent=JSON.stringify(ld);document.head.appendChild(sc)}).catch(none)})();</script>"""
EJS=EJS.replace('%U%',json.dumps(SB_URL)).replace('%K%',json.dumps(SB_KEY))
eh=head.replace('<title>Local business | Family Day Out</title>',"<title>Event | What's on | Family Day Out</title>").replace('https://www.familydayout.com.au/business/','https://www.familydayout.com.au/event/')
em=main.replace('<span><a href="../business-directory/">Business directory</a></span>','<span><a href="../events/">What\'s on</a></span>').replace('<div id="kdo-bizev" class="spons" hidden data-p="../" data-n="6" data-h="Upcoming events"></div><script src="../live.js" defer></script>','')
os.makedirs(R+'/event',exist_ok=True)
open(R+'/event/index.html','w',encoding='utf-8').write(eh.replace('</head>',CSS+'</head>',1)+body+em+'\n'+foot.replace('</body>',EJS+'</body>',1))
print('event page ok')
