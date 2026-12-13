import re,json,html
R='/home/claude/fdo-repo'
T=open(R+'/list-your-venue/index.html',encoding='utf-8').read()
SB_URL='https://xacvwrgykbwreasmqjxg.supabase.co'; SB_KEY='sb_publishable_dgNNat2KvYjc0-pOOemSrg_El-kKDIk'
LINKS={"local":{"month":"https://buy.stripe.com/00w8wQaeL8Lb7tweKCejK02","year":"https://buy.stripe.com/9B6cN63Qn6D3cNQ0TMejK03"},
       "regional":{"month":"https://buy.stripe.com/6oU5kE9aH3qR1588meejK00","year":"https://buy.stripe.com/6oUbJ2dqXd1r8xAgSKejK01"}}
PORTAL="https://billing.stripe.com/p/login/6oU5kE9aH3qR1588meejK00"
IND={"indoor-play-centres":["Indoor play centre","Trampoline park","Bowling and arcade","Laser tag and escape rooms","Ninja and obstacle park"],
 "cafes-restaurants":["Cafe with play area","Family restaurant","Takeaway","Ice cream and dessert"],
 "swim-schools":["Swim school","Learn to swim program","Aquatic centre lessons"],
 "pools-water-parks":["Pool and aquatic centre","Water park","Splash pad"],
 "kids-classes-activities":["Dance","Music","Art and craft","Martial arts","Gymnastics","Sport","Coding and STEM","Drama"],
 "school-holiday-programs":["Day program","Holiday camp","Workshop","Vacation care (OSHC)"],
 "party-venues-entertainers":["Party venue","Mobile entertainer","Party hire","Face painting and balloons"],
 "zoos-farms-wildlife-parks":["Open farm","Wildlife park","Zoo","Petting farm"],
 "museums-galleries":["Museum","Gallery","Science centre"],
 "climbing-gyms":["Bouldering gym","Rope climbing gym"],
 "cinemas":["Cinema"],
 "shopping-centres":["Shopping centre"],
 "holiday-parks":["Holiday park","Caravan park","Camping ground"],
 "other":["Other kids' activity","Family service"]}
INDNAME={"indoor-play-centres":"Indoor play","cafes-restaurants":"Cafes and restaurants","swim-schools":"Swim schools","pools-water-parks":"Pools and water parks",
 "kids-classes-activities":"Kids classes","school-holiday-programs":"School holiday programs","party-venues-entertainers":"Party venues and entertainers",
 "zoos-farms-wildlife-parks":"Zoos, farms and wildlife parks","museums-galleries":"Museums and galleries","climbing-gyms":"Climbing gyms","cinemas":"Cinemas",
 "shopping-centres":"Shopping centres","holiday-parks":"Holiday parks","other":"Other"}
