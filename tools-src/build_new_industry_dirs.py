# Directory pages for industries with no listings yet: a real parent guide + "be the first listed".
# Claimed listings get added on top by add_claimed.py (it inserts before <h2>Listed now</h2>).
import os,json,html,re
import importlib.util
R='/home/claude/fdo-repo'; BASE='https://www.familydayout.com.au/'
spec=importlib.util.spec_from_file_location('b','/home/claude/tools/build_biz_directory.py')
e=lambda x:html.escape(x,quote=False)
G={
"sailing-water-sports":dict(title="Sailing and water sports",who="sailing and water sports",
 intro="Kids' sailing programs, sailing schools, kayak and paddleboard hire and other water sports for families across Victoria. A great outdoor activity for the summer holidays.",
 look=["Instructors with a current Australian Sailing or Paddle Australia qualification, first aid and a Victorian Working with Children Check","Boats, sails and lifejackets supplied, and lifejackets worn the whole time on the water","Clear ages and levels, from first-timers to kids who already sail","Half-day sessions for younger kids, and a certificate at the end","A plan for bad weather, such as shore activities instead","Change rooms and showers at the club, and where parents can watch"],
 timing="Summer school holiday programs (late December to January) fill fast. Book in November or early December. Many clubs also run weekend and term programs from spring.",
 faq=[("What age can kids start sailing?","Many clubs run beginner programs for kids from about 7 to 12, and separate programs for teens from about 12 to 17."),
      ("Does my child need to be a strong swimmer?","Being comfortable in the water helps, but kids wear a lifejacket the whole time they are on the water, and instructors stay close by in a safety boat."),
      ("What if the weather is bad?","Sailing usually goes ahead in light rain and fresh breezes. If it's too windy or there's lightning, most programs switch to shore activities until it's safe."),
      ("What should kids bring?","A hat, sunscreen, water bottle, snack, towel, spare clothes and shoes that can get wet. A spray jacket or wetsuit helps on cooler days.")]),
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
    ONLY=['sailing-water-sports']
    for slug,g in [(k,v) for k,v in G.items() if k in ONLY]:
        depth=2;p='../../';url=f'business-directory/{slug}/'
        h1=f"{g['title']} directory, Victoria"
        desc=f"{g['title']} in Victoria for families: what to look for, when to book and parents' questions. Run one? Be the first listed, free."
        F=g['faq']+[(f"How do I list my business here?",f"Click \"Be the first listed\" and create your free account, then add your listing. We check it and email you when it's live. Listing is free.")]
        crumbs_i=[("Business directory","business-directory/"),(g['title'],None)]
        ld=[{"@context":"https://schema.org","@type":"CollectionPage","name":h1,"url":BASE+url,"description":desc},faqld(F),bc(crumbs_i)]
        main=(f'<main><div class="prose" style="max-width:none"><h1>{e(h1)}</h1><p class="lede">{e(g["intro"])} We are adding the first listings now.</p>'
          f'<section class="claimed" aria-label="Be the first listed"><h2>Run one? Be the first listed</h2><p>New listings in {e(g["who"])} show at the top of this page, and on your suburb page. Listing is free.</p>'
          f'<div class="btns"><a class="plan-btn" href="{p}list-your-venue/{slug}/">Be the first listed</a></div></section>'
          f'<h2>What to look for</h2><ul>'+''.join(f'<li>{e(x)}</li>' for x in g['look'])+'</ul>'
          f'<h2>When to book</h2><p>{e(g["timing"])}</p>'
          '<h2>Listed now</h2><p>No listings yet. Check back soon, or see what else is on near you in <a href="'+p+'vic/">places by area</a> and <a href="'+p+'events/">What&#8217;s on</a>.</p>'
          +'<h2>Questions parents ask</h2><dl class="faq">'+''.join(f'<dt>{e(q)}</dt><dd>{e(a)}</dd>' for q,a in F)+'</dl>'
          +f'<p class="meta"><a href="{p}business-directory/">See the full business directory</a> · <a href="{p}list-your-venue/{slug}/">List your business in {e(g["who"])}</a></p></div>')
        os.makedirs(f'{R}/{url}',exist_ok=True)
        open(f'{R}/{url}index.html','w').write(head(f"{g['title']} Directory Victoria: What to Look For and How to List | Family Day Out",desc,BASE+url,ld,depth)+crumbs(crumbs_i,depth)+main+foot(depth))
    # add-a-listing pages: link to the new directory page
    for slug,g in [(k,v) for k,v in G.items() if k in ONLY]:
        f=f'{R}/list-your-venue/{slug}/index.html'; s=open(f).read()
        if f'business-directory/{slug}/' not in s:
            s=s.replace('<h2>Other industries</h2>',f'<p>See the <a href="../../business-directory/{slug}/">{e(g["title"].lower())} directory</a>.</p><h2>Other industries</h2>',1); open(f,'w').write(s)
    # hub: add the 4 to the category grid
    f=f'{R}/business-directory/index.html'; s=open(f).read()
    s=re.sub(r'<!--kdo-newind-->.*?<!--/kdo-newind-->','',s,flags=re.S)
    add='<!--kdo-newind-->'+''.join(f'<li><a href="../business-directory/{sl}/">{e(g["title"])}</a><br><span class="meta">Be the first listed</span><br>{e(g["intro"])}</li>' for sl,g in G.items())+'<!--/kdo-newind-->'
    i=s.find('</ul>',s.find('<ul class="indgrid">')); s=s[:i]+add+s[i:]; open(f,'w').write(s)
    print('ok',list(G))
run()
