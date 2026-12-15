# Paid listings from the business dashboard (Supabase) show as "Sponsored" at the top of
# suburb pages, matching suburb list pages and directory category pages. Live data, no rebuild needed:
# each page has an empty slot + sponsored.js, which asks Supabase for live, paid listings for that page.
import json,re,os,glob
R='/home/claude/fdo-repo'
SB_URL='https://xacvwrgykbwreasmqjxg.supabase.co'
SB_KEY='sb_publishable_dgNNat2KvYjc0-pOOemSrg_El-kKDIk'   # public key, read-only through the safe view
LISTS={'cafes':['cafes-restaurants'],'pools':['pools-water-parks','swim-schools'],
 'rainy-day':['indoor-play-centres','cinemas','climbing-gyms','museums-galleries','shopping-centres','party-venues-entertainers','gaming'],
 'school-holidays':['school-holiday-programs','sailing-water-sports','zoos-farms-wildlife-parks','kids-classes-activities','holiday-parks'],
 'toddlers':['indoor-play-centres','kids-classes-activities','swim-schools'],'teens':['sailing-water-sports','gaming','climbing-gyms','cinemas','indoor-play-centres']}
JS=r"""(function(){var el=document.getElementById('kdo-spons');if(!el||!window.fetch)return;
var U=%URL%,K=%KEY%,s=el.getAttribute('data-s')||'',ind=el.getAttribute('data-i')||'',p=el.getAttribute('data-p')||'/';
var q='select=id,name,claimed_page,subcategory,suburb,suburb_slug,description,photos,verified,plan,sponsored&order=sponsored.desc,plan.desc,updated_at.desc&limit=24';
if(s)q+='&or=(sponsor_suburbs.cs.{'+encodeURIComponent(s)+'},suburb_slug.eq.'+encodeURIComponent(s)+')';
if(ind)q+='&industry=in.('+encodeURIComponent(ind)+')';
function esc(t){return String(t==null?'':t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function safe(u){return /^https?:\/\//i.test(u||'')?u:''}
function own(u){return /^https:\/\/(www\.)?familydayout\.com\.au\//i.test(u||'')?u.replace(/^https:\/\/(www\.)?familydayout\.com\.au\//i,p):''}
function card(x){var link=own(x.claimed_page)||p+'business/?id='+x.id,img=(x.photos&&x.photos[0]&&safe(x.photos[0]))?'<img class="sp-img" src="'+esc(x.photos[0])+'" alt="'+esc(x.name)+'" loading="lazy">':'';
  var d=(x.description||'');if(d.length>170)d=d.slice(0,167).replace(/\s+\S*$/,'')+'…';
  return '<li class="card sp-card">'+img+(x.sponsored?'<span class="badge b-spons">Sponsored</span> ':'')+(x.verified==='yes'?'<span class="badge b-claimed">✔ Verified</span> ':'')+
  '<a class="t" href="'+link+'">'+esc(x.name)+'</a><div class="dist">'+esc([x.subcategory,x.suburb].filter(Boolean).join(' · '))+'</div>'+(d?'<div class="why">'+esc(d)+'</div>':'')+'</li>'}
var HH={headers:{apikey:K,Authorization:'Bearer '+K}};function J(u){return fetch(u,HH).then(function(r){return r.ok?r.json():[]}).catch(function(){return []})}function ed(x){return new Date(x+'T00:00:00').toLocaleDateString('en-AU',{weekday:'short',day:'numeric',month:'short'})}function evc(e){return '<li class="card sp-card"><a class="t" href="'+p+'event/?id='+e.id+'">'+esc(e.title)+'</a><div class="dist">'+esc(ed(e.starts_on)+(e.ends_on&&e.ends_on!==e.starts_on?' to '+ed(e.ends_on):'')+(e.times?' · '+e.times:'')+' · '+e.business)+'</div></li>'}Promise.all([J(U+'/rest/v1/public_listings?'+q),(s&&!ind)?J(U+'/rest/v1/public_events?select=id,title,starts_on,ends_on,times,business&suburb_slug=eq.'+encodeURIComponent(s)+'&order=starts_on.asc&limit=3'):Promise.resolve([])]).then(function(res){var a=res[0],evs=res[1]||[];
 a=(a||[]).filter(function(x){if(!x.sponsored&&x.claimed_page){var c=own(x.claimed_page).replace(p,'');if(c&&document.querySelector('section.claimed a[href$="'+c.replace(/"/g,'')+'"]'))return false}return x.sponsored||!s||x.suburb_slug===s});if(!a.length&&!evs.length)return;
 var sp=a.filter(function(x){return x.sponsored}).slice(0,6),fr=a.filter(function(x){return !x.sponsored}).slice(0,s?6:12),h='';
 if(sp.length)h+='<h2>Sponsored</h2><ul class="cards">'+sp.map(card).join('')+'</ul>';
 if(fr.length)h+='<h2>'+(document.querySelector('section.claimed')?'More local businesses':'Local businesses')+'</h2><ul class="cards">'+fr.map(card).join('')+'</ul>';
 if(evs.length)h+='<h2>Upcoming events</h2><ul class="cards">'+evs.map(evc).join('')+'</ul>';el.innerHTML=h+'<p class="sp-note"><a href="'+p+'list-your-venue/">Get your business here</a></p>';el.hidden=false})})();"""
