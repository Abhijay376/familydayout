import json
def q(s): return 'null' if s is None else "$q$"+s+"$q$"
def arr(a): return "array["+",".join(q(x) for x in a)+"]::text[]" if a else "'{}'::text[]"
def fq(f): return q(json.dumps([{"q":a,"a":b} for a,b in f]))+"::jsonb"
SQL=["""-- 005: richer listing pages (about, services, FAQs) + where details came from
alter table public.listings add column if not exists about text;
alter table public.listings add column if not exists services text[] not null default '{}';
alter table public.listings add column if not exists faqs jsonb not null default '[]'::jsonb;
alter table public.listings add column if not exists source text not null default 'owner' check (source in ('owner','website'));
create or replace view public.public_listings with (security_invoker = false) as
  select id, name, website, industry, subcategory, suburb, suburb_slug, description, hours, prices,
         booking_url, photos, verified, plan, sponsor_suburbs, claimed_page, updated_at,
         (plan in ('local','regional') and payment = 'active' and (paid_until is null or paid_until > now())) as sponsored,
         address, case when plan in ('local','regional') and payment = 'active' then phone end as phone,
         case when plan in ('local','regional') and payment = 'active' then email end as email,
         about, services, faqs, source
  from public.listings where status = 'live';
grant select on public.public_listings to anon, authenticated;
"""]
# --- enrich two approved listings (from their own websites, rewritten)
KS=dict(id='bd2b5e80-2934-4720-93a3-2750125e5dc2',
 description="Baby gate installation and home baby proofing across Melbourne, based in Mulgrave. KindredSafe fits hardware-mounted gates (including top-of-stairs and glass balustrade gates), anchors furniture and TVs, and offers a $99 in-home safety audit.",
 subcategory="Baby proofing and baby gates",
 about="KindredSafe is a Melbourne business that makes homes safer for babies and toddlers. They supply and fit baby gates that screw into the wall, including gates for the top of stairs and for glass balustrades, which are hard to do yourself. They also do whole-home baby proofing: anchoring furniture and TVs, fitting cupboard and drawer latches and covering power points. They can fit child car seats too. You can start with an in-home safety audit, where they walk through your home, point out the risks and plan what to fit. They are based in Mulgrave and come to homes across metropolitan Melbourne, Monday to Saturday by appointment. Their website says all installs are fully insured.",
 services=["Baby gate supply and installation (hardware-mounted)","Top-of-stairs gates","Gates for glass balustrades","Whole-home baby proofing","$99 in-home safety audit (taken off the cost of your fit-out)","Furniture and TV anchoring","Cupboard and drawer latches","Power point covers","Child car seat fitting"],
 faqs=[("What is the $99 safety audit?","They visit your home, check it for hazards for your baby or toddler and plan which gates and safety fittings you need. If you go ahead with the fit-out, the $99 comes off the cost."),
  ("Can they put a gate on a glass balustrade?","Yes. They supply and fit gates made for glass balustrades and for the top of stairs, which need special fittings."),
  ("Which areas do they cover?","Metropolitan Melbourne. They are based in Mulgrave in the south-east."),
  ("When can they come?","Monday to Saturday, by appointment."),
  ("Can they fit our child car seat?","Yes, child car seat fitting is one of their services."),
  ("Are they insured?","Their website says all their installs are fully insured.")],
 prices="Home safety audit $99 (comes off the cost of your fit-out). Other work is quoted after the audit.", hours="Monday to Saturday, by appointment")
