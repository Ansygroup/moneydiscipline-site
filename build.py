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
<footer class="site"><p>{NAME} publishes practical writing about money habits, budgeting and debt. Educational content only, not personal financial advice, and no result is promised.</p>
<p><a href="/about">About</a> · <a href="/contact">Contact</a> · <a href="/editorial">Editorial standards</a> · <a href="/privacy">Privacy</a> · <a href="/feed.xml">RSS</a> · <a href="/sitemap.xml">Sitemap</a></p></footer>
</body>
</html>
"""
for _i,p in enumerate(posts):
    body=open(f"content/{p['slug']}.html").read()
    _n=len(posts)
    _rel=[posts[(_i+k)%_n] for k in (1,3,5)]
    rel='<nav class="related"><h2>Related reading</h2><ul>'+''.join(f'<li><a href="/{q["slug"]}">{html.escape(q["title"])}</a></li>' for q in _rel)+'</ul></nav>\n'
    img=IMAGES.get(p['slug'])
    fig=""
    if img:
        fig=f'<figure class="hero"><img src="/assets/{img["file"]}" alt="{html.escape(img["alt"])}" width="1200" height="630" loading="eager">\n<figcaption>{html.escape(img["credit"])} <a href="{img["credit_url"]}" target="_blank" rel="noopener nofollow">Pexels</a></figcaption></figure>\n'
    _seen=[];_src=[]
    for _u,_t in re.findall(r'<a [^>]*href="(http[^"]+)"[^>]*>(.*?)</a>',body,re.S):
        if _u not in _seen:
            _seen.append(_u);_src.append(f'<a href="{_u}" target="_blank" rel="noopener nofollow">{re.sub("<[^>]+>","",_t)}</a>')
    srcline='<p class="sources"><strong>Sources:</strong> '+'; '.join(_src)+'. Each is also linked where it is used in the text.</p>\n<p class="note">General information, not personal financial advice. No result is promised.</p>\n' if _src else ''
    art=f"""<article>