head=T[:T.find('<script type="application/ld+json">')]
head=re.sub(r'<title>.*?</title>','<title>Business dashboard | Family Day Out</title>',head)
head=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Manage your Family Day Out business listing: details, photos, sponsored suburbs and plan."><meta name="robots" content="noindex">',head)
head=re.sub(r'<link rel="canonical" href="[^"]*">','<link rel="canonical" href="https://www.familydayout.com.au/dashboard/">',head)
style=T[T.find('<style>'):T.find('</style>')+8]
body=T[T.find('</head>'):T.find('<div class="wrap"><nav class="crumbs"')]
foot=T[T.find('</main></div>'):]
CSS='''<style>
.dash{max-width:860px}.dash label{display:block;margin:10px 0 4px;font-weight:600}.dash input[type=text],.dash input[type=email],.dash input[type=password],.dash input[type=url],.dash textarea,.dash select{width:100%;padding:9px 10px;border:1px solid var(--line);border-radius:10px;font:inherit;background:var(--surface);color:var(--ink)}
.dash textarea{min-height:90px}.dash .row{display:grid;gap:10px}@media(min-width:40rem){.dash .row{grid-template-columns:1fr 1fr}}
.card2{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:14px 16px;margin:14px 0}
.pill{display:inline-block;border-radius:999px;padding:2px 10px;font-size:.85rem;font-weight:600;background:var(--line)}
.pill.ok{background:var(--great-soft);color:var(--great)}.pill.warn{background:#FFF3CC;color:#6b4e00}.pill.bad{background:var(--no-soft);color:var(--no)}
.tags span{display:inline-block;background:var(--chip);border-radius:999px;padding:3px 10px;margin:3px;font-size:.9rem}.tags button{border:0;background:none;cursor:pointer;margin-left:4px}
.feat li{list-style:none}.feat{padding-left:0}.msg{padding:10px 12px;border-radius:10px;margin:10px 0}.msg.err{background:var(--no-soft);color:var(--no)}.msg.ok{background:var(--great-soft);color:var(--great)}
.photos img{width:110px;height:80px;object-fit:cover;border-radius:8px;margin:4px}.hidden{display:none!important}
.dash button,.dash .plan-btn{cursor:pointer}.dash .btn2{padding:9px 14px;border-radius:10px;border:1px solid var(--line);background:var(--surface);font:inherit}
</style>'''
main=('<div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><span><a href="../list-your-venue/">For businesses</a></span><span>Dashboard</span></nav>'
'<main><div class="prose dash">'
'<h1>Business dashboard</h1><div id="msg"></div>'
# auth
'<section id="auth" class="card2"><h2 id="authTitle">Sign in</h2>'
'<p class="meta" id="authIntro">Manage your listing, photos, sponsored suburbs and plan. New here? Create a free account.</p>'
'<label for="em">Email</label><input id="em" type="email" autocomplete="email">'
'<div id="pwWrap"><label for="pw">Password</label><input id="pw" type="password" autocomplete="current-password" minlength="8"></div>'
'<p class="btns"><button class="plan-btn" id="authBtn">Sign in</button> <button class="btn2" id="toggleAuth" type="button">Create an account</button></p>'
'<p><a href="#" id="forgot">Forgot password?</a></p></section>'
# set new password
'<section id="resetBox" class="card2 hidden"><h2>Set a new password</h2><label for="npw">New password (8+ characters)</label><input id="npw" type="password" minlength="8" autocomplete="new-password">'
'<p><button class="plan-btn" id="setPw">Save new password</button></p></section>'
# app
'<section id="app" class="hidden"><p class="meta">Signed in as <b id="who"></b> · <a href="#" id="signout">Sign out</a> · '
f'<a href="{PORTAL}" target="_blank" rel="noopener nofollow">Manage my subscription</a></p>'
'<section id="admin" class="card2 hidden"><h2>Admin</h2><p class="meta">Only you see this. Every change here emails the business automatically (and BCCs you).</p>''<p class="btns" id="adTabs"><button class="btn2" data-f="check">To check</button> <button class="btn2" data-f="all">All listings</button> <button class="btn2" data-f="live">Live</button> <button class="btn2" data-f="paid">Paid</button> <button class="btn2" data-f="users">Accounts</button></p>''<div id="adList"></div></section>''<h2 id="myHead" class="hidden">My listings</h2>'+'<div id="list"></div><p><button class="plan-btn" id="addBtn">Add a listing</button></p>'
'<section id="editor" class="card2 hidden"><h2 id="edTitle">Your listing</h2><div id="statusBox"></div>'
'<div class="row"><div><label for="f_name">Business name *</label><input id="f_name" type="text" maxlength="120"></div>'
'<div><label for="f_website">Website</label><input id="f_website" type="url" placeholder="https://"></div></div>'
'<div class="row"><div><label for="f_industry">Industry *</label><select id="f_industry"></select></div>'
'<div><label for="f_sub">Sub-category</label><select id="f_sub"></select></div></div>'
'<div class="row"><div><label for="f_suburb">Suburb *</label><input id="f_suburb" type="text" list="subList" placeholder="Start typing, e.g. Werribee"></div>'
'<div><label for="f_address">Street address</label><input id="f_address" type="text" maxlength="200"></div></div>'
'<label for="f_claim">Already on Family Day Out? Paste your page link (optional)</label><input id="f_claim" type="url" placeholder="https://www.familydayout.com.au/vic/...">'
'<label for="f_desc">Description for parents</label><textarea id="f_desc" maxlength="1500" placeholder="What families can do, ages it suits, what makes you different"></textarea>'
'<div class="row"><div><label for="f_hours">Opening hours</label><textarea id="f_hours" maxlength="500"></textarea></div>'
'<div><label for="f_prices">Prices</label><textarea id="f_prices" maxlength="500"></textarea></div></div>'
'<div class="row"><div><label for="f_book">Booking link</label><input id="f_book" type="url" placeholder="https://"></div>'
'<div><label for="f_phone">Public phone</label><input id="f_phone" type="text" maxlength="30"></div></div>'
'<label for="f_email">Public email</label><input id="f_email" type="email">'
'<label>Photos <span class="meta" id="photoLimit"></span></label><div class="photos" id="photoList"></div><input id="f_photo" type="file" accept="image/jpeg,image/png,image/webp" multiple>'
'<label>Sponsored suburbs <span class="meta" id="subLimit"></span></label><p class="meta">Your listing shows at the top of these suburb pages, marked Sponsored, while your paid plan is active.</p>'
'<div class="tags" id="subTags"></div><input id="f_addsub" type="text" list="subList" placeholder="Add a suburb"> '
'<label><input id="f_dfm" type="checkbox"> Do it for me: build my listing from my website</label>'
'<p class="btns"><button class="plan-btn" id="saveBtn">Save listing</button> <button class="btn2" id="closeEd" type="button">Close</button> <button class="btn2" id="hideBtn" type="button">Hide my listing</button></p>'
'<div id="payBox" class="card2"></div></section></section>'
'<datalist id="subList"></datalist>'
'<p class="meta">Need help? Email <a href="mailto:hello@familydayout.com.au">hello@familydayout.com.au</a>. See our <a href="../terms/">terms</a> and <a href="../privacy/">privacy policy</a>.</p>'
'</div>')
JS=r'''<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script><script>
(function(){
var SB=supabase.createClient(%SBURL%,%SBKEY%),IND=%IND%,INDN=%INDN%,L=%LINKS%,SUBS=[],SUBN={},user=null,cur=null,mode='in';
var LIM={free:{p:1,s:0},local:{p:10,s:10},regional:{p:20,s:20}};
var FEAT={free:['Listing page with name, address, description and website link','1 photo','Shown on your suburb and category pages'],
 local:['Everything in Free','Up to 10 photos','Hours, prices, phone, email and booking link','Verified badge (after check)','Sponsored spot on up to 10 suburbs','2 events a month on What\'s on','Monthly views report'],
 regional:['Everything in Local','Up to 20 photos','Sponsored spot on up to 20 suburbs','Featured on suburb pages and home page','Unlimited events','Listing write-up and photo tidy by our team']};
var BAD=/\b(fuck|shit|cunt|porn|xxx|casino|viagra|crypto|bitcoin|escort|loan shark)\b/i;
function $(i){return document.getElementById(i)}
function msg(t,ok){$('msg').innerHTML=t?'<div class="msg '+(ok?'ok':'err')+'">'+t+'</div>':'';if(t)window.scrollTo(0,0)}
function esc(s){return (s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
fetch('suburbs.json').then(function(r){return r.json()}).then(function(a){SUBS=a;var dl=$('subList'),h='';a.forEach(function(x){SUBN[x[0]]=x[1];h+='<option value="'+esc(x[1])+'">'});dl.innerHTML=h});
function slugOf(name){name=(name||'').trim().toLowerCase();for(var i=0;i<SUBS.length;i++)if(SUBS[i][1].toLowerCase()===name)return SUBS[i][0];return null}
var si=$('f_industry');Object.keys(IND).forEach(function(k){si.innerHTML+='<option value="'+k+'">'+esc(INDN[k])+'</option>'});
function fillSub(v){var s=$('f_sub');s.innerHTML='';(IND[si.value]||[]).forEach(function(x){s.innerHTML+='<option>'+esc(x)+'</option>'});if(v)s.value=v}
si.onchange=function(){fillSub()};fillSub();
// ---- auth
$('toggleAuth').onclick=function(){mode=mode==='in'?'up':'in';$('authTitle').textContent=mode==='in'?'Sign in':'Create your free account';
 $('authBtn').textContent=mode==='in'?'Sign in':'Create account';$('toggleAuth').textContent=mode==='in'?'Create an account':'I already have an account';$('pw').autocomplete=mode==='in'?'current-password':'new-password'};
$('authBtn').onclick=async function(){var e=$('em').value.trim(),p=$('pw').value,b=$('authBtn');if(b.disabled)return;if(!e||p.length<8){msg('Enter your email and a password of 8 or more characters.');return}
 var lbl=b.textContent;b.disabled=true;b.textContent='Please wait…';msg('');
 var r;try{r=mode==='in'?await SB.auth.signInWithPassword({email:e,password:p}):await SB.auth.signUp({email:e,password:p,options:{emailRedirectTo:location.origin+'/dashboard/'}})}catch(x){r={error:{message:'Could not connect. Check your internet and try again.'}}}
 b.disabled=false;b.textContent=lbl;
 if(r.error){var m=r.error.message||'';if(/after \d+ seconds|rate limit/i.test(m))m='We already sent you an email. Please check your inbox (and spam folder). You can try again in a minute.';else if(/Email not confirmed/i.test(m))m='Please confirm your email first: click the link in the email we sent you (check spam too).';else if(/Invalid login/i.test(m))m='That email and password don\'t match. Try again or click Forgot password.';msg(m);return}
 if(mode==='up'&&!r.data.session){msg('Check your email and click the link to confirm your account, then sign in.',true);return}};
$('forgot').onclick=async function(ev){ev.preventDefault();var e=$('em').value.trim();if(!e){msg('Type your email above first, then click Forgot password.');return}
 var r=await SB.auth.resetPasswordForEmail(e,{redirectTo:location.origin+'/dashboard/?reset=1'});msg(r.error?r.error.message:'If that email has an account, we\'ve sent a link to reset your password.',!r.error)};
$('setPw').onclick=async function(){var p=$('npw').value;if(p.length<8){msg('Use 8 or more characters.');return}var r=await SB.auth.updateUser({password:p});
 if(r.error){msg(r.error.message);return}msg('Password saved.',true);$('resetBox').classList.add('hidden');show()};
$('signout').onclick=async function(e){e.preventDefault();await SB.auth.signOut();location.href=location.pathname};
SB.auth.onAuthStateChange(function(ev,s){user=s&&s.user;if(ev==='PASSWORD_RECOVERY'){$('auth').classList.add('hidden');$('resetBox').classList.remove('hidden');return}show()});
function show(){if(!user){$('auth').classList.remove('hidden');$('app').classList.add('hidden');return}
 $('auth').classList.add('hidden');$('app').classList.remove('hidden');$('who').textContent=user.email;load()}
// ---- listings
var ST={draft:['Draft',''],review:['Under review','warn'],live:['Live','ok'],changes:['Changes needed','bad'],hidden:['Hidden',''],cancelled:['Cancelled','bad']};
var PAY={none:['No paid plan',''],active:['Active','ok'],past_due:['Payment failed','bad'],cancelled:['Cancelled','bad']};
function pill(m,k){var x=m[k]||[k,''];return '<span class="pill '+x[1]+'">'+esc(x[0])+'</span>'}
async function load(){adminInit();var r=await SB.from('listings').select('*').eq('owner',user.id).order('created_at');if(r.error){msg(r.error.message);return}
 var h='';(r.data||[]).forEach(function(x){h+='<div class="card2"><b>'+esc(x.name)+'</b> · '+esc(x.suburb||'')+'<br>'+pill(ST,x.status)+' '+
  (x.verified==='yes'?'<span class="pill ok">✔ Verified</span>':'<span class="pill">Not verified</span>')+' <span class="pill">'+x.plan.charAt(0).toUpperCase()+x.plan.slice(1)+' plan</span> '+(x.plan!=='free'?pill(PAY,x.payment):'')+
  (x.score!=null?' <span class="pill">Score '+x.score+'%</span>':'')+'<p><button class="btn2" data-id="'+x.id+'">Edit</button></p></div>'});
 $('list').innerHTML=h||'<p>You have no listings yet. Click <b>Add a listing</b> to start. It\'s free.</p>';
 window._ls=r.data||[];[].forEach.call($('list').querySelectorAll('button[data-id]'),function(b){b.onclick=function(){edit(window._ls.find(function(z){return z.id===b.dataset.id}))}})}

// ---- admin (RLS lets admins read and update everything)
var isAdmin=null,adF='check',AD={l:[],u:{}};
async function adminInit(){if(isAdmin===null){var r=await SB.from('profiles').select('is_admin').eq('id',user.id).maybeSingle();isAdmin=!!(r.data&&r.data.is_admin);
  if(isAdmin){$('admin').classList.remove('hidden');$('myHead').classList.remove('hidden');[].forEach.call($('adTabs').querySelectorAll('button'),function(b){b.onclick=function(){adF=b.dataset.f;adRender()}})}}
 if(isAdmin)adLoad()}
async function adLoad(){var a=await SB.from('listings').select('*').order('updated_at',{ascending:false});var u=await SB.from('profiles').select('id,email,created_at,is_admin').order('created_at',{ascending:false});
 AD.l=a.data||[];AD.ul=u.data||[];AD.u={};AD.ul.forEach(function(x){AD.u[x.id]=x});adRender()}
function adRender(){[].forEach.call($('adTabs').querySelectorAll('button'),function(b){b.className=b.dataset.f===adF?'plan-btn':'btn2'});
 if(adF==='users'){$('adList').innerHTML='<p class="meta">'+AD.ul.length+' accounts</p>'+AD.ul.map(function(x){var n=AD.l.filter(function(l){return l.owner===x.id}).length;
   return '<div class="card2"><b>'+esc(x.email)+'</b>'+(x.is_admin?' <span class="pill ok">Admin</span>':'')+'<br><span class="meta">Joined '+new Date(x.created_at).toLocaleDateString('en-AU')+' · '+n+' listing'+(n===1?'':'s')+'</span></div>'}).join('');return}
 var L=AD.l.filter(function(x){return adF==='all'||(adF==='check'&&(x.needs_review||x.status==='review'))||(adF==='live'&&x.status==='live')||(adF==='paid'&&x.plan!=='free')});
 $('adList').innerHTML=(L.length?'':'<p>Nothing here.</p>')+L.map(function(x){var o=AD.u[x.owner]||{};
  return '<div class="card2"><b>'+esc(x.name)+'</b> · '+esc(x.suburb||'')+' · '+esc(INDN[x.industry]||x.industry||'')+'<br>'+pill(ST,x.status)+(x.needs_review?' <span class="pill warn">Edited, to check</span>':'')+' '+
   (x.verified==='yes'?'<span class="pill ok">✔ Verified</span>':'<span class="pill">Not verified</span>')+' <span class="pill">'+x.plan+'</span> '+(x.plan!=='free'?pill(PAY,x.payment):'')+(x.score!=null?' <span class="pill">Score '+x.score+'%</span>':'')+
   '<p class="meta">Owner: '+esc(o.email||'?')+' · updated '+new Date(x.updated_at).toLocaleString('en-AU')+(x.website?' · <a href="'+esc(x.website)+'" target="_blank" rel="noopener nofollow">website</a>':'')+(x.status==='live'?' · <a href="../business/?id='+x.id+'" target="_blank">view page</a>':'')+'</p>'+
   (x.description?'<p>'+esc(x.description.slice(0,300))+(x.description.length>300?'…':'')+'</p>':'<p class="meta">No description.</p>')+
   (x.review_notes?'<p class="meta"><b>Notes:</b> '+esc(x.review_notes)+'</p>':'')+
   '<p class="btns"><button class="plan-btn" data-a="live" data-id="'+x.id+'">Approve</button> <button class="btn2" data-a="changes" data-id="'+x.id+'">Needs changes</button> '+
   '<button class="btn2" data-a="verify" data-id="'+x.id+'">'+(x.verified==='yes'?'Unverify':'Verify')+'</button> <button class="btn2" data-a="hidden" data-id="'+x.id+'">Hide</button> <button class="btn2" data-a="edit" data-id="'+x.id+'">Edit</button></p></div>'}).join('');
 [].forEach.call($('adList').querySelectorAll('button[data-a]'),function(b){b.onclick=function(){adAct(b.dataset.a,b.dataset.id)}})}
async function adAct(a,id){var x=AD.l.find(function(z){return z.id===id});if(!x)return;var d;
 if(a==='edit'){edit(x);return}
 if(a==='live')d={status:'live',needs_review:false,reviewed_at:new Date().toISOString()};
 if(a==='hidden'){if(!confirm('Hide '+x.name+' from the site?'))return;d={status:'hidden',needs_review:false}}
 if(a==='verify')d={verified:x.verified==='yes'?'no':'yes'};
 if(a==='changes'){var n=prompt('What should '+x.name+' change? This goes in the email to them.',x.review_notes||'');if(!n)return;d={status:'changes',review_notes:n,needs_review:false,reviewed_at:new Date().toISOString()}}
 var r=await SB.from('listings').update(d).eq('id',id);msg(r.error?r.error.message:'Done: '+x.name+(a==='live'?' is live. The business has been emailed.':a==='changes'?' was sent your notes by email.':'.'),!r.error);adLoad()}
var subs=[],photos=[];
function renderSubs(){var lim=LIM[(cur&&cur.plan)||'free'].s;$('subLimit').textContent='('+subs.length+' of '+lim+')';
 $('subTags').innerHTML=subs.map(function(s,i){return '<span>'+esc(SUBN[s]||s)+'<button data-i="'+i+'" aria-label="Remove">×</button></span>'}).join('');
 [].forEach.call($('subTags').querySelectorAll('button'),function(b){b.onclick=function(){subs.splice(+b.dataset.i,1);renderSubs()}});
 $('f_addsub').disabled=subs.length>=lim;$('f_addsub').placeholder=lim?'Add a suburb':'Upgrade to Local or Regional to sponsor suburbs'}
function renderPhotos(){var lim=LIM[(cur&&cur.plan)||'free'].p;$('photoLimit').textContent='('+photos.length+' of '+lim+')';
 $('photoList').innerHTML=photos.map(function(u,i){return '<span><img src="'+esc(u)+'" alt=""><button class="btn2" data-i="'+i+'">Remove</button></span>'}).join('');
 [].forEach.call($('photoList').querySelectorAll('button'),function(b){b.onclick=function(){photos.splice(+b.dataset.i,1);renderPhotos()}});$('f_photo').disabled=photos.length>=lim}
$('f_addsub').onchange=function(){var s=slugOf(this.value);if(!s){msg('Pick a suburb from the list.');return}var lim=LIM[(cur&&cur.plan)||'free'].s;
 if(subs.indexOf(s)<0&&subs.length<lim)subs.push(s);this.value='';msg('');renderSubs()};
$('f_photo').onchange=async function(){var lim=LIM[(cur&&cur.plan)||'free'].p,files=[].slice.call(this.files);for(var i=0;i<files.length&&photos.length<lim;i++){var f=files[i];
  if(f.size>5242880){msg(f.name+' is bigger than 5 MB.');continue}var path=user.id+'/'+Date.now()+'-'+f.name.replace(/[^a-zA-Z0-9.]+/g,'-');
  var r=await SB.storage.from('listing-photos').upload(path,f,{contentType:f.type});if(r.error){msg(r.error.message);continue}
  photos.push(SB.storage.from('listing-photos').getPublicUrl(path).data.publicUrl)}this.value='';renderPhotos()};
function edit(x){cur=x||{plan:'free',status:'draft'};$('editor').classList.remove('hidden');$('edTitle').textContent=x?'Edit '+x.name:'Add a listing';
 $('f_name').value=cur.name||'';$('f_website').value=cur.website||'';si.value=cur.industry||'indoor-play-centres';fillSub(cur.subcategory);
 $('f_suburb').value=cur.suburb||'';$('f_address').value=cur.address||'';$('f_claim').value=cur.claimed_page||'';$('f_desc').value=cur.description||'';
 $('f_hours').value=cur.hours||'';$('f_prices').value=cur.prices||'';$('f_book').value=cur.booking_url||'';$('f_phone').value=cur.phone||'';$('f_email').value=cur.email||'';
 $('f_dfm').checked=!!cur.want_done_for_me;subs=(cur.sponsor_suburbs||[]).slice();photos=(cur.photos||[]).slice();renderSubs();renderPhotos();
 var paidOnly=['f_hours','f_prices','f_book','f_phone','f_email'];paidOnly.forEach(function(i){$(i).disabled=cur.plan==='free';$(i).title=cur.plan==='free'?'Available on Local and Regional plans':''});
 $('hideBtn').classList.toggle('hidden',!x);
 var sb='';if(x){sb='<p>'+pill(ST,x.status)+' '+(x.verified==='yes'?'<span class="pill ok">✔ Verified</span>':'<span class="pill">Not verified</span>')+(x.score!=null?' <span class="pill">Optimisation '+x.score+'%</span>':'')+'</p>'+
  (x.review_notes?'<div class="msg '+(x.status==='changes'?'err':'ok')+'"><b>Notes from our team:</b> '+esc(x.review_notes)+'</div>':'')}
 $('statusBox').innerHTML=sb;
 var p=cur.plan,ph='<h3>Your plan: '+p.charAt(0).toUpperCase()+p.slice(1)+'</h3>';
 if(p!=='free')ph+='<p>Payment: '+pill(PAY,cur.payment)+(cur.paid_until?' · renews '+new Date(cur.paid_until).toLocaleDateString('en-AU'):'')+'</p>';
 ph+='<ul class="feat">'+['free','local','regional'].map(function(k){return FEAT[k].map(function(f){var on=(k==='free')||(k==='local'&&p!=='free')||(k==='regional'&&p==='regional');return '<li>'+(on?'✅ ':'⬜ ')+esc(f)+'</li>'}).join('')}).filter(function(_,i){return true}).join('')+'</ul>';
 if(x&&p!=='regional'){var ref='&client_reference_id='+x.id;var pe='?prefilled_email='+encodeURIComponent(user.email);
  ph+='<p><b>Upgrade:</b></p><div class="btns">'+(p==='free'?'<a class="plan-btn" href="'+L.local.month+pe+ref+'">Local $9/month</a> <a class="ghost" href="'+L.local.year+pe+ref+'">Local $90/year</a> ':'')+
  '<a class="plan-btn" href="'+L.regional.month+pe+ref+'">Regional $19/month</a> <a class="ghost" href="'+L.regional.year+pe+ref+'">Regional $190/year</a></div><p class="meta">Your plan switches on automatically after payment.</p>'}
 else if(!x)ph+='<p class="meta">Save your listing first, then you can upgrade.</p>';
 $('payBox').innerHTML=ph;$('editor').scrollIntoView()}
$('addBtn').onclick=function(){edit(null)};$('closeEd').onclick=function(){$('editor').classList.add('hidden');cur=null};
$('hideBtn').onclick=async function(){if(!cur||!cur.id)return;if(!confirm('Hide this listing from the site? You can show it again by saving.'))return;
 var r=await SB.from('listings').update({status:'hidden'}).eq('id',cur.id);msg(r.error?r.error.message:'Listing hidden.',!r.error);load()};
$('saveBtn').onclick=async function(){var name=$('f_name').value.trim(),sub=$('f_suburb').value.trim(),slug=slugOf(sub);
 if(!name){msg('Add your business name.');return}if(!slug){msg('Pick your suburb from the list.');return}
 var text=[name,$('f_desc').value,$('f_hours').value,$('f_prices').value].join(' ');if(BAD.test(text)){msg('Please remove words that aren\'t suitable for a family site.');return}
 var d={name:name,website:$('f_website').value.trim()||null,industry:si.value,subcategory:$('f_sub').value,suburb:SUBN[slug],suburb_slug:slug,address:$('f_address').value.trim()||null,
  claimed_page:$('f_claim').value.trim()||null,description:$('f_desc').value.trim()||null,hours:$('f_hours').value.trim()||null,prices:$('f_prices').value.trim()||null,
  booking_url:$('f_book').value.trim()||null,phone:$('f_phone').value.trim()||null,email:$('f_email').value.trim()||null,photos:photos,sponsor_suburbs:subs,want_done_for_me:$('f_dfm').checked};
 var r;if(cur&&cur.id){r=await SB.from('listings').update(d).eq('id',cur.id).select().single()}else{d.owner=user.id;r=await SB.from('listings').insert(d).select().single()}
 if(r.error){msg(r.error.message);return}msg('Saved. Our team checks new changes within one business day and emails you.',true);edit(r.data);load()};
(async function(){var qs=new URLSearchParams(location.search),th=qs.get('token_hash'),ty=qs.get('type');if(th&&ty){var v=await SB.auth.verifyOtp({token_hash:th,type:ty});history.replaceState(null,'',location.pathname+(ty==='recovery'?'?reset=1':''));if(v.error){msg('That link has expired or was already used. Sign in, or click Forgot password to get a new link.')}else if(ty==='recovery'){user=v.data.user;$('auth').classList.add('hidden');$('resetBox').classList.remove('hidden');return}else{msg(ty==='email_change'?'Your new email address is confirmed.':'Your email is confirmed. Welcome to Family Day Out!',true)}}var r=await SB.auth.getSession();user=r.data.session&&r.data.session.user;if(new URLSearchParams(location.search).get('reset')&&user){$('auth').classList.add('hidden');$('resetBox').classList.remove('hidden');return}show()})();
})();</script>'''
JS=(JS.replace('%SBURL%',json.dumps(SB_URL)).replace('%SBKEY%',json.dumps(SB_KEY)).replace('%IND%',json.dumps(IND)).replace('%INDN%',json.dumps(INDNAME)).replace('%LINKS%',json.dumps(LINKS)))
page=head+style+CSS+body+main+foot.replace('</body>',JS+'</body>',1)
open(R+'/dashboard/index.html','w',encoding='utf-8').write(page)
print(len(page))
