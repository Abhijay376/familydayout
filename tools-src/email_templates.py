import json
def wrap(title,lines,btn,link,after=''):
    p=''.join(f'<p style="margin:0 0 14px">{l}</p>' for l in lines)
    return f'''<div style="background:#f3f6fb;padding:24px 12px;font-family:Arial,Helvetica,sans-serif;color:#1c2a44">
<div style="max-width:520px;margin:0 auto;background:#ffffff;border-radius:14px;overflow:hidden;border:1px solid #e3e8f0">
<div style="background:#1c2a44;padding:16px 22px"><span style="background:#ffc83d;color:#1c2a44;font-weight:bold;padding:3px 8px;border-radius:6px">FDO</span> <span style="color:#ffffff;font-weight:bold;font-size:17px">Family Day Out</span></div>
<div style="padding:22px;font-size:15px;line-height:1.5">
<h2 style="margin:0 0 14px;font-size:20px">{title}</h2>
{p}
<p style="margin:20px 0"><a href="{link}" style="background:#1c2a44;color:#ffffff;text-decoration:none;padding:12px 20px;border-radius:10px;font-weight:bold;display:inline-block">{btn}</a></p>
{after}<p style="margin:0 0 14px;color:#5b6577;font-size:13px">If the button doesn't work, copy this link into your browser:<br><a href="{link}" style="color:#1c2a44;word-break:break-all">{link}</a></p>
<p style="margin:0;color:#5b6577;font-size:13px">Questions? Just reply to this email or write to hello@familydayout.com.au.</p>
</div></div>
<p style="text-align:center;color:#8a93a3;font-size:12px;margin:14px 0 0">Family Day Out · Things to do with kids in Victoria · familydayout.com.au</p></div>'''
L=lambda t:'{{ .SiteURL }}?token_hash={{ .TokenHash }}&type='+t
T={
'confirm-sign-up':('Confirm your email for Family Day Out',wrap('Welcome to Family Day Out',['Thanks for creating your free business account. Please confirm your email address so you can add your listing, photos and suburbs.','If you didn\'t sign up, you can ignore this email.'],'Confirm my email',L('email'))),
'invite-user':('You\'re invited to Family Day Out',wrap('You\'ve been invited',['You\'ve been invited to manage a business listing on Family Day Out. Click the button to accept and set up your account.'],'Accept the invite',L('invite'))),
'magic-link-or-otp':('Your Family Day Out sign-in link',wrap('Sign in to your dashboard',['Click the button to sign in to your Family Day Out business dashboard. The link works once and expires soon.','Your sign-in code is <b>{{ .Token }}</b>.','If you didn\'t ask for this, you can ignore this email.'],'Sign in',L('email'))),
'change-email-address':('Confirm your new email for Family Day Out',wrap('Confirm your new email',['You asked to change the email on your Family Day Out account from {{ .Email }} to {{ .NewEmail }}. Click the button to confirm.','If you didn\'t ask for this, please reply to this email and let us know.'],'Confirm new email',L('email_change'))),
'reset-password':('Reset your Family Day Out password',wrap('Reset your password',['We got a request to reset the password for your Family Day Out business account. Click the button to choose a new password. The link expires soon.','If you didn\'t ask for this, you can ignore this email. Your password won\'t change.'],'Choose a new password',L('recovery'))),
}
json.dump(T,open('/tmp/tpl.json','w'))
print(len(json.dumps(T)))
