# Directory pages for industries with no listings yet: a real parent guide + "be the first listed".
# Claimed listings get added on top by add_claimed.py (it inserts before <h2>Listed now</h2>).
import os,json,html,re
import importlib.util
R='/home/claude/fdo-repo'; BASE='https://www.familydayout.com.au/'
spec=importlib.util.spec_from_file_location('b','/home/claude/tools/build_biz_directory.py')
e=lambda x:html.escape(x,quote=False)
G={
"sailing-water-sports":dict(title="Sailing and water sports",who="sailing and water sports",
 seo="Sailing and Boating Directory Victoria: Kids Sailing Clubs and Water Sports | Family Day Out",
 h1="Sailing and boating directory, Victoria",
 biz="Run a sailing club, sailing school, boat hire, kayak or paddleboard hire, surf school or other boating or water sports business? Add it to our sailing and boating business directory for free. Parents find you by suburb, on our school holiday and teen pages, and right here.",
 intro="Kids' sailing programs, sailing schools, kayak and paddleboard hire and other water sports for families across Victoria. A great outdoor activity for the summer holidays.",
 look=["Instructors with a current Australian Sailing or Paddle Australia qualification, first aid and a Victorian Working with Children Check","Boats, sails and lifejackets supplied, and lifejackets worn the whole time on the water","Clear ages and levels, from first-timers to kids who already sail","Half-day sessions for younger kids, and a certificate at the end","A plan for bad weather, such as shore activities instead","Change rooms and showers at the club, and where parents can watch"],
 timing="Summer school holiday programs (late December to January) fill fast. Book in November or early December. Many clubs also run weekend and term programs from spring.",
 faq=[("What age can kids start sailing?","Many clubs run beginner programs for kids from about 7 to 12, and separate programs for teens from about 12 to 17."),
      ("Does my child need to be a strong swimmer?","Being comfortable in the water helps, but kids wear a lifejacket the whole time they are on the water, and instructors stay close by in a safety boat."),
      ("What if the weather is bad?","Sailing usually goes ahead in light rain and fresh breezes. If it's too windy or there's lightning, most programs switch to shore activities until it's safe."),
      ("What should kids bring?","A hat, sunscreen, water bottle, snack, towel, spare clothes and shoes that can get wet. A spray jacket or wetsuit helps on cooler days.")]),
"gaming":dict(title="Gaming and video game parties",who="gaming and video game party businesses",
 seo="Gaming Business Directory Victoria: Video Game Parties, Gaming Centres and Esports | Family Day Out",
 h1="Gaming business directory, Victoria",
 intro="Video game party trailers, gaming centres, esports clubs and VR arcades for kids and teens across Victoria. Great for birthday parties, school holidays and rainy days.",
 biz="Run a video game party business, gaming centre, LAN or esports venue, VR arcade or kids' coding and game design class? Add it to our gaming business directory for free. Parents find you by suburb, by activity and on our school holiday and teen pages.",
 look=["Games that suit your child's age, and a list of games you can approve before the party","Staff who run the session and help younger kids learn the games","How many kids can play at once, and the price for extras","Screen time breaks, drinks and somewhere for parents to wait","Public liability insurance and a Victorian Working with Children Check","For mobile parties: how much space and power they need, and any travel fee"],
 timing="Weekend party slots book out early, and December and the school holidays go first. Book 4 to 6 weeks ahead if you can.",
 faq=[("What age suits a video game party?","Most suit kids from about 6 up, and teens love them too. Ask which games they bring and check the age classifications."),
      ("Video game party at home or at a gaming centre?","A mobile game trailer comes to your house or park, so kids don't travel. A gaming centre has more space and no setup."),
      ("How long should a gaming party be?","An hour or two of gaming is plenty for most kids, with a break for food and cake.")]),
"family-photography":dict(title="Family photographers",who="family photographers",
 seo="Family Photographers Victoria: Outdoor Family Photo Sessions Directory | Family Day Out",
 h1="Family photographers directory, Victoria",
 intro="Outdoor family photo sessions in parks, beaches and gardens across Victoria, plus newborn, maternity and kids' portrait photographers. A relaxed way to mark a family day out.",
 biz="Are you a family, newborn or kids' photographer? Add your business to our family photographers directory for free. Parents find you by suburb, and you can show your favourite parks and beaches for sessions.",
 look=["Photos in their portfolio of families with kids the same age as yours","How long the session runs, and whether kids can take breaks to play","How many edited photos you get, and when","Where they shoot: parks, beaches or gardens near you, and a plan if it rains","Total price, including any travel fee, prints or albums","Public liability insurance, and a Victorian Working with Children Check if they photograph kids on their own"],
 timing="Golden hour, the hour after sunrise or before sunset, gives the softest light. Spring and autumn are popular, and Christmas mini sessions book out early.",
 faq=[("What should we wear for outdoor family photos?","Pick two or three colours that go together rather than matching outfits. Avoid big logos, and bring a spare top for little ones."),
      ("What age is best for family photos?","Any age works. Toddlers do best with a short session and time to play, so ask the photographer how they handle little kids."),
      ("What if it rains on the day?","Most photographers move the session to another day for free if the weather is bad. Ask about their weather plan before you book.")]),
"swim-schools":dict(title="Swim schools",who="swim schools",
 intro="Swim schools and learn-to-swim programs across Victoria for babies, toddlers and school-age kids.",
 look=["Teachers with a current swim teaching qualification (such as AUSTSWIM or Swim Australia) and a Victorian Working with Children Check","Small classes, especially for babies and toddlers","Clear levels, so you know what your child is working towards","A warm indoor pool if you want lessons all year","Make-up lessons if your child is sick","Free trial or assessment lesson before you sign up"],
 timing="Most swim schools run in school terms, with intensive programs in the school holidays. Summer terms fill fast, so book before the holidays end.",
 faq=[("What age can kids start swim lessons?","Many swim schools take babies from about 6 months in parent-and-baby classes. Kids usually swim without a parent from about 3 years old."),
      ("How often should kids have lessons?","Once a week through the school term is most common. Holiday intensives (daily lessons for a week) help kids jump a level quickly."),
      ("Are swim lessons in schools enough?","School programs help, but they are short. Most parents add weekly lessons until their child can swim and float safely on their own.")]),
"party-venues-entertainers":dict(title="Kids party venues and entertainers",who="kids party venues and entertainers",
 intro="Kids party venues, party rooms and entertainers who come to you, across Victoria.",
 look=["What the package includes: host, food, drinks, invitations, lolly bags","How many kids are included and the price for extras","Ages it suits, so younger and older kids both have fun","How long the party runs and how long you have the room","Public liability insurance and a Victorian Working with Children Check for entertainers","How far a mobile entertainer will travel and any travel fee"],
 timing="Weekend party slots book out weeks ahead, and school holidays and December go first. Book 4 to 6 weeks out if you can.",
 faq=[("Party venue or entertainer at home?","A venue saves cleaning and has the space. An entertainer at home or a park is often cheaper for a smaller group."),
      ("How many kids should I invite?","A common rule is your child's age plus one, but many venues set a minimum number of kids in their packages."),
      ("Do I need to provide food?","Some packages include food, some let you bring your own cake only. Ask before you book.")]),
"kids-classes-activities":dict(title="Kids classes and activities",who="kids classes and activities",
 intro="Dance, music, art, drama, coding, martial arts, gymnastics and sport classes for kids across Victoria.",
 look=["Classes grouped by age and level","Teachers with a Victorian Working with Children Check","A free or cheap trial class","Term fees, what they include, and whether you can pay as you go","Class times that fit after school or weekends","Where the end-of-term shows or gradings are, and any extra costs"],
 timing="Most classes run in school terms and take bookings in the last weeks of the term before. Many offer holiday workshops too.",
 faq=[("How many activities should my child do?","Most families find one or two a week is enough, so kids still have free time and the week isn't rushed."),
      ("Can we try before paying for a term?","Many classes offer a free or cheap trial. Ask, as it's the best way to see if your child likes it."),
      ("Are there classes for toddlers?","Yes. Music, movement, gymnastics and swim classes often start from around 18 months to 3 years, usually with a parent.")]),
"school-holiday-programs":dict(title="School holiday programs",who="school holiday programs",
 intro="School holiday programs, day camps and holiday workshops for kids across Victoria.",
 look=["The dates, daily times and ages","What kids do each day, and what they need to bring","Whether it's an approved program for the Child Care Subsidy (CCS), which can lower the cost","Before and after care if you're working","Staff with a Victorian Working with Children Check and first aid","How bookings and cancellations work"],
 timing="Victorian school holidays come four times a year. Programs open bookings a few weeks before each break, and popular days fill first.",
 faq=[("Can I get the Child Care Subsidy for holiday programs?","Yes, if the program is an approved vacation care service. Check with the provider before you book."),
      ("What ages are holiday programs for?","Most take primary school kids, about 5 to 12. Some have programs for older kids and teens."),
      ("Do I have to book the whole week?","Usually not. Most programs let you book single days.")]),
}
def run():
    b=importlib.util.module_from_spec(spec)
    # reuse helpers without re-running its page building: read source, exec only defs we need
    src=open('/home/claude/tools/build_biz_directory.py').read()
    cut=src.find('counts={}')
    ns={}; exec(src[:cut],ns)
    head,foot,crumbs,bc,faqld,faqhtml,PLANS=ns['head'],ns['foot'],ns['crumbs'],ns['bc'],ns['faqld'],ns['faqhtml'],ns['PLANS']
    ONLY=['sailing-water-sports','gaming','family-photography']
    import urllib.request
    K='sb_publishable_dgNNat2KvYjc0-pOOemSrg_El-kKDIk'
    req=urllib.request.Request('https://xacvwrgykbwreasmqjxg.supabase.co/rest/v1/public_listings?select=id,name,industry,subcategory,suburb,suburb_slug,description,claimed_page,source&order=name',headers={'apikey':K,'Authorization':'Bearer '+K})
    LIVE=json.load(urllib.request.urlopen(req))
    global COUNTS; COUNTS={}
    for slug,g in [(k,v) for k,v in G.items() if k in ONLY]:
        depth=2;p='../../';url=f'business-directory/{slug}/'
        L=[x for x in LIVE if x['industry']==slug]; COUNTS[slug]=len(L)
        h1=g.get('h1',f"{g['title']} directory, Victoria")
        desc=(f"{len(L)} {g['who']} listed in Victoria, with programs, ages and prices. What to look for, when to book, and how to list your business free." if L else
              f"{g['title']} in Victoria for families: what to look for, when to book and parents' questions. Run one? Be the first listed, free.")
        F=g['faq']+[(f"How do I list my business here?",f"Create your free account in our business dashboard, then add your listing. We check it and email you when it's live. Listing is free.")]
        crumbs_i=[("Business directory","business-directory/"),(g['title'],None)]
        def link(x):
            cp=x.get('claimed_page') or ''
            return re.sub(r'^https://(www\.)?familydayout\.com\.au/',p,cp) if re.match(r'^https://(www\.)?familydayout\.com\.au/',cp) else f"{p}business/?id={x['id']}"
        ld=[{"@context":"https://schema.org","@type":"CollectionPage","name":h1,"url":BASE+url,"description":desc},faqld(F),bc(crumbs_i)]
        if L: ld.append({"@context":"https://schema.org","@type":"ItemList","name":h1,"numberOfItems":len(L),"itemListElement":[{"@type":"ListItem","position":i+1,"name":x['name'],"url":BASE+(link(x)[len(p):])} for i,x in enumerate(L)]})
        if L:
            listed='<h2>Listed now</h2><ul class="bizlist">'+''.join(f'<li><a href="{e(link(x))}"><b>{e(x["name"])}</b></a><br><span class="meta">{e(" · ".join(t for t in [x.get("subcategory"),x.get("suburb")] if t))}</span><br>{e(x.get("description") or "")}</li>' for x in L)+'</ul>'
            if any(x.get('source')=='website' for x in L): listed+='<p class="meta">Some listings are written by us from the business&#8217;s own website. Is one of them yours? <a href="'+p+'claim-your-business/">Claim it</a> to update your details.</p>'
        else:
            listed='<h2>Listed now</h2><p>No listings yet. Check back soon, or see what else is on near you in <a href="'+p+'vic/">places by area</a> and <a href="'+p+'events/">What&#8217;s on</a>.</p>'
        top=(f'<section class="claimed" aria-label="List your business"><h2>Add your business to the {e(g["title"].lower())} directory</h2><p>{e(g.get("biz",""))}</p>'
          f'<div class="btns"><a class="plan-btn" href="{p}list-your-venue/{slug}/">List your business free</a></div></section>') if L else (f'<section class="claimed" aria-label="Be the first listed"><h2>Run one? Be the first listed</h2><p>{e(g.get("biz") or ("New listings in "+g["who"]+" show at the top of this page, and on your suburb page. Listing is free."))}</p>'
          f'<div class="btns"><a class="plan-btn" href="{p}list-your-venue/{slug}/">Be the first listed</a></div></section>')
        main=(f'<main><div class="prose" style="max-width:none"><h1>{e(h1)}</h1><p class="lede">{e(g["intro"])}</p>'
          +(listed+top if L else top)+
          f'<h2>What to look for</h2><ul>'+''.join(f'<li>{e(x)}</li>' for x in g['look'])+'</ul>'
          f'<h2>When to book</h2><p>{e(g["timing"])}</p>'
          +('' if L else listed)
          +'<h2>Questions parents ask</h2><dl class="faq">'+''.join(f'<dt>{e(q)}</dt><dd>{e(a)}</dd>' for q,a in F)+'</dl>'
          +f'<p class="meta"><a href="{p}business-directory/">See the full business directory</a> · <a href="{p}list-your-venue/{slug}/">List your business in {e(g["who"])}</a></p></div>')
        os.makedirs(f'{R}/{url}',exist_ok=True)
        open(f'{R}/{url}index.html','w').write(head(g.get('seo',f"{g['title']} Directory Victoria: What to Look For and How to List | Family Day Out"),desc,BASE+url,ld,depth)+crumbs(crumbs_i,depth)+main+foot(depth))
    # add-a-listing pages: link to the new directory page
    for slug,g in [(k,v) for k,v in G.items() if k in ONLY]:
        f=f'{R}/list-your-venue/{slug}/index.html'; s=open(f).read()
        if f'business-directory/{slug}/' not in s:
            s=s.replace('<h2>Other industries</h2>',f'<p>See the <a href="../../business-directory/{slug}/">{e(g["title"].lower())} directory</a>.</p><h2>Other industries</h2>',1); open(f,'w').write(s)
    # hub: add the 4 to the category grid
    f=f'{R}/business-directory/index.html'; s=open(f).read()
    s=re.sub(r'<!--kdo-newind-->.*?<!--/kdo-newind-->','',s,flags=re.S)
    add='<!--kdo-newind-->'+''.join(f'<li><a href="../business-directory/{sl}/">{e(g["title"])}</a><br><span class="meta">{(str(COUNTS[sl])+" listed") if COUNTS.get(sl) else "Be the first listed"}</span><br>{e(g["intro"])}</li>' for sl,g in G.items())+'<!--/kdo-newind-->'
    i=s.find('</ul>',s.find('<ul class="indgrid">')); s=s[:i]+add+s[i:]; open(f,'w').write(s)
    print('ok',list(G))
run()
