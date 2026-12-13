# Header + footer "Business login" link to /dashboard/ on every page that has the site header/footer.
import os,re
R='/home/claude/fdo-repo'
H=re.compile(r'<li><a href="([^"]*)list-your-venue/">For businesses</a></li>')
F=re.compile(r'<li><a href="([^"]*)list-your-venue/">List your business</a></li>')
n=0
for root,dirs,files in os.walk(R):
    if '.git' in root: dirs[:]=[];continue
    for fn in files:
        if not fn.endswith('.html'): continue
        f=os.path.join(root,fn); s=open(f,encoding='utf-8').read()
        if 'kdo-login' in s: continue
        t=H.sub(lambda m:m.group(0)+f'<li><a class="kdo-login" href="{m.group(1)}dashboard/">Business login</a></li>',s,count=1)
        t=F.sub(lambda m:m.group(0)+f'<li><a class="kdo-login" href="{m.group(1)}dashboard/">Business login or register</a></li>',t,count=1)
        if t!=s: open(f,'w',encoding='utf-8').write(t); n+=1
print('files',n)