open(R+'/sponsored.js','w').write(JS.replace('%URL%',json.dumps(SB_URL)).replace('%KEY%',json.dumps(SB_KEY)))
CSS='.spons{border:2px solid var(--great);border-radius:16px;padding:12px 14px;margin:14px 0;background:var(--surface)}.spons h2{margin:0 0 8px;font-size:1.1rem}.spons .cards{margin:0}.sp-img{width:100%;max-height:160px;object-fit:cover;border-radius:10px;margin-bottom:6px;display:block}.sp-note{margin:6px 0 0;font-size:.85rem}'
css=open(R+'/site.css').read()
css=re.sub(r'\n\.spons\{.*\n','\n',css)
open(R+'/site.css','w').write(css.rstrip('\n')+'\n'+CSS+'\n')
def slot(s,i,p): return f'<!--kdo-spons--><div id="kdo-spons" class="spons" hidden data-s="{s}" data-i="{i}" data-p="{p}"></div><script src="{p}sponsored.js" defer></script><!--/kdo-spons-->'
def clean(t): return re.sub(r'<!--kdo-spons-->.*?<!--/kdo-spons-->','',t,flags=re.S)
subs={x[0] for x in json.load(open(R+'/dashboard/suburbs.json'))}
n=0
def write(f,t,new):
    global n
    if new!=t: open(f,'w').write(new); n+=1
for s in sorted(subs):
    f=f'{R}/vic/{s}/index.html'
    if os.path.exists(f):
        t=open(f).read(); c=clean(t)
        new=re.sub(r'(<main><h1>.*?</h1>\s*<p class="meta">.*?</p>)',lambda m:m.group(1)+slot(s,'','../../'),c,count=1,flags=re.S)
        write(f,t,new)
    for lp,inds in LISTS.items():
        f=f'{R}/vic/{s}/{lp}/index.html'
        if not os.path.exists(f): continue
        t=open(f).read(); c=clean(t)
        new,cnt=re.subn(r'(<main><h1>.*?</h1>\s*<p class="lede">.*?</p>)',lambda m:m.group(1)+slot(s,','.join(inds),'../../../'),c,count=1,flags=re.S)
        if not cnt:
            k=c.find('<!--kdo-claimed-->'); k=k if k>=0 else c.find('<ul class="cards">')
            if k<0: continue
            new=c[:k]+slot(s,','.join(inds),'../../../')+c[k:]
        write(f,t,new)
for f in glob.glob(R+'/business-directory/*/index.html'):
    cat=f.split('/')[-2]; t=open(f).read(); c=clean(t)
    new=re.sub(r'(<h1>.*?</h1><p class="lede">.*?</p>)',lambda m:m.group(1)+slot('',cat,'../../'),c,count=1,flags=re.S)
    write(f,t,new)
print('pages changed',n)