<h1>{html.escape(p['title'])}</h1>
<p class="meta"><time datetime="{p['date']}">{datetime.date.fromisoformat(p['date']).strftime('%d %B %Y')}</time> · By <a href="/about">Mohamed Yassin</a></p>
{fig}{body}
{srcline}{rel}</article>"""
    canonical=f"{SITE}/{p['slug']}"
    ld=json.dumps({"@context":"https://schema.org","@type":"Article","headline":p['title'],"datePublished":p['date'],"description":p['desc'],"author":{"@type":"Person","name":"Mohamed Yassin","url":SITE+"/about"},"publisher":{"@type":"Organization","name":NAME}})
    open(f"out/{p['slug']}.html","w").write(page(p['title'],p['desc'],art,canonical,f'<script type="application/ld+json">{ld}</script>\n'))
items="\n".join(f"<li><h2><a href=\"/{p['slug']}\">{html.escape(p['title'])}</a></h2><p>{html.escape(p['desc'])}</p><p class=\"meta\"><time datetime=\"{p['date']}\">{datetime.date.fromisoformat(p['date']).strftime('%d %B %Y')}</time></p></li>" for p in posts)
open('out/index.html','w').write(page(NAME,"Practical writing about budgeting, debt and money habits.",f"<h1>Money, handled calmly</h1>\n<p class=\"lede\">Long-form, sourced guides about budgeting, debt and everyday money decisions. No hype, no affiliate links, no advice you cannot check.</p>\n<ul class=\"posts\">\n{items}\n</ul>",SITE+"/"))
open('out/archive.html','w').write(page("Archive · "+NAME,"Every article on "+NAME,f"<h1>Archive</h1>\n<ul class=\"posts\">\n{items}\n</ul>",SITE+"/archive"))
open('out/about.html','w').write(page("About · "+NAME,"What this site is and how it is written.",f"""<h1>About</h1>
<p>Money Discipline is written and published by Mohamed Yassin, an independent writer. He picks each topic, reads the public sources behind it (government statistics and regulators), writes the article in his own words, and links those sources in the text and at the end of the article. He is not a financial adviser, accountant or other licensed professional.</p>
<p>The site is a small independent publication about money habits: budgeting, debt, saving and the everyday decisions that decide whether a month ends in surplus or in a quiet panic.</p>
<p>Every article is written to be checked. Where a number is quoted, it comes from a named source with a link and the date it was read. Where a figure is a forecast, the range is given. Where something is unknown, the article says so instead of guessing.</p>
<p>There are no affiliate links on this site, and no sponsored posts. Nothing here is personal financial advice: it is general education, and your circumstances are your own. For decisions about your own money, speak to a qualified professional.</p>""",SITE+"/about"))
open('out/editorial.html','w').write(page("Editorial standards \u00b7 "+NAME,"How these articles are researched, sourced, dated and corrected.",f"""<h1>Editorial standards</h1>
<p class="lede">What you can expect from every article on {NAME}, and how to challenge one.</p>
<h2>Sources are named and dated</h2>
<p>Every figure in an article comes from a published source that is linked in the text, with the release date or the date it was checked. The sources used most often are the Bureau of Labor Statistics, the Federal Reserve, the FDIC, the USDA and the CFPB. If a number cannot be traced to one of those, it is not stated as a fact.</p>
<h2>Nothing is invented to fill a gap</h2>
<p>Where the data does not exist, the article says so instead of estimating. Where an explanation is the writer's judgement rather than a published finding, it is written as a judgement.</p>
<h2>No affiliate links, no sponsored posts</h2>
<p>No link on this site earns a commission, and no company pays for coverage or placement. If that ever changes, the change will be disclosed on the page where it applies before anything else.</p>
<h2>Written for a reader, not for a keyword</h2>
<p>Articles are long because the subject needs the space, not to hit a word target. Each one opens with what the question actually is and closes with what to do next.</p>
<h2>Who writes it</h2>
<p>Every article is written by Mohamed Yassin, who is also the publisher and is responsible for what appears here. He is not a licensed financial professional, and the articles do not claim to be professional advice.</p>
<h2>Financial disclaimer</h2>
<p>The content is general information, not financial, tax or legal advice. No outcome is promised. Check the figures against the linked sources and speak to a qualified professional before acting on your own situation.</p>
<h2>Corrections</h2>
<p>If a figure, a date or a source is wrong, tell us through the <a href="/contact">contact page</a> and it gets checked and fixed, with the date of the correction noted on the article. Corrections take priority over new writing.</p>
<h2>Advertising</h2>
<p>The site is set up to show Google AdSense advertising. Advertisers have no influence over what is written here, and advertising is never mixed into the text. How data and cookies are handled is set out in the <a href="/privacy">privacy policy</a>.</p>""",SITE+"/editorial"))

open('out/privacy.html','w').write(page("Privacy Policy · "+NAME,"What data this site collects, how cookies and Google advertising work here, and how to opt out.",f"""<h1>Privacy Policy</h1>
<p class="lede">This page explains what happens to data when you visit {NAME}. Last updated 5 December 2026.</p>
<h2>Who we are</h2>
<p>{NAME} is an independent publisher of educational articles about money habits, budgeting and debt. You can reach us through the <a href="/contact">contact page</a>. This policy covers this website only.</p>
<h2>What we collect ourselves</h2>
<p>We do not run a newsletter, we do not have a login, and we do not use an analytics product. We do not ask you for your name, address or financial details, and we do not store any of those on the site. If you email us, we receive what you choose to write, and we keep it only as long as needed to answer you.</p>
<h2>Cookies</h2>
<p>A cookie is a small text file a site stores in your browser. This site sets no cookies of its own. Cookies may be set by the advertising services described below once ads are served, and by our hosting provider for security and load-balancing purposes. You can block or delete cookies in your browser settings; the articles remain readable if you do.</p>
<h2>Google advertising</h2>
<p>This site is set up to display advertising through Google AdSense. When ads are served, Google and its partners may use cookies, including the DoubleClick cookie, to serve ads based on your prior visits to this and other websites. Google may also collect data about your device, browser and approximate location for ad delivery, measurement and fraud prevention. We do not control those cookies and we do not receive the personal data behind them; we see only aggregate reports such as page views and estimated earnings.</p>
<p>Google's own explanation of how it uses information from sites that use its services is at <a href="https://policies.google.com/technologies/partner-sites" target="_blank" rel="noopener nofollow">policies.google.com/technologies/partner-sites</a>.</p>
<h2>Your advertising choices</h2>
<p>You can turn off personalised advertising from Google at <a href="https://adssettings.google.com" target="_blank" rel="noopener nofollow">adssettings.google.com</a>. You can opt out of personalised ads from many other companies at <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener nofollow">aboutads.info/choices</a> or <a href="https://www.youronlinechoices.com" target="_blank" rel="noopener nofollow">youronlinechoices.com</a>. If you are in the European Economic Area, the United Kingdom or Switzerland, a consent message is shown before personalised ads are used, and you can change that choice at any time from the same message.</p>
<h2>Hosting and server logs</h2>
<p>The site is served by Cloudflare Pages. Like any web host, Cloudflare processes technical request data such as your IP address, the page requested and your browser type in order to deliver the page and protect the service from abuse. That data is held by Cloudflare under its own privacy terms, not by us.</p>
<h2>External links and images</h2>
<p>Articles link to outside sources such as government statistics offices, and cover photographs are credited to their photographers on Pexels. When you follow an external link you leave this site and the destination's own privacy policy applies. Photographs are stored on this site; they are not loaded from a third-party server while you read.</p>
<h2>Children</h2>
<p>This site is written for adults managing their own money and is not directed at children under 13. We do not knowingly collect information from children.</p>
<h2>Your rights and changes</h2>
<p>Depending on where you live you may have the right to ask what personal data is held about you, or to have it deleted. Because we hold no accounts and no analytics profiles, in most cases there is nothing for us to return, but you are welcome to ask through the <a href="/contact">contact page</a>. If this policy changes, the date at the top of this page changes with it.</p>""",SITE+"/privacy"))

open('out/contact.html','w').write(page("Contact · "+NAME,"How to reach the editor.",f"""<h1>Contact</h1>
<p>Corrections are welcome and get priority. If a number, a date or a source is wrong, say which article and which sentence, and it will be checked and fixed.</p>
<p>Email: <a href="mailto:stashcamp@gmail.com">stashcamp@gmail.com</a></p>
<p>We do not accept guest posts, paid links or sponsored content.</p>
<p>How we handle data, cookies and advertising is set out in our <a href="/privacy">privacy policy</a>.</p>""",SITE+"/contact"))
now=datetime.datetime(2026,12,5,12,0,0).strftime('%a, %d %b %Y %H:%M:%S +0000')
ent="".join(f"<item><title>{html.escape(p['title'])}</title><link>{SITE}/{p['slug']}</link><guid>{SITE}/{p['slug']}</guid><description>{html.escape(p['desc'])}</description><pubDate>{now}</pubDate></item>" for p in posts)
open('out/feed.xml','w').write(f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel><title>{NAME}</title><link>{SITE}/</link><description>Practical writing about budgeting, debt and money habits.</description><language>en</language>{ent}</channel></rss>""")
urls=[f"{SITE}/",f"{SITE}/archive",f"{SITE}/about",f"{SITE}/contact",f"{SITE}/privacy",f"{SITE}/editorial"]+[f"{SITE}/{p['slug']}" for p in posts]
open('out/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{u}</loc><lastmod>2026-12-05</lastmod></url>\n" for u in urls)+"</urlset>\n")
open('out/ads.txt','w').write("google.com, pub-4665838048081250, DIRECT, f08c47fec0942fa0\n")
open('out/robots.txt','w').write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
open('out/style.css','w').write("""p.sources{font-size:15px;color:var(--muted);border-top:1px solid var(--line);padding-top:1em;margin-top:2em}p.note{font-size:14px;color:var(--muted)}\nfigure.hero{margin:0 0 1.6em}\nfigure.hero img{width:100%;height:auto;border-radius:8px;display:block}\nnav.related{margin:2em 0 0;border-top:1px solid #e3e6ec;padding-top:1em}nav.related h2{font-size:1.05em;margin:0 0 .5em}nav.related ul{list-style:none;padding:0;margin:0}nav.related li{margin:.35em 0}
figure.hero figcaption{font-size:14px;color:#5b616e;margin-top:.5em}\n:root{--ink:#16181d;--muted:#5b616e;--line:#e3e6ec;--accent:#1f5f4b}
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
