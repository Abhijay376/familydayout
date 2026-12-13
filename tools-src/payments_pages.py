# Terms, privacy, contact pages + Stripe payment flow (re-runnable).
import re,json,html
R='/home/claude/fdo-repo'
LINKS={"local":{"month":"https://buy.stripe.com/00w8wQaeL8Lb7tweKCejK02","year":"https://buy.stripe.com/9B6cN63Qn6D3cNQ0TMejK03"},
       "regional":{"month":"https://buy.stripe.com/6oU5kE9aH3qR1588meejK00","year":"https://buy.stripe.com/6oUbJ2dqXd1r8xAgSKejK01"}}
PORTAL="https://billing.stripe.com/p/login/6oU5kE9aH3qR1588meejK00"
EMAIL="hello@familydayout.com.au"
UPD="13 December 2026"
def setmain(path,title,desc,body,faq=None):
    f=f'{R}/{path}/index.html';s=open(f,encoding='utf-8').read()
    s=re.sub(r'<main>.*?</main>',f'<main><div class="prose">{body}</div></main>',s,count=1,flags=re.S)
    s=re.sub(r'<title>.*?</title>',f'<title>{html.escape(title,quote=False)}</title>',s,count=1)
    s=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{html.escape(desc)}">',s,count=1)
    s=re.sub(r'<script type="application/ld\+json" id="kdo-faq">.*?</script>','',s,flags=re.S)
    if faq:
        ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
        s=s.replace('</head>','<script type="application/ld+json" id="kdo-faq">'+json.dumps(ld,ensure_ascii=False)+'</script></head>',1)
    open(f,'w',encoding='utf-8').write(s)
mail=f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
# ---------- CONTACT
cf=[("How do I contact Family Day Out?",f"Email {EMAIL}. We reply within two business days."),
    ("How do I change or cancel my paid listing?","Use the Manage my subscription link on this page. Sign in with the email you paid with to update your card, download invoices or cancel."),
    ("How do I fix wrong details on a place page?","Click Report a problem on that page, or email us with the page link and what needs changing."),
    ("Can I phone you?","We handle everything by email so there is a written record and nothing gets missed.")]
contact=(f'<h1>Contact us</h1><p class="lede">The best way to reach us is by email: {mail}. We reply within two business days.</p>'
 '<h2>Parents</h2><ul><li>Spotted something wrong on a place page? Click <b>Report a problem</b> on that page, or email us the page link.</li><li>Know a great place we are missing? Email us its name and suburb.</li></ul>'
 '<h2>Businesses</h2><ul><li><a href="../register-your-business/">Add your business free</a> or <a href="../claim-your-business/">claim a listing that&#8217;s already here</a>.</li>'
 '<li>See the plans on <a href="../list-your-venue/">List your business</a>.</li>'
 f'<li><b>Already paying?</b> <a href="{PORTAL}" rel="nofollow noopener" target="_blank">Manage my subscription</a>: update your card, download invoices or cancel. Sign in with the email you paid with.</li>'
 f'<li>Questions about a charge? Email {mail} with your business name.</li></ul>'
 '<h2>Questions</h2><dl class="faq">'+''.join(f'<dt>{html.escape(q,quote=False)}</dt><dd>{html.escape(a,quote=False)}</dd>' for q,a in cf)+'</dl>'
 '<p class="meta">See also our <a href="../terms/">terms</a> and <a href="../privacy/">privacy policy</a>.</p>')
