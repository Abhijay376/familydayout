# Point business owners to the self-service dashboard: create account -> add listing -> Upgrade (payment links to the listing).
import re,glob
R='/home/claude/fdo-repo'
def edit(f,pairs):
    s=open(f).read();t=s
    for a,b in pairs:
        if a in t: t=t.replace(a,b)
    if t!=s: open(f,'w').write(t); return 1
    return 0
n=0
OLD_PAY="After you add or claim your listing, the thanks page shows a Pay button for the plan you picked."
NEW_PAY="Create a free account in your business dashboard, add your listing, then click Upgrade. Your Sponsored spots switch on as soon as the payment goes through."
L='https://buy.stripe.com/'
n+=edit(R+'/list-your-venue/index.html',[
 ('<a class="plan-btn" href="../register-your-business/">Get started free</a><a class="ghost" href="../claim-your-business/">Claim a listing that\'s already here</a>',
  '<a class="plan-btn" href="../dashboard/">Create your free account</a><a class="ghost" href="../claim-your-business/">Claim a listing that\'s already here</a><a class="ghost" href="../dashboard/">Business login</a>'),
 ('<th scope="row">Already listed? Subscribe now</th><td><a href="../register-your-business/">Start free</a></td><td><a href="https://buy.stripe.com/00w8wQaeL8Lb7tweKCejK02" rel="nofollow noopener">Monthly</a> · <a href="https://buy.stripe.com/9B6cN63Qn6D3cNQ0TMejK03" rel="nofollow noopener">Yearly</a></td><td><a href="https://buy.stripe.com/6oU5kE9aH3qR1588meejK00" rel="nofollow noopener">Monthly</a> · <a href="https://buy.stripe.com/6oUbJ2dqXd1r8xAgSKejK01" rel="nofollow noopener">Yearly</a></td>',
  '<th scope="row">Get started</th><td><a href="../dashboard/">Start free</a></td><td><a href="../dashboard/">Upgrade in your dashboard</a></td><td><a href="../dashboard/">Upgrade in your dashboard</a></td>'),
 ('Secure payments by Stripe. Already paying?','Secure payments by Stripe. <a href="../dashboard/">Log in to your business dashboard</a> to edit your listing, photos and suburbs. Already paying?'),
 (OLD_PAY,NEW_PAY)])
for f in glob.glob(R+'/list-your-venue/*/index.html'):
    s=open(f).read()
    t=re.sub(r'href="\.\./\.\./register-your-business/\?type=[^"]*">Add my listing free<','href="../../dashboard/">Create your free account<',s)
    if t!=s: open(f,'w').write(t); n+=1
# thanks page: next step is the dashboard, so the payment is tied to the listing
f=R+'/thanks/index.html'; s=open(f).read()
box=('<!--kdo-pay--><div id="t-pay" hidden class="claimed"><h2>Next: switch on your <span id="t-plan"></span> plan</h2>'
 '<ol><li>Open your business dashboard and create a free account with the same email.</li><li>Add or check your listing, and pick your sponsored suburbs.</li><li>Click <b>Upgrade</b> and pay monthly or yearly by card.</li></ol>'
 '<p>Your Sponsored spots switch on as soon as the payment goes through. Cancel any time.</p>'
 '<div class="btns"><a class="plan-btn" href="../dashboard/">Open my dashboard</a></div><p class="meta">Secure payment by Stripe.</p></div>'
 '<script>(function(){var d;try{d=JSON.parse(sessionStorage.getItem("fdoPlan")||"null")}catch(e){}if(!d||!/^(local|regional)$/.test(d.plan))return;'
 'document.getElementById("t-plan").textContent=d.plan.charAt(0).toUpperCase()+d.plan.slice(1);document.getElementById("t-pay").hidden=false})();</script><!--/kdo-pay-->')
t=re.sub(r'<!--kdo-pay-->.*?<!--/kdo-pay-->',lambda m:box,s,count=1,flags=re.S)
if t!=s: open(f,'w').write(t); n+=1
print('files',n)
