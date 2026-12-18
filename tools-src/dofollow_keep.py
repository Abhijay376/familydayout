"""Remove nofollow from links to our own social profiles and partner sites (they stay dofollow).
Usage: python dofollow_keep.py <repo root>"""
import glob, os, re, sys
ROOT = sys.argv[1]
KEEP = ("instagram.com/funnyjokes22612", "facebook.com/1468765729644746", "youtube.com/@funnyvideos-laughteristh-rx8sb", "tiktok.com/@funnyjokes22612")
def fix(m):
    at = m.group(1)
    u = re.search(r'href="(https?://[^"]+)"', at)
    if not u or not any(k in u.group(1) for k in KEEP):
        return m.group(0)
    r = re.search(r'rel="([^"]*)"', at)
    if not r:
        return m.group(0)
    toks = [t for t in r.group(1).split() if t != "nofollow"]
    at = at.replace(r.group(0), f'rel="{" ".join(toks)}"' if toks else "").replace("  ", " ").strip()
    return f"<a {at}>"
n = 0
for f in glob.glob(os.path.join(ROOT, "**/*.html"), recursive=True):
    h = open(f, encoding="utf-8").read()
    h2 = re.sub(r"<a\s([^>]*)>", fix, h)
    if h2 != h:
        open(f, "w", encoding="utf-8").write(h2); n += 1
print("files changed:", n)