setmain('contact','Contact Family Day Out | Email hello@familydayout.com.au','Contact Family Day Out by email at hello@familydayout.com.au. Report a problem, suggest a place, list your business or manage your paid listing.',contact,cf)
# ---------- TERMS
terms=(f'<h1>Terms of use</h1><p class="meta">Last updated {UPD}</p>'
 '<p class="lede">These terms cover using familydayout.com.au ("Family Day Out", "we", "us") and listing a business with us. By using the site or listing a business, you agree to them. Please read them, they are short.</p>'
 '<h2>1. Using the site</h2><ul><li>We collect information about places from official and public sources and from businesses. Hours, prices and facilities can change, so <b>always check with the venue before you go</b>.</li>'
 '<li>Plan your day with care. Kids should be supervised, and you are responsible for deciding if a place suits your family.</li>'
 '<li>Do not copy large parts of the site, scrape it or use it to send spam.</li></ul>'
 '<h2>2. Business listings</h2><ul><li>Any business that families can visit, or that runs kids&#8217; activities in Victoria, can list. Basic listings are free.</li>'
 '<li>You must be the owner or allowed to act for the business. We check claims by email and may ask for more proof.</li>'
 '<li>You confirm that what you send us is true and that you have the right to share any photos and text. You let us show, edit and format that content on Family Day Out.</li>'
 '<li>We write listing pages in our own words, often using details from your website. You can ask us to correct anything at any time.</li>'
 '<li>We can refuse, change or remove a listing that is wrong, misleading, unsafe or not suitable for families.</li></ul>'
 '<h2>3. Paid plans</h2><ul><li>Our paid plans are <b>Local</b> ($9 a month or $90 a year) and <b>Regional</b> ($19 a month or $190 a year), in Australian dollars. We are not registered for GST, so no GST is charged.</li>'
 '<li>You pay in advance by card through Stripe, our payment provider. Your plan <b>renews automatically</b> each month or year until you cancel.</li>'
 '<li>Paid features (more photos, hours, prices, booking link and Sponsored spots in the suburbs you choose) switch on automatically as soon as your payment goes through. The Verified badge is added after our team checks your business, usually within two business days.</li>'
 f'<li><b>Cancel any time</b> through <a href="{PORTAL}" rel="nofollow noopener" target="_blank">Manage my subscription</a> or by emailing us. Paid features stay on until the end of the period you have paid for, then your listing moves to Free and stays live.</li>'
 '<li>If a payment fails, Stripe will try again. If it still fails, your listing moves to Free until payment is made.</li>'
 '<li>We do not give refunds for part of a month or year, except where the law requires it.</li>'
 '<li>If we change our prices, we will email you at least 30 days before your next payment.</li>'
 '<li>Sponsored spots are always labelled <b>Sponsored</b>. Paying never changes how we describe or rate a place, and we never sell reviews.</li></ul>'
 '<h2>4. Sponsored articles and local listing services</h2><ul><li>Sponsored articles are clearly labelled as paid, written to be useful for parents, and links in them are marked as sponsored. We can turn down any topic.</li>'
 '<li>If your package includes local listing services, we add your business details to other online directories. Those sites are run by others, so we cannot promise they will accept, keep or rank your listing, and we never promise search rankings.</li></ul>'
 '<h2>5. Links to other sites</h2><p>We link to venue websites, booking pages and other sites. We are not responsible for their content, prices or bookings.</p>'
 '<h2>6. Your rights under Australian law</h2><p>Nothing in these terms takes away your rights under the Australian Consumer Law. Apart from those rights, and to the extent the law allows, we are not liable for loss caused by relying on information on the site or by a venue or business listed on it, and our liability for a paid plan is limited to the amount you paid us in the last 12 months.</p>'
 '<h2>7. Changes</h2><p>We may update these terms. The date at the top shows the latest version. If a change affects your paid plan, we will email you.</p>'
 f'<h2>8. Contact</h2><p>Questions about these terms: {mail}. These terms are governed by the laws of Victoria, Australia.</p>'
 '<p class="meta">See also our <a href="../privacy/">privacy policy</a>.</p>')
