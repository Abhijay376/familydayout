(function(){var el=document.getElementById('kdo-spons');if(!el||!window.fetch)return;
var U="https://xacvwrgykbwreasmqjxg.supabase.co",K="sb_publishable_dgNNat2KvYjc0-pOOemSrg_El-kKDIk",s=el.getAttribute('data-s')||'',ind=el.getAttribute('data-i')||'',p=el.getAttribute('data-p')||'/';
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
 if(evs.length)h+='<h2>Upcoming events</h2><ul class="cards">'+evs.map(evc).join('')+'</ul>';el.innerHTML=h+'<p class="sp-note"><a href="'+p+'list-your-venue/">Get your business here</a></p>';el.hidden=false})})();