(function(){var el=document.getElementById('kdo-spons');if(!el||!window.fetch)return;
var U="https://xacvwrgykbwreasmqjxg.supabase.co",K="sb_publishable_dgNNat2KvYjc0-pOOemSrg_El-kKDIk",s=el.getAttribute('data-s')||'',ind=el.getAttribute('data-i')||'',p=el.getAttribute('data-p')||'/';
var q='select=name,website,industry,subcategory,suburb,suburb_slug,description,booking_url,photos,verified,plan,claimed_page&sponsored=is.true&order=plan.desc,updated_at.desc&limit=6';
if(s)q+='&or=(sponsor_suburbs.cs.{'+encodeURIComponent(s)+'},suburb_slug.eq.'+encodeURIComponent(s)+')';
if(ind)q+='&industry=in.('+encodeURIComponent(ind)+')';
function esc(t){return String(t==null?'':t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function safe(u){return /^https?:\/\//i.test(u||'')?u:''}
fetch(U+'/rest/v1/public_listings?'+q,{headers:{apikey:K,Authorization:'Bearer '+K}}).then(function(r){return r.ok?r.json():[]}).then(function(a){
 if(!a||!a.length)return;var h='<h2>Sponsored</h2><ul class="cards">';
 a.forEach(function(x){var link=safe(x.claimed_page)||safe(x.website)||safe(x.booking_url),img=(x.photos&&x.photos[0]&&safe(x.photos[0]))?'<img class="sp-img" src="'+esc(x.photos[0])+'" alt="'+esc(x.name)+'" loading="lazy">':'';
  var d=(x.description||'');if(d.length>170)d=d.slice(0,167).replace(/\s+\S*$/,'')+'…';
  h+='<li class="card sp-card">'+img+'<span class="badge b-spons">Sponsored</span>'+(x.verified==='yes'?' <span class="badge b-claimed">✔ Verified</span>':'')+
  ' '+(link?'<a class="t" href="'+esc(link)+'" rel="sponsored noopener" target="_blank">'+esc(x.name)+'</a>':'<span class="t">'+esc(x.name)+'</span>')+
  '<div class="dist">'+esc([x.subcategory,x.suburb].filter(Boolean).join(' · '))+'</div>'+(d?'<div class="why">'+esc(d)+'</div>':'')+'</li>'});
 el.innerHTML=h+'</ul><p class="sp-note"><a href="'+p+'list-your-venue/">Get your business here</a></p>';el.hidden=false}).catch(function(){})})();