setmain('terms','Terms of Use and Paid Listing Terms | Family Day Out','Terms for using Family Day Out and for business listings: free and paid plans, automatic renewal, cancelling, refunds, sponsored content and your rights.',terms)
# ---------- PRIVACY
priv=(f'<h1>Privacy policy</h1><p class="meta">Last updated {UPD}</p>'
 '<p class="lede">This policy explains what personal information Family Day Out ("we") collects, why, and how we look after it. We follow the Australian Privacy Principles.</p>'
 '<h2>What we collect</h2><ul>'
 '<li><b>Visits to the site.</b> We use Google Analytics 4 to count visits and see which pages are useful. It sets cookies and records things like the pages you view, your approximate location, device and browser. It does not give us your name or contact details. You can block it with your browser settings or the <a href="https://tools.google.com/dlpage/gaoptout" rel="nofollow noopener" target="_blank">Google Analytics opt-out add-on</a>.</li>'
 '<li><b>The day planner.</b> Your kids&#8217; ages, saved ideas and reviews stay in your own browser. They are not sent to us.</li>'
 '<li><b>Business forms.</b> When you add or claim a listing we keep what you send: business name, contact name, role, email, phone, website, suburbs and notes.</li>'
 '<li><b>Payments.</b> Paid plans are handled by Stripe. Stripe collects your card details; we never see or store your full card number. We receive your name, business name, email, phone, plan and payment status.</li>'
 '<li><b>Emails.</b> If you email us, we keep the email and our reply.</li></ul>'
 '<h2>Why we use it</h2><ul><li>To build and update your listing and check that you act for the business.</li><li>To run your paid plan: switch features on and off, send receipts and contact you about your account.</li><li>To answer questions, fix mistakes and improve the site.</li></ul>'
 '<p><b>We do not sell your information</b> and we do not send marketing emails unless you ask for them.</p>'
 '<h2>Who we share it with</h2><p>Only the services we need to run the site: Stripe (payments), Cloudflare (website security and email), GitHub (website hosting), Google (analytics and our email) and our web host. Some of these store data outside Australia, including in the United States. We share information with others only if the law requires it.</p>'
 '<h2>What appears on the site</h2><p>Listing pages show business details only (business name, business address, website and the information you choose to publish). We do not publish your personal email or phone unless you ask us to.</p>'
 '<h2>How long we keep it</h2><p>We keep listing and payment records while your listing is active and for up to 7 years after, as tax law requires. Claim checks that are not completed are deleted after 90 days.</p>'
 f'<h2>Your choices</h2><p>You can ask to see, correct or delete your information by emailing {mail}. We reply within 30 days. If you are not happy with how we handled a privacy issue, you can contact the <a href="https://www.oaic.gov.au/" rel="nofollow noopener" target="_blank">Office of the Australian Information Commissioner</a>.</p>'
 '<p class="meta">See also our <a href="../terms/">terms of use</a>.</p>')
setmain('privacy','Privacy Policy | Family Day Out','How Family Day Out collects, uses and protects personal information: analytics, business forms, Stripe payments, who we share with and your choices.',priv)
# ---------- THANKS: pay buttons after choosing a paid plan
f=f'{R}/thanks/index.html';s=open(f,encoding='utf-8').read()
s=re.sub(r'<!--kdo-pay-->.*?<!--/kdo-pay-->','',s,flags=re.S)
pay=('<!--kdo-pay--><div id="t-pay" hidden class="claimed"><h2>Pay for your <span id="t-plan"></span> plan</h2>'
 '<p>Pay now and we&#8217;ll switch on your paid features within two business days. Cancel any time.</p>'
 '<div class="btns"><a class="plan-btn" id="t-pm" href="#">Pay monthly (<span id="t-mp"></span>)</a><a class="ghost" id="t-py" href="#">Pay yearly (<span id="t-yp"></span>, 2 months free)</a></div>'
 '<p class="meta">Secure payment by Stripe. You can pay later from the email we send you.</p></div>'
 '<script>(function(){var L='+json.dumps(LINKS)+',P={local:["$9/month","$90/year"],regional:["$19/month","$190/year"]},d;'
 'try{d=JSON.parse(sessionStorage.getItem("fdoPlan")||"null")}catch(e){}if(!d||!L[d.plan])return;'
 'var ref=("fdo-"+(d.code||d.biz||"listing")).toLowerCase().replace(/[^a-z0-9_-]+/g,"-").slice(0,190);'
 'function u(x){return x+"?client_reference_id="+encodeURIComponent(ref)+(d.email?"&prefilled_email="+encodeURIComponent(d.email):"")}'
 'document.getElementById("t-pm").href=u(L[d.plan].month);document.getElementById("t-py").href=u(L[d.plan].year);'
 'document.getElementById("t-plan").textContent=d.plan.charAt(0).toUpperCase()+d.plan.slice(1);document.getElementById("t-mp").textContent=P[d.plan][0];document.getElementById("t-yp").textContent=P[d.plan][1];'
 'document.getElementById("t-pay").hidden=false})();</script><!--/kdo-pay-->')
