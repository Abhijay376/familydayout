import os,re,json,glob,html
R='/home/claude/fdo-repo'
out=[]
for p in glob.glob(R+'/vic/*/*/index.html'):
    s=open(p,encoding='utf-8').read(6000) if False else open(p,encoding='utf-8').read()
    m=re.search(r'<p class="meta">([^<]+?) in <a href="[^"]*">([^<]+)</a>',s)
    if not m: continue
    h=re.search(r'<h1>(.*?)</h1>',s)
    name=html.unescape(re.sub('<[^>]+>','',h.group(1))) if h else ''
    sub=html.unescape(m.group(2))
    if name.endswith(', '+sub): name=name[:-len(sub)-2]
    cr=re.findall(r'<span><a href="[./]*(vic/[^"]+)">([^<]+)</a></span>',s[:s.find('<main')])
    council=next((c for c in cr if c[0].endswith('-council/')),('',''))
    out.append(dict(type=html.unescape(m.group(1)),name=name,suburb=sub,url=os.path.relpath(os.path.dirname(p),R)+'/',council=html.unescape(council[1]),council_url=council[0]))
for p in glob.glob(R+'/blog/*/index.html'):
    s=open(p,encoding='utf-8').read()
    if 'The park at a glance' not in s: continue
    cr=re.findall(r'<span><a href="[./]*([^"]+)">([^<]+)</a></span>',s[s.find('class="crumbs"'):s.find('</nav>',s.find('class="crumbs"'))])
    last=re.search(r'<span>([^<]+)</span></nav>',s)
    reg=cr[-1] if cr else ('','')
    out.append(dict(type='Holiday park',name=html.unescape(last.group(1)) if last else '',suburb=html.unescape(reg[1]),url=os.path.relpath(os.path.dirname(p),R)+'/',council=html.unescape(reg[1]),council_url=reg[0]))
json.dump(out,open('/home/claude/biz_places.json','w'))
from collections import Counter
print(len(out),Counter(o['type'] for o in out).most_common(15))
print([o for o in out if o['type']=='Indoor play'][:3])
