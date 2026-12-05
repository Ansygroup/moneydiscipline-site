import json,html,re,os,datetime
SITE="https://moneydiscipline.pages.dev"   # replaced once the project name is fixed
NAME="Money Discipline"
posts=json.load(open('posts.json'))
import os as _os, shutil as _sh
IMAGES=json.load(open('images.json')) if _os.path.exists('images.json') else {}
os.makedirs('out',exist_ok=True)
if _os.path.isdir('assets'): _sh.copytree('assets','out/assets',dirs_exist_ok=True)
def page(title,desc,body,canonical,extra_head=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
<link rel="stylesheet" href="/style.css">
<link rel="alternate" type="application/rss+xml" title="{NAME}" href="/feed.xml">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4665838048081250" crossorigin="anonymous"></script>
{extra_head}</head>
<body>
<header class="site"><a class="brand" href="/">{NAME}</a>
<nav><a href="/archive">Archive</a><a href="/about">About</a><a href="/contact">Contact</a></nav></header>
<main>
{body}
</main>
<footer class="site"><p>{NAME} publishes practical writing about money habits, budgeting and debt. Educational content only, not personal financial advice.</p>
<p><a href="/about">About</a> · <a href="/contact">Contact</a> · <a href="/feed.xml">RSS</a> · <a href="/sitemap.xml">Sitemap</a></p></footer>
</body>
</html>
"""
for p in posts:
    body=open(f"content/{p['slug']}.html").read()
    img=IMAGES.get(p['slug'])
    fig=""
    if img:
        fig=f'<figure class="hero"><img src="/assets/{img["file"]}" alt="{html.escape(img["alt"])}" width="1200" height="630" loading="eager">\n<figcaption>{html.escape(img["credit"])} <a href="{img["credit_url"]}" target="_blank" rel="noopener nofollow">Pexels</a></figcaption></figure>\n'
    art=f"""<article>
<h1>{html.escape(p['title'])}</h1>
<p class="meta"><time datetime="{p['date']}">{datetime.date.fromisoformat(p['date']).strftime('%d %B %Y')}</time> · {p['words']} words</p>
{fig}{body}
</article>"""
    canonical=f"{SITE}/{p['slug']}"
    ld=json.dumps({"@context":"https://schema.org","@type":"Article","headline":p['title'],"datePublished":p['date'],"description":p['desc'],"author":{"@type":"Organization","name":NAME}})
    open(f"out/{p['slug']}.html","w").write(page(p['title'],p['desc'],art,canonical,f'<script type="application/ld+json">{ld}</script>\n'))
items="\n".join(f"<li><h2><a href=\"/{p['slug']}\">{html.escape(p['title'])}</a></h2><p>{html.escape(p['desc'])}</p><p class=\"meta\"><time datetime=\"{p['date']}\">{datetime.date.fromisoformat(p['date']).strftime('%d %B %Y')}</time></p></li>" for p in posts)
open('out/index.html','w').write(page(NAME,"Practical writing about budgeting, debt and money habits.",f"<h1>Money, handled calmly</h1>\n<p class=\"lede\">Long-form, sourced guides about budgeting, debt and everyday money decisions. No hype, no affiliate links, no advice you cannot check.</p>\n<ul class=\"posts\">\n{items}\n</ul>",SITE+"/"))
open('out/archive.html','w').write(page("Archive · "+NAME,"Every article on "+NAME,f"<h1>Archive</h1>\n<ul class=\"posts\">\n{items}\n</ul>",SITE+"/archive.html"))
open('out/about.html','w').write(page("About · "+NAME,"What this site is and how it is written.",f"""<h1>About</h1>
<p>Money Discipline is a small independent publication about money habits: budgeting, debt, saving and the everyday decisions that decide whether a month ends in surplus or in a quiet panic.</p>
<p>Every article is written to be checked. Where a number is quoted, it comes from a named source with a link and the date it was read. Where a figure is a forecast, the range is given. Where something is unknown, the article says so instead of guessing.</p>
<p>There are no affiliate links on this site, and no sponsored posts. Nothing here is personal financial advice: it is general education, and your circumstances are your own.</p>""",SITE+"/about.html"))
open('out/contact.html','w').write(page("Contact · "+NAME,"How to reach the editor.",f"""<h1>Contact</h1>
<p>Corrections are welcome and get priority. If a number, a date or a source is wrong, say which article and which sentence, and it will be checked and fixed.</p>
<p>Email: <a href="mailto:stashcamp@gmail.com">stashcamp@gmail.com</a></p>
<p>We do not accept guest posts, paid links or sponsored content.</p>""",SITE+"/contact.html"))
now=datetime.datetime(2026,12,5,12,0,0).strftime('%a, %d %b %Y %H:%M:%S +0000')
ent="".join(f"<item><title>{html.escape(p['title'])}</title><link>{SITE}/{p['slug']}</link><guid>{SITE}/{p['slug']}</guid><description>{html.escape(p['desc'])}</description><pubDate>{now}</pubDate></item>" for p in posts)
open('out/feed.xml','w').write(f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel><title>{NAME}</title><link>{SITE}/</link><description>Practical writing about budgeting, debt and money habits.</description><language>en</language>{ent}</channel></rss>""")
urls=[f"{SITE}/",f"{SITE}/archive",f"{SITE}/about",f"{SITE}/contact"]+[f"{SITE}/{p['slug']}" for p in posts]
open('out/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{u}</loc><lastmod>2026-12-05</lastmod></url>\n" for u in urls)+"</urlset>\n")
open('out/robots.txt','w').write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
open('out/style.css','w').write("""figure.hero{margin:0 0 1.6em}\nfigure.hero img{width:100%;height:auto;border-radius:8px;display:block}\nfigure.hero figcaption{font-size:14px;color:#5b616e;margin-top:.5em}\n:root{--ink:#16181d;--muted:#5b616e;--line:#e3e6ec;--accent:#1f5f4b}
*{box-sizing:border-box}
body{margin:0;font:18px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:#fff}
.site{max-width:760px;margin:0 auto;padding:0 20px}
header.site{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:22px 20px;border-bottom:1px solid var(--line);flex-wrap:wrap}
.brand{font-weight:700;font-size:20px;text-decoration:none;color:var(--ink)}
nav a{margin-left:16px;color:var(--muted);text-decoration:none;font-size:15px}
nav a:hover{color:var(--accent)}
main{max-width:760px;margin:0 auto;padding:36px 20px 64px}
h1{font-size:34px;line-height:1.2;margin:0 0 12px}
h2{font-size:24px;line-height:1.3;margin:36px 0 10px}
h3{font-size:19px;margin:26px 0 8px}
p{margin:0 0 16px}
a{color:var(--accent)}
.meta{color:var(--muted);font-size:14px;margin:0 0 24px}
.lede{font-size:20px;color:var(--muted)}
ul.posts{list-style:none;padding:0;margin:28px 0 0}
ul.posts li{padding:20px 0;border-top:1px solid var(--line)}
ul.posts h2{margin:0 0 6px;font-size:22px}
ul.posts h2 a{text-decoration:none;color:var(--ink)}
ul.posts p{margin:0;color:var(--muted);font-size:16px}
figure{margin:24px 0}
img{max-width:100%;height:auto;border-radius:8px}
table{width:100%;border-collapse:collapse;margin:24px 0;font-size:16px}
th,td{padding:8px;border:1px solid var(--line);text-align:left}
th{background:#f6f7f9}
footer.site{max-width:760px;margin:0 auto;padding:24px 20px 48px;border-top:1px solid var(--line);color:var(--muted);font-size:14px}
@media(max-width:600px){h1{font-size:27px}body{font-size:17px}}
""")
print("built",len(os.listdir('out')),"files")
