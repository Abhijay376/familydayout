"""Mamma Knows gap pages, built on the site's own event page shell. Facts from official pages only."""
import re,os,json,html,shutil
R='/home/claude/fdo-repo'; os.chdir(R); B='https://www.familydayout.com.au/'
D='2026-12-23'
shell=open('events/brickvention-2027-lego-expo/index.html',encoding='utf-8').read()
e=html.escape
def V(sub,slug,name,typ,img,title,desc,lede,facts,paras,faq,src,pos=None,addr=None,pc=None,**k):
    return dict(path=f'vic/{sub}/{slug}',sub=sub,name=name,typ=typ,img=img,title=title,desc=desc,lede=lede,facts=facts,paras=paras,faq=faq,src=src,pos=pos,addr=addr,pc=pc,**k)
KN=(-37.86878,145.24124)
P=[
V('wantirna-south','diggerland-westfield-knox','Diggerland Knox','EntertainmentBusiness','indoor_play','Diggerland Knox: New Construction Play Centre at Westfield Knox','Diggerland Knox opens at Westfield Knox on 27 December 2026. Sand digging, bricks and ride-on machines for ages 6 months to 7 years, with hours and prices.',
 'Diggerland brings its digging-themed play centre to Westfield Knox, with the grand opening listed for 27 December 2026. It suits kids from 6 months to 7 years.',
 [('Opens','27 December 2026'),('Hours','Mon–Thu 9am–6pm, Fri–Sun 9am–7pm'),('Ages','6 months to 7 years'),('Cost','From $15.50 (6–12 months), from $30.50 (1–7 years)'),('Where','Westfield Knox, Wantirna South')],
 [('What kids can do','Diggerland is built around sand, bricks and machines: digging, building walls, ride-on vehicles and remote control toys. There is a cafe for a break.'),('Before you go','Opening weeks fall in the school holidays, so expect crowds. Prices above are the starting prices on the Diggerland site, so check the Knox price when you book. Pack or buy grip socks.')],
 [('Is Diggerland Knox open yet?','The official site lists the grand opening as 27 December 2026.'),('Is there another Diggerland?','Yes, the first one is in Braeside.')],'https://diggerlandplaycentre.com.au/',KN,'Westfield Knox, 425 Burwood Highway','3152'),
V('braeside','diggerland-playcentre-braeside','Diggerland Braeside','EntertainmentBusiness','indoor_play','Diggerland Braeside: Indoor Sandpit and Digger Play, Ages 0 to 7','Diggerland in Braeside has a 50-tonne indoor sandpit, building bricks and ride-on machines for ages 6 months to 7 years. Hours, prices and address.',
 'Diggerland Braeside is an indoor play centre for kids who love diggers, sand and building. It is made for ages 6 months to 7 years.',
 [('Hours','Mon–Fri 9am–4pm, Sat–Sun 9am–5pm'),('Ages','6 months to 7 years'),('Cost','From $15.50 (6–12 months), from $30.50 (1–7 years)'),('Where','Unit 2, 200–208 Boundary Road, Braeside')],
 [('What kids can do','The big draw is about 50 tonnes of indoor sand, with a separate sand area for little ones. There are also building bricks, a rotating crane, a hand-crank train and ride-on machines.'),('Before you go','Older kids may outgrow it, as it is aimed at 7 and under. There is a second Diggerland at Westfield Knox, opening 27 December 2026.')],
 [('Is there a baby area?','Yes, there is a separate sand area for little ones. Babies under 6 months are free with a paying sibling.')],'https://diggerlandplaycentre.com.au/',None,'Unit 2, 200-208 Boundary Road','3195'),
V('wantirna-south','battlekart-knox','BattleKart Knox','EntertainmentBusiness','indoor_play','BattleKart Knox: Real Karts, Video Game Track at Westfield Knox','BattleKart Knox puts electric karts on a projected video game track at Westfield Knox. Height limit 145cm, mini karts from age 2, prices and address.',
 'BattleKart Knox is a new karting venue at Westfield Knox. You drive a real electric kart while the track and game are projected onto the floor.',
 [('Height','Over 145cm to drive'),('Little kids','Family mini karts from age 2, $25'),('Cost','$45 for one session, less for two or more'),('Session','10 minutes, 2 to 12 players'),('Where','Westfield Knox, Melbourne Street, Wantirna South')],
 [('Who it suits','The 145cm height rule matters more than age, so it is best for tweens and teens. Measure the kids before you book.'),('Before you go','BattleKart lists the Knox venue and takes bookings online, but its page did not show opening hours when we checked. Look at the booking calendar before you drive there.')],
 [('What is the height limit?','Drivers need to be over 145cm. There is no minimum age.'),('Can younger kids join in?','The Knox price list includes family mini karts for ages 2 and up.')],'https://www.battlekart.com/en/melbourne-knox',KN,'Westfield Knox, Melbourne Street','3152'),
V('west-footscray','battlekart-melbourne','BattleKart West Footscray','EntertainmentBusiness','indoor_play','BattleKart West Footscray: Height Limit and Tips for Families','BattleKart in West Footscray mixes electric go-karts with a projected video game track. Drivers need to be 1.45m tall. Address, trains and family tips.',
 'BattleKart in West Footscray is indoor electric karting with a twist: the track is a giant projected video game.',
 [('Height','At least 1.45m to drive'),('Players','2 to 12 per session'),('Where','50 McArthur Street, West Footscray'),('Train','West Footscray station, about 8 minutes on foot')],
 [('Who it suits','Kids need to reach the pedals, so the height rule is strict. It is a good pick for older primary kids who are tall enough, tweens and teens.'),('Before you go','Book ahead in school holidays and check current hours and prices on the BattleKart site. A second Melbourne venue is at Westfield Knox.')],
 [('Is there a minimum age?','No, only a minimum height of 1.45m.')],'https://www.battlekart.com/en/melbourne/',None,'50 McArthur Street','3012'),
V('braeside','rainbow-town-braeside','Rainbow Town Braeside','EntertainmentBusiness','indoor_play','Rainbow Town Braeside: Big Slides and Adventure Play, Open Now','Rainbow Town Braeside soft-opened on 4 December 2026 with adventure play, big slides, a BBQ buffet and badminton courts. Hours and address.',
 'Rainbow Town has opened a second venue in Braeside. The soft opening started on 4 December 2026.',
 [('Adventure play','9am–9pm'),('BBQ buffet','Lunch 12–3pm, dinner 5.30–9pm'),('Courts','Badminton and pickleball, daily 7am–11pm'),('Where','414–426 Lower Dandenong Road, Braeside')],
 [('What kids can do','The adventure area is the kids side of the venue, with big slides. The buffet and the courts are booked separately, so you can mix play with a meal.'),('Before you go','It is still in its soft opening, so check the available dates and entry rules on the ticket page.')],
 [('Is this the same as Rainbow Town Glen Waverley?','It is the same business with a second address. The Glen Waverley centre has different hours.')],'https://www.rainbowtownplay.com/webpage/locations/braeside/',None,'414-426 Lower Dandenong Road','3195'),
V('ringwood','varsity-ringwood','Varsity Ringwood','EntertainmentBusiness','indoor_play','Varsity Ringwood with Kids: Bowling, Arcade and Burgers','Varsity Ringwood is a new sports bar with tenpin bowling, a big arcade and a kids menu on Maroondah Highway. Hours, address and family tips.',
 'Varsity Ringwood opened in November 2026. It is a sports bar, but the bowling lanes, arcade and kids food make it work for a family meal out.',
 [('Hours','Sun–Thu 11am–late, Fri–Sat 11am–1am'),('Do','Tenpin bowling and arcade games'),('Where','93–97 Maroondah Highway, Ringwood'),('Phone','03 8672 8016')],
 [('Who it suits','Best for school-age kids who like arcade games and bowling. It is a licensed venue with big screens, so go at lunch or early in the evening if your kids do not like noise.'),('Before you go','Book a bowling lane if you have a set time in mind. Holiday hours can differ.')],
 [('Can kids go to Varsity?','Yes, families are welcome and kids need to be with an adult. It is a licensed bar, so check the rules for evenings.')],'https://www.varsity.com.au/locations/ringwood',None,'93-97 Maroondah Highway','3134'),
V('bayswater','hoopla-bayswater','Hoopla Bayswater','EntertainmentBusiness','indoor_play','Hoopla Bayswater: Opening Date and What to Expect','Hoopla Bayswater is a new family play and dining venue reported to open on 16 January 2027. What to expect, plus the two Hoopla venues open now.',
 'Hoopla is adding a third Victorian venue, in Bayswater. It is not open yet: news reports give 16 January 2027 as the opening day, and Hoopla says "opening soon".',
 [('Status','Not open yet'),('Reported opening','16 January 2027'),('Open now','South Morang and Pakenham')],
 [('What to expect','The other Hoopla venues pair a large indoor playground with bowling, arcade games and a restaurant, and parents get in free. Reports say Bayswater will be about 2,500 square metres.'),('Before you go','Check the Hoopla site for the final date and address.')],
 [('Is Hoopla Bayswater open?','Not yet. The reported date is 16 January 2027.')],'https://visithoopla.com.au/faqs/',None,None,'3153'),
V('south-morang','hoopla-south-morang','Hoopla South Morang','EntertainmentBusiness','indoor_play','Hoopla South Morang: Playground, Bowling and Dinner in One','Hoopla South Morang has a huge indoor playground, bowling, arcade games and a restaurant. Parents enter free. Hours, sock rules and address.',
 'Hoopla South Morang puts a big indoor playground, bowling, an arcade and a restaurant under one roof.',
 [('Hours','Mon–Thu 9am–5pm, Fri–Sat 9am–10pm, Sun 9am–6pm'),('Parents','Free entry to the play areas'),('Socks','Hoopla grip socks needed for kids'),('Where','330 McDonalds Road, South Morang')],
 [('Who it suits','Friday and Saturday late closing makes this one of the few play centres that works for dinner. Bowling is paid for separately, even for parents.'),('Before you go','Buy the grip socks once and bring them back next time. Book online on weekends and in the holidays.')],
 [('Do parents pay?','No, parents and carers get free entry to the play areas. Everyone who bowls needs a paid game.')],'https://visithoopla.com.au/faqs/',None,'330 McDonalds Road','3752'),
V('pakenham','hoopla-pakenham','Hoopla Pakenham','EntertainmentBusiness','indoor_play','Hoopla Pakenham: Indoor Play and Bowling in the South East','Hoopla Pakenham is an indoor playground with bowling, arcade games and a restaurant at 10 Meadow Parade. Hours, socks and what parents pay.',
 'Hoopla Pakenham is the second Hoopla venue, with indoor play, bowling and food for the whole family.',
 [('Hours','Mon–Thu 9am–5pm, Fri–Sat 9am–10pm, Sun 9am–6pm'),('Parents','Free entry to the play areas'),('Socks','Hoopla grip socks needed for kids'),('Where','10 Meadow Parade, Pakenham')],
 [('Who it suits','A handy wet-weather stop for families in Pakenham, Officer and Beaconsfield, with something for toddlers and older kids.'),('Before you go','Grip socks can be bought there and used again. Bowling needs its own ticket.')],
 [('What time does it close?','9am to 5pm Monday to Thursday, 10pm on Friday and Saturday, and 6pm on Sunday.')],'https://visithoopla.com.au/activity/playground-world/',None,'10 Meadow Parade','3810'),
V('altona-north','landing-playcentre-altona-north','Landing Playcentre Altona North','EntertainmentBusiness','indoor_play','Landing Playcentre Altona North: Prices, Hours and Ages','Landing Playcentre in Altona North has unlimited indoor play for kids up to 14. Weekday and weekend prices, opening hours and address.',
 'Landing Playcentre in Altona North is an indoor play centre with no time limit, so one entry covers the day.',
 [('Hours','Mon–Fri 9am–4.30pm, Sat–Sun 9am–5pm'),('Ages 1–2','$14.95 weekdays, $16.95 weekends and holidays'),('Ages 3+','$16.95 weekdays, $18.95 weekends and holidays'),('Adults','$4, includes a drink voucher'),('Where','1 Gilbert Drive, Altona North')],
 [('Good for mixed ages','The equipment takes kids up to 14, which is older than most play centres. Babies under 12 months are free.'),('Before you go','Entry is single use, so you cannot leave and come back.')],
 [('Is there a time limit?','No, play is unlimited for the day, but there is no re-entry.')],'https://altona.landingon.com.au/',None,'1 Gilbert Drive','3025'),
V('ravenhall','landing-playcentre-ravenhall','Landing Playcentre Ravenhall','EntertainmentBusiness','indoor_play','Landing Playcentre Ravenhall: All-Day Indoor Play up to Age 11','Landing Playcentre Ravenhall has separate play zones by age and no time limit, for kids up to 11. Address, phone and entry rules.',
 'Landing Playcentre Ravenhall is an indoor play centre with separate zones by age and unlimited play for kids up to 11.',
 [('Hours','Mon–Fri 9am–4.30pm, Sat–Sun 9am–5pm'),('Ages','Up to 11 years'),('Where','12 Nexus Street, Ravenhall'),('Phone','03 9390 7565')],
 [('Why parents like zones','Separate age areas keep toddlers away from the bigger kids, with seating close to each one.'),('Before you go','There is no re-entry once you leave. Check the price page, as weekends and holidays cost more.')],
 [('What is the age limit?','Kids up to 11. The Altona North centre takes kids up to 14.')],'https://ravenhall.landingon.com.au/entry-prices/',None,'12 Nexus Street','3023'),
V('berwick','piccolini-berwick','Piccolini Play Cafe','CafeOrCoffeeShop','family_food','Piccolini Play Cafe, Berwick: Coffee with Indoor Play','Piccolini is a new play cafe in Berwick for young kids, in soft opening since December 2026. Address and what to check before you visit.',
 'Piccolini is a small play cafe and party space in Berwick. It planned a soft opening for 9 December 2026, with the official opening in January.',
 [('Status','New, soft opening December 2026'),('Best for','Babies, toddlers and early primary'),('Where','28 Mirrabook Court, Berwick')],
 [('What it is','It pairs coffee and fresh food with an indoor play area, so it suits a catch-up with little ones. There is also space for parties.'),('Before you go','Hours and session times are still settling. Check with the cafe before you visit.')],
 [('Is Piccolini a play centre?','It is a cafe with a play area, so it is smaller than a full play centre.')],None,None,'28 Mirrabook Court','3806'),
V('spotswood','grazeland-melbourne','Grazeland','FoodEstablishment','family_food','Grazeland Spotswood with Kids: Hours, Entry and Getting There','Grazeland in Spotswood has about 50 food stalls next to Scienceworks. Weekend hours, $4 entry from age 12, dogs on leads and trains.',
 'Grazeland is a weekend food park beside Scienceworks in Spotswood. Fussy eaters do well here, with about 50 stalls to pick from.',
 [('Hours','Fri 5–10pm, Sat noon–10pm, Sun noon–9pm'),('Cost','$4 entry from age 12, food extra'),('Dogs','Friendly dogs welcome on a short lead'),('Where','20 Booker Street, Spotswood')],
 [('Make a day of it','Do Scienceworks first, then walk next door for an early dinner. Much of the site is under cover, so light rain is fine.'),('Before you go','It is a licensed venue, so under-18s need an adult. Spotswood station is within walking distance.')],
 [('Do kids pay to get in?','Entry has been $4 for ages 12 and over. Check the Grazeland site for the current price.')],'https://www.hobsonsbay.vic.gov.au/visit/Experience/Things-to-do/Grazeland-Melbourne',None,'20 Booker Street','3015'),
V('laverton','melbourne-aces-melbourne-ballpark','Melbourne Aces at Melbourne Ballpark','StadiumOrArena','suburb','Melbourne Aces Baseball with Kids: Summer Games in Laverton','See the Melbourne Aces play baseball at Melbourne Ballpark in Laverton this summer. The New Zealand series runs 26 to 28 December 2026.',
 'The Melbourne Aces play summer baseball at Melbourne Ballpark in Laverton. The next home series is against New Zealand from 26 to 28 December 2026.',
 [('Next series','26–28 December 2026 v New Zealand'),('After that','A New Year series against the Globetrotters'),('Where','Melbourne Ballpark, Merton Street, Laverton')],
 [('Why it works for kids','The ballpark is small, so you sit close to the play, and there is room to move around between innings.'),('Before you go','Check the Aces schedule for start times and theme nights. Bring hats and a jumper, as evenings by the bay cool down.')],
 [('When do the Aces play next?','The Australia–New Zealand Shield is on 26 to 28 December 2026.')],'https://melbourneaces.com.au/aces-schedule/',None,'Merton Street','3028'),
V('lara','coridale-estate-playground','Coridale Playground','Playground','playground','Coridale Playground, Lara: Hill Slides, Courts and Climbing','The Coridale estate playground in Lara was designed with slides, climbing, a ball court and skate elements in a 1.3-hectare park.',
 'Coridale is a new estate in the west of Lara, and its main park was planned as a big play stop for all ages.',
 [('Size','1.3-hectare park'),('Cost','Free'),('Where','Coridale estate, Lara')],
 [('What was planned','The developer\'s plans list a play tower, double and tube slides, a climbing net, a fire pole, a gyro swing, a basketball and netball court and skate elements.'),('Before you go','We are working from the developer\'s plans and have not visited. We do not yet know about toilets or fencing, so tell us if you have been.')],
 [('Is there a court?','Yes, a basketball and netball court was part of the plans.')],'https://villawoodproperties.com.au/news/giant-park-a-central-hub-for-coridale',None,None,'3212'),
V('dunnstown','pick-your-own-sunflowers-dunnstown','Pick Your Own Sunflowers, Dunnstown','TouristAttraction','zoo_farm_wildlife','Pick Your Own Sunflowers Dunnstown: 2027 Season','Pick your own sunflowers near Ballarat. The Dunnstown farm has not named its 2027 dates yet. Past prices, season and what to bring.',
 'This farm between Yendon and Dunnstown, near Ballarat, opens its sunflower field for a few weeks each summer. The 2027 dates are not out yet.',
 [('2027 dates','Not announced'),('Usual season','Around February to March'),('Past price','About $10 entry, under 5s free'),('Where','Navigators–Dunnstown Road, Dunnstown')],
 [('What to bring','Scissors, a bucket for your stems, hats and shoes that can handle a paddock. Past guides say there are no toilets at the field.'),('Before you go','Flowers depend on the weather, so wait for the farm to confirm dates before you plan the drive.')],
 [('When does it open in 2027?','The farm has not announced dates. It usually opens in late summer.')],'https://www.pickyourownsunflowers.com/',None,'Navigators-Dunnstown Road',None),
]
def E_(path,name,when,start,end,where,sub,free,img,title,desc,lede,facts,paras,faq,src,pos,crumb=('Events','events/')):
    return dict(path=path,name=name,when=when,start=start,end=end,where=where,sub=sub,free=free,img=img,title=title,desc=desc,lede=lede,facts=facts,paras=paras,faq=faq,src=src,pos=pos,crumb=crumb,event=1,pc=None,addr=None)
