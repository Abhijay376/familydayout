# Google spam-policy fixes (Dec 2026). Safe to re-run after any rebuild.
# 1. Thin suburb topic pages -> noindex, follow + out of sitemap-needs.xml
#    Thin = the page's own At a glance box says 0 places within 5 km, or fewer than 3 places listed.
# 2. Duplicate playground pages (playground-at-X-playground when playground-at-X exists, and -2/-3 copies)
#    -> canonical to the main page + noindex, follow + out of sitemap-places.xml
# 3. Partner links (n-essentials, manualdrivinglessons) -> rel="nofollow noopener"
# 4. Footer social links -> drop rel="me" (they are not Family Day Out profiles)
import glob, os, re, sys
R = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/fdo-repo'
B = 'https://www.familydayout.com.au/'
CATS = set('school-holidays teens rainy-day toddlers cafes pools playgrounds dog-friendly free parks walks bike-trails'.split())
NOI = '<meta name="robots" content="noindex, follow">'

def add_noindex(s):
    if re.search(r'<meta name="robots" content="noindex', s):
        return s
    return s.replace('<link rel="canonical"', NOI + '\n<link rel="canonical"', 1)

thin_urls, dup_urls = set(), set()
# 1. thin topic pages
for f in glob.glob(f'{R}/vic/*/*/index.html'):
    p = f[len(R) + 1:].split('/')
    if p[2] not in CATS:
        continue
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<dt>Places listed</dt><dd>(\d+)', s)
    n = int(m.group(1)) if m else 0
    w = re.search(r'Within 5 km</dt><dd>(\d+)', s)
    w5 = int(w.group(1)) if w else 0
    if w5 == 0 or n < 3:
        s2 = add_noindex(s)
        if s2 != s:
            open(f, 'w', encoding='utf-8').write(s2)
        thin_urls.add(f'{B}vic/{p[1]}/{p[2]}/')

# 2. duplicate playground pages
for d in glob.glob(f'{R}/vic/*/'):
    sub = os.path.basename(d.rstrip('/'))
    names = set(os.path.basename(x.rstrip('/')) for x in glob.glob(d + '*/'))
    for n in names:
        main = None
        if n.startswith('playground-at-') and n.endswith('-playground') and n[:-len('-playground')] in names:
            main = n[:-len('-playground')]
        else:
            m = re.match(r'(playground.+)-(\d)$', n)
            if m and m.group(1) in names:
                main = m.group(1)
        if not main:
            continue
        f = f'{d}{n}/index.html'
        if not os.path.exists(f):
            continue
        s = open(f, encoding='utf-8').read()
        s2 = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{B}vic/{sub}/{main}/">', s, count=1)
        s2 = add_noindex(s2)
        if s2 != s:
            open(f, 'w', encoding='utf-8').write(s2)
        dup_urls.add(f'{B}vic/{sub}/{n}/')

def prune(sm, urls):
    f = f'{R}/{sm}'
    s = open(f, encoding='utf-8').read()
    s2 = re.sub(r'<url><loc>([^<]+)</loc>.*?</url>', lambda m: '' if m.group(1) in urls else m.group(0), s)
    open(f, 'w', encoding='utf-8').write(s2)
    return s.count('<loc>') - s2.count('<loc>')

print('thin', len(thin_urls), 'removed from sitemap', prune('sitemap-needs.xml', thin_urls))
print('dups', len(dup_urls), 'removed from sitemap', prune('sitemap-places.xml', dup_urls))

# 3 + 4. links
def fixlink(m):
    a = m.group(0)
    href = re.search(r'href="([^"]*)"', a)
    if not href:
        return a
    h = href.group(1)
    if 'n-essentials.com.au' in h or 'manualdrivinglessons.com.au' in h:
        if 'rel=' in a:
            a = re.sub(r'rel="[^"]*"', 'rel="nofollow noopener"', a)
        else:
            a = a[:-1] + ' rel="nofollow noopener">'
    if re.search(r'instagram\.com/funnyjokes|facebook\.com/1468765729644746|youtube\.com/@funnyvideos|tiktok\.com/@funnyjokes', h):
        a = a.replace('rel="me noopener"', 'rel="noopener"')
    return a

n = 0
for f in glob.glob(f'{R}/**/*.html', recursive=True):
    s = open(f, encoding='utf-8').read()
    if 'n-essentials.com.au' not in s and 'manualdrivinglessons.com.au' not in s and 'rel="me' not in s:
        continue
    s2 = re.sub(r'<a\s[^>]*>', fixlink, s)
    if s2 != s:
        open(f, 'w', encoding='utf-8').write(s2)
        n += 1
print('link files changed', n)