UG=dict(id='6f243bb2-60b2-41ac-a855-a1b342ebfeec',
 description="A video game party trailer that comes to your home or venue. Up to 16 kids play at once in a climate-controlled gaming trailer, with a game coach running the party. Covers Melbourne, Geelong and Ballarat.",
 subcategory="Video game party trailer",
 about="Ultimate Games brings a mobile video game party to you. Their trailer is set up as a gaming theatre, with gaming chairs, HD screens, 8 Xbox and 2 Wii U consoles and current games, and it's enclosed and climate controlled, so the party goes ahead in any weather. Up to 16 kids can play at once, against each other or as a team. A game coach runs every party, helps younger kids learn the games and keeps it fun. When you book, they ask for the guests' ages so the games suit the age classifications, and send you a list of games to approve. They do kids' birthday parties, school incursions, vacation care visits and corporate and fundraising events. They're based near Pakenham and cover Melbourne, Geelong and Ballarat. You also get 16 free printable party invitations.",
 services=["Kids' birthday parties (video game trailer)","Teen parties","School incursions","Vacation care visits","Corporate and fundraising events","Free printable party invitations (16)"],
 faqs=[("How much does a party cost?","In Melbourne, a 1-hour party is $429 and a 2-hour party is $499 (prices on their website from 1 April 2026). Check their pricing page before you book."),
  ("Is there a travel fee?","Yes, if you're more than 30 km from Pakenham. It's charged per 10 km, and their website says the rate is higher for now because of fuel prices."),
  ("Are there cheaper days?","They offer 10% off 2-hour parties from Monday to Thursday within 30 km of Pakenham, but not in December, school holidays or on public holidays."),
  ("How many kids can play?","Up to 16 at once. You can invite more, but kids may need to take turns and there may be an extra charge."),
  ("What if it rains or it's hot?","The party runs in the trailer, which is enclosed and climate controlled, so the weather doesn't matter."),
  ("What if the kids don't know the games?","A game coach is there for the whole party to teach the games and help younger kids."),
  ("Are the games OK for my child's age?","They ask for the guests' ages when you book and pick games that suit the age classifications. They also send you the list of games to approve."),
  ("How do I book?","Call them or send an enquiry through their website. A 50% deposit secures the booking, then they send your party invitations."),
  ("How early do they arrive?","About 30 minutes before the party starts, to set up.")],
 prices="Melbourne: 1-hour party $429, 2-hour party $499 (from 1 April 2026). Travel fee beyond 30 km from Pakenham. 10% off 2-hour parties Monday to Thursday (conditions apply).", hours=None)
for L in (KS,UG):
    sets=[f"description={q(L['description'])}",f"subcategory={q(L['subcategory'])}",f"about={q(L['about'])}",f"services={arr(L['services'])}",f"faqs={fq(L['faqs'])}",f"prices={q(L['prices'])}"]
    if L.get('hours'): sets.append(f"hours={q(L['hours'])}")
    SQL.append(f"update public.listings set {', '.join(sets)} where id='{L['id']}';")
# --- sailing clubs and schools (names from sailingdirectory.com.au; details from each club's own website, rewritten)
TK="Tackers for ages 7 to 12"
def club(name,suburb,slug,web,addr,desc,about,services,faqs,prices=None,sub="Kids sailing program"):
    return dict(name=name,suburb=suburb,slug=slug,web=web,addr=addr,desc=desc,about=about,services=services,faqs=faqs,prices=prices,sub=sub)
GEN=[("Do kids need to be club members?","No. Tackers courses are open to kids who aren't members, and boats and lifejackets are supplied."),
     ("Does my child need to swim well?","They should be comfortable in the water. Everyone wears a lifejacket on the water and instructors watch from a safety boat.")]
