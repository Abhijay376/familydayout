# Hand-checked "Top picks" for high-traffic suburb landing pages (vic/<suburb>/).
# Facts come from official sites (councils, Parks Victoria, Zoos Victoria, libraries), written in our own words,
# with a source link on every card. Competitor pages are used only to see which places matter.
# Data: tools/toppicks.json  ->  {suburb_slug: {title, desc, h1, h2, intro, picks:[{name,url,where,why,chips[],src,srcname}]}}
import json, re, html, sys
R = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/fdo-repo'
D = json.load(open('/home/claude/tools/toppicks.json'))
e = lambda x: html.escape(x, quote=False)
CSS = ('<style id="kdo-picks-css">.picks{list-style:none;padding:0;margin:16px 0;display:grid;gap:12px}.pick{background:var(--surface);'
       'border:1px solid var(--line);border-radius:16px;padding:14px 16px}.pick h3{margin:0 0 2px;font-size:1.1rem}.pick .n{display:inline-block;'
       'min-width:1.6em;height:1.6em;line-height:1.6em;text-align:center;border-radius:50%;background:#14324a;color:#fff;font-size:.85rem;margin-right:4px}'
       '.pick .chips{display:flex;flex-wrap:wrap;gap:6px;padding:0;margin:8px 0 0;list-style:none}.pick .chip{font-size:.85rem}</style>')
for slug, d in D.items():
    f = f'{R}/vic/{slug}/index.html'
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'<section class="toppicks".*?</section>', '', s, flags=re.S)
    s = re.sub(r'<script type="application/ld\+json" id="kdo-picks">.*?</script>', '', s, flags=re.S)
    cards = ''.join(
        f'<li class="pick"><h3><span class="n">{i+1}</span> <a href="{p["url"]}">{e(p["name"])}</a></h3><p class="meta">{e(p["where"])}</p>'
        f'<p>{e(p["why"])}</p><ul class="chips">' + ''.join(f'<li class="chip">{e(c)}</li>' for c in p['chips']) +
        f'</ul><p class="meta">Source: <a href="{p["src"]}" rel="nofollow noopener" target="_blank">{e(p["srcname"])}</a></p></li>'
        for i, p in enumerate(d['picks']))
    sec = (f'<section class="toppicks" aria-label="Top picks"><h2>{e(d["h2"])}</h2><p>{e(d["intro"])} '
           f'Facts checked on each official site in {d.get("checked","December 2026")}.</p><ol class="picks">{cards}</ol></section>')
    s = s.replace('<!--/kdo-infographic-->', '<!--/kdo-infographic-->' + sec, 1)
    if 'id="kdo-picks-css"' not in s:
        s = s.replace('</head>', CSS + '</head>', 1)
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": d['h2'], "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": p['name'],
         "url": "https://www.familydayout.com.au/vic/" + re.sub(r'^(\.\./)+', '', p['url'])} for i, p in enumerate(d['picks'])]}
    s = s.replace('</head>', '<script type="application/ld+json" id="kdo-picks">' + json.dumps(ld) + '</script></head>', 1)
    s = re.sub(r'<title>.*?</title>', '<title>' + e(d['title']) + '</title>', s, count=1)
    s = re.sub(r'(<meta name="description" content=")[^"]*"', lambda m: m.group(1) + html.escape(d['desc'], quote=True) + '"', s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*"', lambda m: m.group(1) + html.escape(d['title'], quote=True) + '"', s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*"', lambda m: m.group(1) + html.escape(d['desc'], quote=True) + '"', s, count=1)
    s = re.sub(r'<h1>[^<]*</h1>', '<h1>' + e(d['h1']) + '</h1>', s, count=1)
    open(f, 'w', encoding='utf-8').write(s)
    print(slug, len(d['picks']), len(d['title']), len(d['desc']))
