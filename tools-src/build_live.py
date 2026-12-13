# live.js: business events (What's on, listing pages) + Featured (Regional) box on the home page. Event page /event/?id=.
import re,os,json
R='/home/claude/fdo-repo'
U='https://xacvwrgykbwreasmqjxg.supabase.co'; K='sb_publishable_dgNNat2KvYjc0-pOOemSrg_El-kKDIk'
JS=r"""(function(){var U=%U%,K=%K%,H={headers:{apikey:K,Authorization:'Bearer '+K}};
function esc(t){return String(t==null?'':t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function safe(u){return /^https?:\/\//i.test(u||'')?u:''}
function own(u,p){return /^https:\/\/(www\.)?familydayout\.com\.au\//i.test(u||'')?u.replace(/^https:\/\/(www\.)?familydayout\.com\.au\//i,p):''}
function d(s){return new Date(s+'T00:00:00').toLocaleDateString('en-AU',{weekday:'short',day:'numeric',month:'short'})}
function when(e){return d(e.starts_on)+(e.ends_on&&e.ends_on!==e.starts_on?' to '+d(e.ends_on):'')}
window.fdoEvCard=function(e,p){var img=safe(e.photo)?'<img class="sp-img" src="'+esc(e.photo)+'" alt="'+esc(e.title)+'" loading="lazy">':'',ds=(e.description||'');if(ds.length>150)ds=ds.slice(0,147).replace(/\s+\S*$/,'')+'…';
 return '<li class="card sp-card">'+img+'<a class="t" href="'+p+'event/?id='+e.id+'">'+esc(e.title)+'</a><div class="dist">'+esc(when(e))+(e.times?' · '+esc(e.times):'')+' · '+esc(e.business)+(e.suburb?', '+esc(e.suburb):'')+'</div>'+(ds?'<div class="why">'+esc(ds)+'</div>':'')+'</li>'};
// events list: <div id="kdo-bizev" data-p="../" data-s="suburb" data-l="listing id" data-n="12">
var ev=document.getElementById('kdo-bizev');
if(ev){var p=ev.getAttribute('data-p')||'/',s=ev.getAttribute('data-s'),l=ev.getAttribute('data-l'),n=+(ev.getAttribute('data-n')||12),q='select=*&order=starts_on.asc&limit='+n;
 if(s)q+='&suburb_slug=eq.'+encodeURIComponent(s);if(l)q+='&listing_id=eq.'+encodeURIComponent(l);
 fetch(U+'/rest/v1/public_events?'+q,H).then(function(r){return r.ok?r.json():[]}).then(function(a){if(!a||!a.length)return;
  ev.innerHTML='<h2>'+esc(ev.getAttribute('data-h')||'Events from local businesses')+'</h2><ul class="cards">'+a.map(function(e){return fdoEvCard(e,p)}).join('')+'</ul>';ev.hidden=false}).catch(function(){})}
// featured (Regional) on the home page: <div id="kdo-feat" data-p="">
var ft=document.getElementById('kdo-feat');
if(ft){var fp=ft.getAttribute('data-p')||'';fetch(U+'/rest/v1/public_listings?select=id,name,subcategory,suburb,description,photos,claimed_page,verified&plan=eq.regional&sponsored=is.true&limit=12',H).then(function(r){return r.ok?r.json():[]}).then(function(a){if(!a||!a.length)return;
  a.sort(function(){return Math.random()-.5});a=a.slice(0,4);
  ft.innerHTML='<h2>Featured local businesses</h2><ul class="cards">'+a.map(function(x){var link=own(x.claimed_page,fp)||fp+'business/?id='+x.id,img=(x.photos&&safe(x.photos[0]))?'<img class="sp-img" src="'+esc(x.photos[0])+'" alt="'+esc(x.name)+'" loading="lazy">':'',ds=(x.description||'');if(ds.length>140)ds=ds.slice(0,137).replace(/\s+\S*$/,'')+'…';
   return '<li class="card sp-card">'+img+'<span class="badge b-spons">Featured</span> '+(x.verified==='yes'?'<span class="badge b-claimed">✔ Verified</span> ':'')+'<a class="t" href="'+link+'">'+esc(x.name)+'</a><div class="dist">'+esc([x.subcategory,x.suburb].filter(Boolean).join(' · '))+'</div>'+(ds?'<div class="why">'+esc(ds)+'</div>':'')+'</li>'}).join('')+'</ul>';ft.hidden=false}).catch(function(){})}
})();"""
open(R+'/live.js','w').write(JS.replace('%U%',json.dumps(U)).replace('%K%',json.dumps(K)))
def slot(i,attrs,p): return f'<!--kdo-live--><div id="{i}" class="spons" hidden {attrs}></div><script src="{p}live.js" defer></script><!--/kdo-live-->'
def clean(t): return re.sub(r'<!--kdo-live-->.*?<!--/kdo-live-->','',t,flags=re.S)
# home page: featured box after the first </h1>+lede or after first </section> in main
f=R+'/index.html';s=clean(open(f,encoding='utf-8').read())
i=s.find('</section>',s.find('<main'))+len('</section>')
s=s[:i]+slot('kdo-feat','data-p=""','')+s[i:]
open(f,'w',encoding='utf-8').write(s)
# What's on page: business events near the top
f=R+'/events/index.html';s=clean(open(f,encoding='utf-8').read())
m=re.search(r'<main[^>]*>.*?</h1>(\s*<p[^>]*>.*?</p>)?',s,re.S)
s=s[:m.end()]+slot('kdo-bizev','data-p="../" data-n="12" data-h="From local businesses"','../')+s[m.end():]
open(f,'w',encoding='utf-8').write(s)
print('ok')
