# Internal links for the business directory: home page section, list-your-venue industry links,
# register form options + ?type= preselect, place pages -> their directory category, sitemap.
import re,glob,os,json,html
R='/home/claude/fdo-repo'
D=json.load(open('/home/claude/biz_places.json'))
CAT={"Cafe or restaurant":("cafes-restaurants","Family-friendly cafes and restaurants"),"Indoor play":("indoor-play-centres","Indoor play centres"),"Climbing":("climbing-gyms","Climbing gyms"),
 "Cinema":("cinemas","Cinemas"),"Zoo, farm or wildlife park":("zoos-farms-wildlife-parks","Zoos, farms and wildlife parks"),"Museum or gallery":("museums-galleries","Museums and galleries"),
 "Pool or water play":("pools-water-parks","Pools and water parks"),"Shopping centre":("shopping-centres","Shopping centres"),"Holiday park":("holiday-parks","Family holiday parks")}
NEW=[("swim-schools","Swim schools"),("party-venues-entertainers","Party venues and entertainers"),("kids-classes-activities","Kids classes"),("school-holiday-programs","School holiday programs")]
clean=lambda s:re.sub(r'<!--kdo-dir-->.*?<!--/kdo-dir-->','',s,flags=re.S)
# home
f=R+'/index.html';s=clean(open(f).read())
counts={}
for d in D:
    if d['type'] in CAT: counts[d['type']]=counts.get(d['type'],0)+1
sec=('<!--kdo-dir--><section class="prose" style="max-width:none"><h2>Kids and family business directory</h2>'
     '<p>Cafes, play centres, pools, farms, museums, holiday parks and more across Victoria, sorted by category. Run a business for families? <a href="list-your-venue/">List it free</a>.</p><ul class="chips">'
     +''.join(f'<li><a class="chip" href="business-directory/{sl}/">{html.escape(t)} <span class="meta">({counts.get(k,0):,})</span></a></li>' for k,(sl,t) in CAT.items())
     +'<li><a class="chip" href="business-directory/">All categories</a></li></ul></section><!--/kdo-dir-->')
s=s.replace('<section id="story" class="prose">',sec+'<section id="story" class="prose">',1); open(f,'w').write(s)
# list-your-venue: industry links
f=R+'/list-your-venue/index.html';s=clean(open(f).read())
LOOK={"cafes-restaurants":"High chairs, kids' menu, play corner, pram space","indoor-play-centres":"Ages, session times, grip socks, toddler area, cafe","climbing-gyms":"Kids' sessions, ages, parties, holiday classes",
 "cinemas":"Kids' and baby sessions, sensory-friendly screenings, prices","zoos-farms-wildlife-parks":"Feeding times, prices, prams, food, holiday events","museums-galleries":"Hands-on spaces, kids' trails, free entry, holiday programs",
 "pools-water-parks":"Hours, entry prices, toddler pool, lessons, shade","shopping-centres":"Play areas, parents' rooms, holiday events, parking","holiday-parks":"Pools, jumping pillows, cabins, kids' club",
 "swim-schools":"Lesson levels, class times, prices, trial lessons","party-venues-entertainers":"Party packages, prices, ages, areas you travel to","kids-classes-activities":"Ages, term times, prices, free trials","school-holiday-programs":"Dates, ages, daily activities, CCS, booking"}
cntslug={CAT[k][0]:v for k,v in counts.items()}
links=('<!--kdo-dir--><h2>List by industry</h2><p>Pick your industry to see what parents look for and what your listing can show.</p><div class="tblwrap"><table class="plans"><thead><tr><th>Industry</th><th>What parents look for</th><th>Listed now</th></tr></thead><tbody>'
  +''.join(f'<tr><th scope="row"><a href="{sl}/">{html.escape(t)}</a></th><td>{html.escape(LOOK.get(sl,""))}</td><td>{(f"{cntslug[sl]:,}" if cntslug.get(sl) else "Be the first")}</td></tr>' for sl,t in list(CAT.values())+NEW)
  +'</tbody></table></div><!--/kdo-dir-->')
s=s.replace('<h2>Compare the plans</h2>',links+'<h2>Compare the plans</h2>',1); open(f,'w').write(s)
# register form: more options + preselect from ?type=
f=R+'/register-your-business/index.html';s=open(f).read()
for o in ["Holiday park","Swim school","Party venue or entertainer","Kids class","School holiday program"]:
    if f'<option>{o}</option>' not in s: s=s.replace("<option>Other kids&#x27;","<option>"+o+"</option><option>Other kids&#x27;",1) if "<option>Other kids&#x27;" in s else s.replace("<option>Other kids'",f"<option>{o}</option><option>Other kids'",1)
if 'kdo-typepre' not in s:
    s=s.replace('</body>','<script id="kdo-typepre">(function(){var t=new URLSearchParams(location.search).get("type"),el=document.getElementById("b-type");if(t&&el){for(var i=0;i<el.options.length;i++)if(el.options[i].text===t)el.selectedIndex=i}})();</script></body>',1)
open(f,'w').write(s)
# place pages -> directory category, in the meta line
n=0
for d in D:
    if d['type'] not in CAT: continue
    f=R+'/'+d['url']+'index.html';s=clean(open(f).read())
    sl,t=CAT[d['type']]; p='../'*d['url'].count('/')
    m=re.search(r'<p class="meta">.*?</p>',s,flags=re.S)
    if not m: continue
    s=s[:m.end()-4]+f'<!--kdo-dir--> · <a href="{p}business-directory/{sl}/">{html.escape(t)} directory</a><!--/kdo-dir-->'+s[m.end()-4:]
    open(f,'w').write(s); n+=1
print('place pages',n)
# sitemap
f=R+'/sitemap-hubs.xml';s=open(f).read()
for pth in sorted(glob.glob(R+'/business-directory/**/index.html',recursive=True)+glob.glob(R+'/list-your-venue/*/index.html')):
    u='https://www.familydayout.com.au/'+os.path.relpath(os.path.dirname(pth),R)+'/'
    if f'<loc>{u}</loc>' not in s: s=s.replace('</urlset>',f'<url><loc>{u}</loc></url></urlset>')
open(f,'w').write(s)