s=s.replace('<div id="t-plain">',pay+'<div id="t-plain">',1)
open(f,'w',encoding='utf-8').write(s)
# ---------- FORMS: remember plan for the thanks page
for p in ['register-your-business','claim-your-business']:
    f=f'{R}/{p}/index.html';s=open(f,encoding='utf-8').read()
    s=re.sub(r'<script id="kdo-planmem">.*?</script>','',s,flags=re.S)
    js=('<script id="kdo-planmem">(function(){var f=document.querySelector("form.bizform");if(!f)return;f.addEventListener("submit",function(){try{'
        'var p=(f.querySelector("input[name=plan]:checked")||{}).value||"free";'
        'sessionStorage.setItem("fdoPlan",JSON.stringify({plan:p,biz:(f.business||{}).value||"",email:(f.email||{}).value||""}))}catch(e){}})})();</script>')
    s=s.replace('</body>',js+'</body>',1); open(f,'w',encoding='utf-8').write(s)
# ---------- LIST-YOUR-VENUE: subscribe row + manage link
f=f'{R}/list-your-venue/index.html';s=open(f,encoding='utf-8').read()
s=re.sub(r'<!--kdo-pay-->.*?<!--/kdo-pay-->','',s,flags=re.S)
row=('<!--kdo-pay--><tr class="pr"><th scope="row">Already listed? Subscribe now</th><td><a href="../register-your-business/">Start free</a></td>'
 f'<td><a href="{LINKS["local"]["month"]}" rel="nofollow noopener">Monthly</a> · <a href="{LINKS["local"]["year"]}" rel="nofollow noopener">Yearly</a></td>'
 f'<td><a href="{LINKS["regional"]["month"]}" rel="nofollow noopener">Monthly</a> · <a href="{LINKS["regional"]["year"]}" rel="nofollow noopener">Yearly</a></td></tr><!--/kdo-pay-->')
i=s.find('</tbody>',s.find('<h2>Compare the plans</h2>'));s=s[:i]+row+s[i:]
note=(f'<!--kdo-pay--><p class="meta">Secure payments by Stripe. Already paying? <a href="{PORTAL}" rel="nofollow noopener" target="_blank">Manage my subscription</a> to update your card, get invoices or cancel. '
      'See our <a href="../terms/">terms</a>.</p><!--/kdo-pay-->')
j=s.find('</div>',s.find('</table>',s.find('<h2>Compare the plans</h2>')))+6; s=s[:j]+note+s[j:]
s=s.replace("Start free. Local and Regional are paid monthly by card ($9 or $19 a month), or yearly ($90 or $190, 2 months free). Payments are handled securely by Stripe.",
            "Start free. Local and Regional are paid by card through Stripe, monthly ($9 or $19) or yearly ($90 or $190, 2 months free). After you add or claim your listing, the thanks page shows a Pay button for the plan you picked.")
open(f,'w',encoding='utf-8').write(s)
print('done')
f=f'{R}/list-your-venue/index.html';s=open(f,encoding='utf-8').read()
s=re.sub(r'(How do I pay\?</h3><p>)[^<]*',r'\1Start free. Local and Regional are paid by card through Stripe, monthly ($9 or $19) or yearly ($90 or $190, 2 months free). After you add or claim your listing, the thanks page shows a Pay button for the plan you picked. There&#x27;s no lock-in contract.',s,count=1)
open(f,'w',encoding='utf-8').write(s)