N=("New Year's Eve fireworks",'vic/new-years-eve-fireworks/')
P+=[
E_('events/hot-wheels-stunt-show-melbourne-2027','Hot Wheels Stunt Show Melbourne','Sat 1 May 2027','2027-05-01','2027-05-01','Rod Laver Arena','Melbourne',False,'suburb','Hot Wheels Stunt Show Melbourne 2027: Times and Tickets','Hot Wheels Stunt Show is at Rod Laver Arena on Saturday 1 May 2027 at 11.30am and 6.30pm. Tickets from $45 and tips for families.',
 'Real cars take on giant Hot Wheels style ramps and a full loop at Rod Laver Arena for one day in May.',
 [('When','Sat 1 May 2027, 11.30am and 6.30pm'),('Where','Rod Laver Arena, Melbourne'),('Cost','From $45')],
 [('Which session','The 11.30am show is the easier one with young kids. The 6.30pm show will run past many bedtimes.'),('Before you go','Arena car shows are loud, so pack earmuffs. Buy from the official seller, as resale sites are charging far more.')],
 [('How much are tickets?','The City of Melbourne listing says from $45.')],'https://whatson.melbourne.vic.gov.au/things-to-do/hot-wheels-stunt-show',None),
E_('events/qvm-summer-night-market-2027','Summer Night Market at Queen Victoria Market','Wednesdays, 6 Jan to 24 Feb 2027','2027-01-06','2027-02-24','Queen Victoria Market','Melbourne',True,'family_food','Summer Night Market 2027 at Queen Vic Market: Family Guide','The Queen Victoria Market Summer Night Market runs Wednesdays, 6 January to 24 February 2027, 5pm to 10pm. Free entry, rides and street food.',
 'The Wednesday night market is back at Queen Vic Market with carnival rides, street food and live entertainment. Entry is free.',
 [('When','Wednesdays, 6 Jan–24 Feb 2027, 5–10pm'),('Where','Queen Victoria Market, Melbourne'),('Cost','Free entry, food and rides extra'),('Ages','All ages')],
 [('Best time with kids','Get there at 5pm, before the after-work crowd. It is much easier with a pram in the first hour.'),('Getting there','Flagstaff and Melbourne Central stations are each about 5 minutes on foot. Trams 19, 57 and 59 stop on Elizabeth Street. Some of the market is under cover.')],
 [('Do we need to book?','No, entry is free with no booking.')],'https://qvm.com.au/whats-on/the-summer-night-market/',(-37.80633,144.95708)),
E_('events/adventure-park-christmas-festival-of-lights-2026','Adventure Park Christmas Festival of Lights','Until Thu 24 Dec 2026','2026-11-21','2026-12-24','Adventure Park','Wallington',False,'christmas_lights','Adventure Park Christmas Lights 2026: Last Nights near Geelong','Adventure Park Christmas Festival of Lights in Wallington finishes on 24 December 2026. Light trail, Santa and nine rides, 6pm to 10pm.',
 'This big light trail near Geelong wraps up on Christmas Eve, so there are only a couple of nights left.',
 [('When','Last nights 23 and 24 Dec 2026, 6–10pm'),('Where','1249 Bellarine Highway, Wallington'),('Cost','Ticketed'),('Included','Light trail and nine rides')],
 [('What is there','A 2.5km trail with 3.3 million lights, Santa and Mrs Claus, and rides after dark, including the new Drop Zone tower. The mini golf courses are lit up too.'),('Before you go','Final nights are the busiest. Buy tickets online first and wear comfy shoes for the trail.')],
 [('When does it end?','Thursday 24 December 2026.')],'https://adventurepark.com.au/christmas-lights/park-info/xmas-guide-map',None),
E_('vic/new-years-eve-fireworks/melbourne-cbd',"New Year's Eve in Melbourne CBD",'Thu 31 Dec 2026','2026-12-31','2027-01-01','Kings Domain, Docklands and Flagstaff Gardens','Melbourne',True,'suburb',"Melbourne CBD New Year's Eve 2026: 9.30pm Family Fireworks","Where to see Melbourne's 9.30pm family fireworks on New Year's Eve 2026. Three free, alcohol-free zones open 6pm to 1am in the city.",
 'Melbourne runs its early 9.30pm fireworks at three free Celebration Zones, so kids can see a proper show and still get home before midnight.',
 [('Family fireworks','9.30pm, at the Celebration Zones'),('Midnight','Fireworks and lasers across the city'),('Zones open','6pm–1am'),('Cost','Free, no booking'),('Alcohol','Not allowed in the zones')],
 [('Pick a zone','The 9.30pm show is only for the three zones: Kings Domain, Docklands and Flagstaff Gardens. Choose one of those with kids, as other city spots will only get the midnight show.'),('Getting there','Expect road closures. Take the train or tram and pick a meeting spot in case someone gets lost. Bring earmuffs and a rug.')],
 [('What time are the family fireworks?','9.30pm on Thursday 31 December 2026.'),('Are they free?','Yes, and you do not need to book.')],'https://whatson.melbourne.vic.gov.au/',(-37.82592,144.97439),N),
E_('vic/new-years-eve-fireworks/geelong',"New Year's Eve fireworks in Geelong",'Thu 31 Dec 2026','2026-12-31','2027-01-01','Geelong Waterfront','Geelong',True,'beach',"Geelong New Year's Eve Fireworks: 9.30pm Show for Kids","Geelong has two New Year's Eve fireworks shows over Corio Bay, listed for 9.30pm and midnight. The best places to watch with kids.",
 'Geelong sets off fireworks over Corio Bay twice, with an early show for families and another at midnight.',
 [('Family show','9.30pm'),('Second show','Midnight'),('Where','Corio Bay, Geelong Waterfront'),('Cost','Free')],
 [('Where to watch','Visit Geelong and The Bellarine lists Western Beach, Steampacket Gardens, Eastern Beach and Eastern Park. Eastern Beach has a playground and lawn for the wait.'),('Before you go','A waterfront hotel is advertising the early show for 9pm, not 9.30pm. Arrive early and check the council page on the day. Last year Eastern Beach Road was closed in the evening.')],
 [('Can you see it from Eastern Beach?','Yes, it is one of the listed viewing spots.')],'https://www.visitgeelongbellarine.com.au/blog/whats-on-new-years-eve-in-geelong-and-the-bellarine',(-38.14428,144.3637),N),
E_('vic/new-years-eve-fireworks/ballarat',"New Year's Eve fireworks in Ballarat",'Thu 31 Dec 2026','2026-12-31','2026-12-31','Lake Wendouree','Lake Wendouree',True,'park',"Ballarat New Year's Eve Fireworks 2026: Lake Wendouree Guide","Ballarat's New Year's Eve fireworks are at 9.30pm on 31 December 2026 over Lake Wendouree. Toilets, parking and the reserve date.",
 'Ballarat holds one early show over Lake Wendouree at 9.30pm, so nobody has to stay up until midnight.',
 [('When','9.30pm, Thu 31 December 2026'),('Reserve date','Fri 1 January 2027'),('Where','Anywhere on the Lake Wendouree foreshore'),('Cost','Free'),('Toilets','Four around the lake, open until 10pm')],
 [('Where to watch','The fireworks go up near the Olympic rings at the end of the rowing course. You can see them from the whole foreshore, so pick a quieter side of the lake.'),('Before you go','Parking is free but traffic is heavy, so come early. The show depends on the weather, and the council posts updates on the day. The lake is closed to boats from 9am.')],
 [('What if the weather is bad?','The reserve date is Friday 1 January 2027.'),('Is there a midnight show?','The council lists one show, at 9.30pm.')],'https://www.ballarat.vic.gov.au/city/events/new-years-eve-fireworks-spectacular',(-37.55029,143.82271),N),
E_('vic/new-years-eve-fireworks/bendigo',"New Year's Eve fireworks in Bendigo",'Thu 31 Dec 2026','2026-12-31','2027-01-01','Rosalind Park area','Bendigo',True,'park',"Bendigo New Year's Eve Fireworks 2026: 9.15pm Family Show","Bendigo has free New Year's Eve fireworks at about 9.15pm and midnight. Watch from the QEO. Cancelled if it is a Total Fire Ban day.",
 'Bendigo has two free shows on New Year\'s Eve, and the first at about 9.15pm is the one for kids.',
 [('Family show','About 9.15pm'),('Second show','Midnight'),('Watch from','Queen Elizabeth Oval (QEO)'),('Cost','Free'),('Not allowed','Alcohol and pets')],
 [('Where to watch','The council has named the QEO as the best viewing spot in past years. The fireworks go off low, near the Rosalind Park Poppet Head and the Municipal Baths, so being close helps.'),('Before you go','The shows are cancelled if 31 December is a Total Fire Ban day, so check the forecast. Last year the QEO car park was shut all day.')],
 [('Will it go ahead on a hot day?','Not if a Total Fire Ban is declared for 31 December.')],'https://www.visitbendigo.com.au/what-is-on/',(-36.75725,144.2786),N),
]
def build(p):
    up='../'*(p['path'].count('/')+1); url=B+p['path']+'/'
    t=shell
    t=re.sub(r'<title>.*?</title>',lambda m:f"<title>{e(p['title'],False)}</title>",t,flags=re.S)
    for a in ['name="description"','property="og:description"','name="twitter:description"']: t=re.sub(f'(<meta {a} content=")[^"]*',lambda m:m[1]+e(p['desc']),t)
    for a in ['property="og:title"','name="twitter:title"']: t=re.sub(f'(<meta {a} content=")[^"]*',lambda m:m[1]+e(p['title']),t)
    t=re.sub(r'(<link rel="canonical" href=")[^"]*',lambda m:m[1]+url,t); t=re.sub(r'(<meta property="og:url" content=")[^"]*',lambda m:m[1]+url,t)
    im=f"{B}photos/cat/{p['img']}.webp"
    t=re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*',lambda m:m[1]+im,t)
    subname=p['sub'] if p.get('event') else p['sub'].replace('-',' ').title()
    geo=f'<meta name="geo.region" content="AU-VIC"><meta name="geo.placename" content="{e(subname)}, Victoria">'
    if p['pos']: geo+=f'<meta name="geo.position" content="{p["pos"][0]};{p["pos"][1]}"><meta name="ICBM" content="{p["pos"][0]}, {p["pos"][1]}">'
    t=t.replace('<meta charset="utf-8">','<meta charset="utf-8">'+geo,1)
    addr={"@type":"PostalAddress","addressLocality":subname,"addressRegion":"VIC","addressCountry":"AU"}
    if p['addr']: addr["streetAddress"]=p['addr']
    if p['pc']: addr["postalCode"]=p['pc']
    if p.get('event'):
        crumbs=[p['crumb']]
        loc={"@type":"Place","name":p['where'],"address":addr}
        if p['pos']: loc["geo"]={"@type":"GeoCoordinates","latitude":p['pos'][0],"longitude":p['pos'][1]}
        main={"@context":"https://schema.org","@type":"Event","name":p['name'],"startDate":p['start'],"endDate":p['end'],"eventAttendanceMode":"https://schema.org/OfflineEventAttendanceMode","eventStatus":"https://schema.org/EventScheduled","location":loc,"description":p['desc'],"isAccessibleForFree":p['free'],"url":url}
    else:
        crumbs=[('Victoria','vic/')]
        if os.path.exists(f"vic/{p['sub']}/index.html"): crumbs.append((subname,f"vic/{p['sub']}/"))
        main={"@context":"https://schema.org","@type":p['typ'],"@id":url+"#place","name":p['name'],"url":url,"address":addr}
        if p['src']: main["sameAs"]=[p['src']]
        if p['pos']: main["geo"]={"@type":"GeoCoordinates","latitude":p['pos'][0],"longitude":p['pos'][1]}
    bl=[{"@type":"ListItem","position":i+1,"name":n,"item":B+u} for i,(n,u) in enumerate(crumbs)]+[{"@type":"ListItem","position":len(crumbs)+1,"name":p['name']}]
    ld=[{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":bl},main,{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p['faq']]}]
    t=re.sub(r'<script type="application/ld\+json">.*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>',t,flags=re.S)
    tiles=''.join(f'<div class="ig-tile"><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in p['facts'])
    n=e(p['name'],False); h1=n if p.get('event') or subname.lower() in p['name'].lower() else f'{n}, {subname}'
    end=f'<script>if(new Date()>new Date("{p["end"]}T23:59:59+11:00"))document.write(\'<p class="warn">This event has finished. See <a href="/events/">what is on now</a>.</p>\')</script>' if p.get('event') else ''
    links=' · '.join(f'<a href="/{u}">{e(a,False)}</a>' for a,u in crumbs)
    main_html=f'''<main><article class="prose"><h1>{h1}</h1>
<p class="lede">{e(p['lede'],False)}</p>
<figure class="catimg"><img src="/photos/cat/{p['img']}.webp" alt="Illustrative image, AI-generated. Not a photo of {e(p['name'])}." loading="lazy" width="1376" height="768"><figcaption>Illustrative image, AI-generated. Not a photo of this place.</figcaption></figure>
<section class="ig-card" aria-label="At a glance"><p class="ig-kicker">At a glance</p><p class="ig-name">{n}</p><dl class="ig-grid">{tiles}</dl></section>
{end}'''
    main_html+=''.join(f'<h2>{e(a,False)}</h2><p>{e(b,False)}</p>\n' for a,b in p['paras'])
    if p['src']: main_html+=f'<p><a class="btn" href="{p["src"]}" rel="nofollow noopener" target="_blank">Check official details</a></p>\n'
    main_html+='<h2>Questions parents ask</h2><dl class="faq">'+''.join(f'<dt>{e(q,False)}</dt><dd>{e(a,False)}</dd>' for q,a in p['faq'])+f'</dl>\n<p>More: {links}</p>\n<p class="meta">Checked online 23 December 2026. We have not visited. Details change, so check before you go. <a href="/how-we-check/">How we check</a> · <a href="/contact/">Report a mistake</a></p></article></main>'
    t=re.sub(r'<main>.*?</main>',lambda m:main_html,t,flags=re.S)
    cr=''.join(f'<span><a href="/{u}">{e(a,False)}</a></span>' for a,u in crumbs)+f'<span>{n}</span>'
    t=re.sub(r'(<nav class="crumbs"[^>]*>).*?</nav>',lambda m:m[1]+cr+'</nav>',t,flags=re.S)
    t=t.replace('../../',up) if up!='../../' else t
    os.makedirs(p['path'],exist_ok=True); open(p['path']+'/index.html','w',encoding='utf-8').write(t)
for d in ['vic/clyde-north/meridian-central-reserve-playground','vic/wallington/adventure-park-christmas-festival-of-lights','vic/laverton/melbourne-ballpark']:
    if os.path.isdir(d): shutil.rmtree(d)
for p in P: build(p)
# links in: suburb pages, NYE guide, events page
M='<!--kdo-gap-->'; ME='<!--/kdo-gap-->'
def link(f,h2,items):
    t=open(f,encoding='utf-8').read(); t=re.sub(M+'.*?'+ME,'',t,flags=re.S)
    b=M+f'<section class="prose"><h2>{h2}</h2><ul>'+''.join(f'<li><a href="/{x["path"]}/">{e(x["name"],False)}</a>: {e(x["lede"].split(". ")[0].rstrip("."),False)}.</li>' for x in items)+'</ul></section>'+ME
    assert '</main>' in t,f; t=t.replace('</main>',b+'</main>',1); open(f,'w',encoding='utf-8').write(t)
miss=[]
for s in sorted({p['sub'] for p in P if not p.get('event')}):
    f=f'vic/{s}/index.html'; it=[p for p in P if p['sub']==s and not p.get('event')]
    link(f,'New on our list',it) if os.path.exists(f) else miss.append(s)
ny=[p for p in P if p['path'].startswith('vic/new-years')]; ev=[p for p in P if p['path'].startswith('events/')]
link('vic/new-years-eve-fireworks/index.html','City guides',ny); link('events/index.html',"New Year's Eve and new events",ny+ev)
# NYE guide text
f='vic/new-years-eve-fireworks/index.html'; t=open(f,encoding='utf-8').read()
i=t.index('<p><strong>City of Melbourne.'); j=t.index('</p>',i)+4
t=t[:i]+'<p><strong>City of Melbourne. Confirmed for 2026.</strong> The <strong>9.30pm family fireworks</strong> are for the three free Celebration Zones: Kings Domain, Docklands and Flagstaff Gardens. They open 6pm to 1am, are <strong>alcohol-free</strong> and need no booking. The <strong>midnight show</strong> has fireworks and lasers across the city. See our <a href="/vic/new-years-eve-fireworks/melbourne-cbd/">Melbourne CBD guide</a>.</p>'+t[j:]
open(f,'w',encoding='utf-8').write(t)
# sitemaps
def sm(f,ps):
    t=open(f,encoding='utf-8').read()
    for p in ps:
        u=B+p['path']+'/'
        if f'<loc>{u}</loc>' not in t: t=t.replace('</urlset>',f'<url><loc>{u}</loc><lastmod>{D}</lastmod></url></urlset>')
    open(f,'w',encoding='utf-8').write(t)
sm('sitemap-events.xml',ev+ny); sm('sitemap-places.xml',[p for p in P if not p.get('event')])
# checks
bad=0
for p in P:
    t=open(p['path']+'/index.html',encoding='utf-8').read()
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>',t,re.S): json.loads(b)
    br=[u for u in re.findall(r'(?:href|src)="((?:\.\./|/)[^"#?]*)',t) if not u.startswith('//') and not (lambda q:os.path.isfile(q) or os.path.isfile(q+'/index.html'))(os.path.normpath(u.lstrip('/') if u[0]=='/' else os.path.join(p['path'],u)) or '.')]
    left=[w for w in ['rickvention','LEGO'] if w in t]
    if br or left: bad+=1
    print(p['path'],'broken:',br[:3],'leftover:',left)
print('pages',len(P),'bad',bad,'no suburb page:',miss)