C=[
club("Williamstown Sailing Club","Williamstown","williamstown","https://www.williamstownsailingclub.org.au","Cnr Stevedore Street and The Strand, Williamstown",
 "Kids learn to sail in small, very stable boats on Tackers courses in the school holidays, plus supervised Saturday morning sailing for kids through the season.",
 "Williamstown Sailing Club is an Australian Sailing Discover Sailing Centre on the Williamstown foreshore. Its Tackers courses run in the school holidays and are all about games, adventures and making friends while learning to sail. Kids start in pairs in small Ozi-Opti boats with built-in buoyancy, then move up to sailing on their own. On most Saturday mornings in the sailing season (October to April) there's also a Tackers Fleet, supervised sailing in club boats that non-members can try a few times. The club also runs learn-to-sail courses for teens and adults.",
 [TK+": Tackers 1, 2 and 3 in the school holidays","Saturday morning Tackers Fleet (supervised sailing in club boats)","Junior Fleet for kids with their own boats","Learn to sail for teens","Adult learn to sail"],
 GEN+[("What should kids bring?","A drink bottle, lunch and snacks, a hat, sunscreen and clothes that can get wet. Lifejackets are provided."),("When do courses run?","Tackers runs in the school holidays, mostly January. Check the club's calendar for dates.")]),
club("Altona Yacht Club","Seaholme","seaholme","https://www.altonayachtclub.org.au","10 Beach Street, Seaholme",
 "A family club on the Seaholme foreshore with Tackers for kids, Start Sailing for older kids and adults, and a junior squad. Boats and lifejackets are supplied for learn-to-sail courses.",
 "Altona Yacht Club is a friendly, family-focused club at Seaholme and an accredited Discover Sailing Centre. Kids can start with Tackers, run over several weekend mornings, then move on to the Junior Squad. Start Sailing suits teens and adults. Boats and lifejackets are supplied on the Tackers and Start Sailing courses, and the course fee includes some club membership so new sailors can keep going.",
 [TK+" (weekend programs)","Start Sailing for teens and adults","Junior Squad","Club racing"],
 GEN+[("What happens after Tackers?","Kids can join the Junior Squad, where they sail their own or a hired boat with coaching.")],
 prices="Start Sailing $410 (includes half a season of club membership). Check the club website for Tackers prices."),
club("Mordialloc Sailing Club","Aspendale","aspendale","https://www.mordiallocsc.com.au","12A Bowman Street, Aspendale",
 "An off-the-beach sailing club next to Mordialloc Creek with Tackers school holiday courses for kids, free Discover Sailing open days and learn-to-sail courses from age 13.",
 "Mordialloc Sailing Club is a family club on the foreshore beside Mordialloc Creek, sailing small boats off the beach since the 1940s. It runs Tackers for kids in the school holidays, Start Sailing for juniors aged 13 and up and adults, and windsurfing and stand-up paddleboard options. Its Discover Sailing open days let visitors try a free sail in a club dinghy.",
 [TK+" school holiday courses","Free Discover Sailing open days","Start Sailing (13 and up, and adults)","Learn to windsurf","Stand-up paddleboarding"],
 GEN+[("Can we try it first?","Yes. Look out for their free Discover Sailing days, when visitors can have a sail in a club dinghy.")]),
club("Royal Geelong Yacht Club","Geelong","geelong","https://rgyc.com.au","25 Eastern Beach Road, Geelong",
 "Learn to sail on Corio Bay. Tackers runs in the school holidays (4 days, 9am to 3pm) and after school in the season, with short Junior Sailing Experiences to try first.",
 "Royal Geelong Yacht Club runs its kids' Learn to Sail program from the Victorian Sailing Centre on Eastern Beach. Tackers has three levels for kids aged 7 to 12, as 4-day school holiday courses (9am to 3pm) and after-school sessions in the sailing season. Kids who aren't sure can book a short Junior Sailing Experience first. After Tackers, kids move on to Green Fleet, with weekly coached sailing on Saturday mornings. There are also courses for secondary students and adults.",
 [TK+" school holiday courses (4 days, 9am to 3pm)","After-school Tackers in the sailing season","Junior Sailing Experience (short try-out)","Green Fleet weekly junior sailing","Teen and adult learn to sail"],
 GEN+[("What should kids bring?","Clothes and shoes that can get wet, a change of clothes, a towel, a drink bottle, lunch and snacks, a hat and sunscreen.")],
 prices="School holiday Tackers $340 for 4 days (check the club website for current courses)."),
club("Frankston Yacht Club","Frankston","frankston","https://www.fyc.com.au","Long Island Drive, Frankston",
 "Learn2Sail courses for kids from 7 and the OutThere Sailing program for teens, on the Frankston foreshore. Change rooms with hot showers and a canteen on site.",
 "Frankston Yacht Club, founded in 1937, sits on the Frankston foreshore near Kananook Creek and runs family activities on the bay. Its Learn2Sail program is a recognised Discover Sailing Centre with qualified instructors, with junior courses for kids from 7 and OutThere Sailing for teens, which mixes sailing and windsurfing. The club has toilets, change rooms with hot showers and a canteen.",
 ["Learn2Sail for kids aged 7 and up (Tackers levels)","OutThere Sailing for teens (sailing and windsurfing)","Adult learn to sail","Club racing and regattas"],
 GEN+[("What should we bring?","Bathers or a rash top and board shorts, a wetsuit if you have one, and shoes that can get wet."),("Is there food and parking?","Yes. There's a canteen and parking in front of the clubhouse (check the parking signs).")]),
club("Sandringham Yacht Club","Sandringham","sandringham","https://syc.com.au",None,
 "A large bayside club with Tackers for kids aged 7 to 12 (no membership needed), Tackers Squad for kids ready to race, and OutThere Sailing for teens.",
 "Sandringham Yacht Club's Boating Academy is an accredited Discover Sailing Centre with sheltered harbour sailing on Port Phillip. Tackers has three levels for kids aged 7 to 12, about 15 hours each, with kids sailing in pairs at first. Kids who finish Tackers 3 can join Tackers Squad, an introduction to fun racing. There's also OutThere Sailing for teens, and courses for adults.",
 [TK+": three levels, about 15 hours each","Tackers Squad (fun racing after Tackers 3)","Junior Development Squad","OutThere Sailing for teens","Adult and powerboat courses"],
 GEN),
club("Royal Brighton Yacht Club","Brighton","brighton","https://rbyc.org.au",None,
 "Tackers holiday programs for kids aged 7 to 12 (4 to 5 days), plus Sunday morning term programs for young sailors. Boats and safety gear supplied.",
 "Royal Brighton Yacht Club runs one of the busiest junior sailing programs on Port Phillip from its Jock Sturrock Sailing Centre. Tackers holiday programs run over 4 to 5 days, about 15 hours per level. In school terms, Sunday morning programs (9am to 12pm) help kids build skills and move into club racing. Instructors hold Australian Sailing qualifications, first aid and Working with Children Checks.",
 [TK+" holiday programs","Junior Fun and Adventure (Sunday mornings in term)","Junior Skills and Drills","Junior Development Squad","Adult learn to sail"],
 GEN, prices="Term programs $420 per child (check the club website for current prices)."),
club("Royal Yacht Club of Victoria","Williamstown","williamstown","https://rycv.com.au",None,
 "Tackers junior sailing for primary school kids aged 7 to 12 at Williamstown, with all boats and lifejackets provided. Non-members welcome.",
 "The Royal Yacht Club of Victoria at Williamstown runs the Tackers program for primary school kids aged 7 to 12. Courses go from a first taste of sailing up to sailing faster and racing, in a safe, fun setting. All equipment is provided, and kids don't need to be club members.",
 ["Tackers Intro","Tackers 1, 2 and 3 (ages 7 to 12)","Adult training courses"], GEN),
club("Westernport Yacht Club","Balnarring Beach","balnarring-beach","https://www.revolutionise.com.au/westernportyacht","Balnarring Beach",
 "Victoria's longest-running Tackers club, at Balnarring Beach. Kids aged 7 to 12 do 20-hour courses in the summer holidays and get a cap and water bottle.",
 "Westernport Yacht Club at Balnarring Beach was the first Victorian club to run Tackers, and January 2027 is its 20th season. It's an Australian Sailing Discover Sailing Centre with accredited instructors. Each Tackers level runs for 20 hours, and every child gets a cap and water bottle. Older kids and adults can join other learn-to-sail and learn-to-race programs, and camping is available nearby.",
 [TK+": Tackers 1, 2 and 3 (20 hours each)","Start Sailing 1 and 2","Discover Sailing days in summer","Learn to race dinghy programs"],
 GEN, prices="Tackers 1 $300, Tackers 2 and 3 $350 each. $50 off for club members (check the club website for current prices)."),
club("Blairgowrie Yacht Squadron","Blairgowrie","blairgowrie","https://bys.asn.au","Blairgowrie",
 "Tackers for kids aged 7 to 12 on the Mornington Peninsula, then Junior and Youth Sail Training from November to February.",
 "Blairgowrie Yacht Squadron offers Tackers, a fun, games-based start to sailing for kids aged 7 to 12, with no experience or membership needed. Kids who love it can carry on to Junior and Youth Sail Training, with weekly sessions through the summer season (November to February), all coached by Australian Sailing qualified instructors.",
 [TK+" holiday courses","Junior and Youth Sail Training (November to February)","Club racing"],
 GEN, prices="Tackers $415 for non-members, $380 for junior members (includes Australian Sailing registration)."),
club("Royal Melbourne Yacht Squadron","St Kilda","st-kilda","https://www.rmys.com.au",None,
 "Tackers junior sailing from the sandy beach opposite the club, in St Kilda Harbour.",
 "Royal Melbourne Yacht Squadron runs the national Tackers program, endorsed by Australian Sailing. Kids launch their dinghies from the sandy beach opposite the club and sail in St Kilda Harbour. Many Tackers kids go on to become junior members.",
 [TK,"Junior membership and club sailing"], GEN),
club("McCrae Yacht Club","McCrae","mccrae","https://mccraeyc.com.au","McCrae",
 "Tackers in the January holidays for kids, plus Start Sailing and Better Sailing for older juniors, on the Mornington Peninsula.",
 "McCrae Yacht Club runs a learning and development program for juniors. Tackers runs in the January holidays in training optimist dinghies, in three parts. Older juniors can do Start Sailing and then Better Sailing, which runs over the season and gets them ready to race. Teens and adults who want to join the club can also learn to sail with volunteer instructors.",
 [TK+" (January holidays)","Start Sailing for juniors","Better Sailing (season program)","Teen and adult learn to sail"],
 GEN, prices="Start Sailing and Better Sailing $340 each, plus junior membership (check the club website)."),
club("Torquay Sailing Club","Torquay","torquay",None,"Fishermans Beach, Torquay",
 "A grassroots club at Fishermans Beach with summer courses for juniors aged about 8 to 15, in morning or afternoon groups, and junior Green Fleet sailing.",
 "Torquay Sailing Club sails from Fishermans Beach on the open ocean and calls itself a grassroots, welcoming club. In summer it runs a 5-day midweek course for junior sailors, mostly aged 8 to 15, with a morning (9am to 12pm) or afternoon (1pm to 4pm) group, led by local instructors. Junior Green Fleet sailing follows after the holidays.",
 ["Summer junior sailing course (5 days, mornings or afternoons)","Junior Green Fleet","Club sailing"],
 [("What ages is it for?","Mainly juniors aged about 8 to 15."),("When does it run?","In the summer holidays, usually January, with morning and afternoon groups. Check with the club for dates.")]),
club("Wyndham Yacht Club","Werribee South","werribee-south","http://www.wyndhamyc.org.au","50 Quay Boulevard, Wyndham Harbour, Werribee South",
 "A newer club at Wyndham Harbour that helps people in Melbourne's west try sailing on Port Phillip, from complete beginners up.",
 "Wyndham Yacht Club is based at Wyndham Harbour in Werribee South. It was set up to help people in Melbourne's west get into sailing on Port Phillip, and welcomes complete beginners as well as experienced sailors. Contact the club to ask about trying sailing and family membership.",
 ["Try sailing on Port Phillip","Social and club sailing","Membership for beginners and families"],
 [("Do I need sailing experience?","No. The club welcomes complete beginners."),("Where is it?","At Wyndham Harbour, 50 Quay Boulevard, Werribee South.")], sub="Sailing club"),
]
for c in C:
    SQL.append(f"""insert into public.listings (owner,name,website,industry,subcategory,suburb,suburb_slug,address,description,about,services,faqs,prices,status,needs_review,source,notified)
select id,{q(c['name'])},{q(c['web'])},'sailing-water-sports',{q(c['sub'])},{q(c['suburb'])},{q(c['slug'])},{q(c['addr'])},{q(c['desc'])},{q(c['about'])},{arr(c['services'])},{fq(c['faqs'])},{q(c['prices'])},'live',false,'website','{{"received":"skip","live":"skip"}}'::jsonb
from auth.users where email='abhijay.376@gmail.com' and not exists (select 1 from public.listings where name={q(c['name'])});""")
SQL.append("select name, suburb, status from public.listings where source='website' order by name;")
open('/home/claude/fdo-repo/supabase/005_rich_listings.sql','w').write('\n'.join(SQL))
print(len('\n'.join(SQL)), len(C))
