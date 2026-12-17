#!/usr/bin/env python3
"""Build chinahaul.guide v1 static site into site/."""
import html, json, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_core import CORE
from content_policy import POLICY
from content_cities import CITIES
from content_categories import CATEGORIES
from content_blog import BLOG

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, "site")
BASE = "https://chinahaul.guide"
UPDATED = "2026-12-17"

NAV = [("Tools","/tools/"),("Cities","/cities/"),("Categories","/categories/"),
       ("Policy Guides","/policy/"),("Blog","/blog/"),("Pricing","/pricing/")]

FOOTER = [
 ("Free tools",[("Tax refund calculator","/tools/china-tax-refund-calculator/"),
   ("Empty-suitcase checklist","/tools/empty-suitcase-checklist/"),
   ("Visa-free checker","/tools/china-visa-free-checker/"),("All tools","/tools/")]),
 ("City guides",[("Shanghai","/cities/shanghai-shopping-guide/"),
   ("Shenzhen & Huaqiangbei","/cities/shenzhen-huaqiangbei-shopping-guide/"),
   ("Guangzhou","/cities/guangzhou-shopping-guide/"),("Beijing","/cities/beijing-shopping-guide/"),
   ("Chongqing","/cities/chongqing-shopping-guide/"),("Chengdu","/cities/chengdu-shopping-guide/"),
   ("Suzhou","/cities/suzhou-shopping-guide/"),("Yiwu","/cities/yiwu-shopping-guide/")]),
 ("What to buy",[("Electronics","/categories/electronics/"),("DJI, drones & gimbals","/categories/dji-drones-gimbals/"),
   ("AI glasses","/categories/ai-glasses/"),("C-beauty","/categories/c-beauty/"),
   ("Pop Mart & blind boxes","/categories/pop-mart-blind-boxes/"),
   ("Chinese fashion brands","/categories/chinese-fashion-brands/"),
   ("Tea & silk","/categories/tea-and-silk/"),("Household gadgets","/categories/household-gadgets/")]),
 ("Policy explained",[("Visa-free entry","/policy/china-visa-free-entry-explained/"),
   ("240-hour transit","/policy/240-hour-transit-visa-explained/"),
   ("Departure tax refund","/policy/china-departure-tax-refund-explained/"),
   ("Instant tax refund","/policy/instant-tax-refund-explained/"),
   ("Alipay & WeChat Pay","/policy/alipay-wechat-pay-for-foreigners/"),
   ("eSIM & internet","/policy/esim-internet-in-china/"),
   ("Customs going home","/policy/customs-duty-bringing-goods-home/"),
   ("What not to bring home","/policy/what-you-cannot-bring-home/")]),
 ("Site",[("Blog","/blog/"),("Pricing","/pricing/"),("About","/about/"),
   ("Contact","/contact/"),("Terms","/terms/"),("Privacy","/privacy/"),
   ("Refund policy","/refund-policy/"),("Editorial policy","/editorial-policy/"),("Affiliate disclosure","/affiliate-disclosure/"),("Sitemap","/sitemap.xml")]),
]

CSS = """
:root{--accent:#b91c1c;--seal:#c8102e;--ink:#191612;--muted:#5f594e;--bg:#f8f5ef;--card:#fffdf9;--line:#e3dac8;--soft:#fbf0ee;--serif:Georgia,'Iowan Old Style','Times New Roman',serif}
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.65;font-size:17px}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
header{background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:9}
.hwrap{max-width:1080px;margin:auto;padding:12px 18px;display:flex;gap:22px;align-items:center;flex-wrap:wrap}
.logo{font-family:var(--serif);font-weight:700;font-size:23px;color:var(--ink)}.logo span{color:var(--accent)}
nav{display:flex;gap:16px;flex-wrap:wrap;font-size:15px}nav a{color:var(--ink)}
main{max-width:860px;margin:auto;padding:28px 18px 56px}
main.wide{max-width:1080px}
h1{font-family:var(--serif);font-size:44px;font-weight:600;line-height:1.12;margin:12px 0 14px;letter-spacing:-.3px}
h2{font-family:var(--serif);font-size:28px;font-weight:600;margin:38px 0 10px;line-height:1.25;border-top:1px solid var(--line);padding-top:22px}h3{font-size:19px;margin:24px 0 8px}
.sub{font-size:19px;color:var(--muted);margin:0 0 22px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px 22px;margin:18px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin:20px 0}
.grid .card{margin:0}.grid h3{margin-top:0}
.btn{display:inline-block;background:var(--accent);color:#fff;padding:11px 20px;border-radius:10px;font-weight:700;border:0;cursor:pointer;font-size:16px}
.btn.ghost{background:#fff;color:var(--accent);border:1.5px solid var(--accent)}
.btn:disabled{opacity:.55;cursor:not-allowed}
.tag{display:inline-block;background:var(--soft);color:var(--accent);font-size:12.5px;font-weight:700;padding:2px 10px;border-radius:20px;text-transform:uppercase;letter-spacing:.5px}
.note{background:var(--soft);border-left:4px solid var(--accent);padding:14px 18px;border-radius:0 10px 10px 0;margin:20px 0}
table{border-collapse:collapse;width:100%;margin:16px 0;background:#fff;font-size:15.5px}
th,td{border:1px solid var(--line);padding:9px 12px;text-align:left;vertical-align:top}th{background:#faf7f0}
label{display:block;font-weight:600;margin:14px 0 5px}
input,select{width:100%;padding:11px 12px;border:1px solid #cfc6b4;border-radius:9px;font-size:16px;background:#fff}
.result{font-size:19px;background:#faf7f0;border:1px dashed #cfc6b4;border-radius:12px;padding:18px 20px;margin:20px 0}
.big{font-size:34px;font-weight:800;color:var(--accent)}
.checklist{list-style:none;padding:0}.checklist li{padding:7px 0;border-bottom:1px solid var(--line)}
.checklist input{width:auto;margin-right:10px;transform:scale(1.25)}
.price-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;margin:24px 0}
.price{font-size:42px;font-weight:800}.price small{font-size:16px;color:var(--muted);font-weight:500}
footer{background:#201d19;color:#d8d2c6;margin-top:40px}
.fwrap{max-width:1080px;margin:auto;padding:36px 18px;display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:26px}
footer h4{color:#fff;margin:0 0 10px;font-size:15px}footer ul{list-style:none;padding:0;margin:0}
footer li{margin:6px 0;font-size:14.5px}footer a{color:#d8d2c6}
.fbase{max-width:1080px;margin:auto;padding:0 18px 30px;font-size:13.5px;color:#9a937f}
.crumb{font-size:14px;color:var(--muted)}
.updated{font-size:14px;color:var(--muted)}
@media print{header,footer,.noprint{display:none}body{background:#fff}}
@media(max-width:640px){h1{font-size:32px}body{font-size:16px}.hero h1{font-size:40px}}
.hero{border-bottom:3px double var(--ink);padding:34px 0 26px;margin-bottom:8px;position:relative}
.hero .kicker{letter-spacing:3px;text-transform:uppercase;font-size:12.5px;font-weight:700;color:var(--accent)}
.hero h1{font-size:58px;max-width:12ch}
.seal{display:inline-grid;place-items:center;width:52px;height:52px;background:var(--seal);color:#fff;font-family:var(--serif);font-size:24px;border-radius:8px;transform:rotate(-4deg);float:right;margin:6px 0 10px 16px}
.byline{display:flex;gap:14px;flex-wrap:wrap;font-size:14px;color:var(--muted);border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:9px 0;margin:16px 0 22px}
.byline b{color:var(--ink)}
.tldr{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--seal);padding:16px 20px;border-radius:0 12px 12px 0;margin:0 0 24px;font-size:17.5px}
.tldr b:first-child{text-transform:uppercase;letter-spacing:1.5px;font-size:12.5px;color:var(--accent);display:block;margin-bottom:4px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:0;border:1px solid var(--line);background:var(--card);border-radius:14px;overflow:hidden;margin:22px 0}
.stats div{padding:18px;border-right:1px solid var(--line)}.stats div:last-child{border-right:0}
.stats .n{font-family:var(--serif);font-size:34px;font-weight:700;color:var(--accent);line-height:1.1}
.stats .l{font-size:13.5px;color:var(--muted)}
.card{box-shadow:0 1px 2px rgba(25,22,18,.04);transition:transform .18s ease,box-shadow .18s ease}
.card:hover{transform:translateY(-2px);box-shadow:0 8px 22px rgba(25,22,18,.08)}
table{font-variant-numeric:tabular-nums}
.disclosure{font-size:14px;color:var(--muted);background:#faf7f0;border:1px solid var(--line);border-radius:10px;padding:12px 16px;margin:26px 0}
@media(prefers-reduced-motion:reduce){.card{transition:none}.card:hover{transform:none}}
"""

def esc(s): return html.escape(html.unescape(s), quote=True)

def footer_html():
    cols = ""
    for title, links in FOOTER:
        lis = "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for t,u in links)
        cols += f"<div><h4>{esc(title)}</h4><ul>{lis}</ul></div>"
    return (f"<footer><div class='fwrap'>{cols}</div>"
      "<div class='fbase'>ChinaHaul.guide — an independent shopping guide for visitors to China. "
      "Not affiliated with the Chinese government, any retailer, or any brand named on this site. "
      "Policy and price information is dated and can change; always confirm with official sources before you travel or buy. "
      "Contact: hello@chinahaul.guide</div></footer>")

OG = {"/":"og-home.svg","/tools/":"og-tools.svg","/cities/":"og-cities.svg",
 "/categories/":"og-categories.svg","/policy/":"og-policy.svg","/blog/":"og-blog.svg",
 "/pricing/":"og-pricing.svg"}
def og_for(slug):
    for k,v in OG.items():
        if slug==k or (k!="/" and slug.startswith(k)): return v
    return "og-home.svg"

def page(p):
    url = BASE + p["slug"]
    nav = "".join(f'<a href="{u}">{t}</a>' for t,u in NAV)
    author = {"@type":"Organization","name":"ChinaHaul Guide editors","url":BASE+"/about/"}
    schema = {"@context":"https://schema.org","@type":p.get("schema","Article"),
      "headline":html.unescape(p["h1"]),"description":html.unescape(p["desc"]),"url":url,"author":author,
      "datePublished":"2026-12-17","dateModified":UPDATED,"inLanguage":"en",
      "image":BASE+"/assets/"+og_for(p["slug"]),
      "publisher":{"@type":"Organization","name":"ChinaHaul.guide","url":BASE+"/",
        "logo":{"@type":"ImageObject","url":BASE+"/assets/logo.svg"}}}
    if p.get("schema")=="WebApplication":
        schema.update({"applicationCategory":"TravelApplication",
          "offers":{"@type":"Offer","price":"0","priceCurrency":"USD"}})
    if p["slug"]=="/":
        schema = {"@context":"https://schema.org","@type":"WebSite","name":"ChinaHaul.guide",
          "url":BASE+"/","description":p["desc"],"inLanguage":"en","publisher":schema["publisher"]}
    ld = [schema]
    if p.get("crumb"):
        items=[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"}]
        pos=2
        for t,u in p["crumb"][1:]:
            items.append({"@type":"ListItem","position":pos,"name":t,
                          "item":BASE+u if u else url}); pos+=1
        ld.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":items})
    if p.get("faq"):
        ld.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
          {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p["faq"]]})
    faq_html = ""
    if p.get("faq"):
        faq_html = "<h2>Frequently asked questions</h2>" + "".join(
          f"<h3>{esc(q)}</h3><p>{a}</p>" for q,a in p["faq"])
    crumb = ""
    if p.get("crumb"):
        crumb = "<p class='crumb' aria-label='breadcrumb'>" + " › ".join(
          f'<a href="{u}">{esc(t)}</a>' if u else esc(t) for t,u in p["crumb"]) + "</p>"
    wide = " class='wide'" if p.get("wide") else ""
    og = BASE+"/assets/"+og_for(p["slug"])
    byline = (f"<div class='byline'><span>By <b>ChinaHaul Guide editors</b></span>"
      f"<span>Published 17 Dec 2026</span><span>Last updated {UPDATED}</span>"
      f"<span>Prices &amp; policies checked {UPDATED}</span></div>")
    tldr = f"<div class='tldr'><b>The short answer</b>{p['sub']}</div>"
    disclosure = ("<div class='disclosure'><strong>Disclosure:</strong> ChinaHaul.guide is an independent "
      "guide, not affiliated with the Chinese government or any brand or retailer named here. "
      "No affiliate links are live yet; when they are added they will be labelled and will not change our rankings "
      "(see <a href='/affiliate-disclosure/'>affiliate disclosure</a> and <a href='/editorial-policy/'>editorial policy</a>). "
      "Prices and policies change — verify before you travel or buy.</div>")
    if p["slug"]=="/":
        head = ("<div class='hero'><div class='seal' aria-hidden='true'>购</div>"
          "<p class='kicker'>The independent China shopping guide</p>"
          f"<h1>{esc(p['h1'])}</h1><p class='sub'>{p['sub']}</p>"
          "<p><a class='btn' href='/tools/china-tax-refund-calculator/'>Calculate your tax refund</a> "
          "<a class='btn ghost' href='/cities/'>Browse city guides</a></p></div>")
        stats = ("<div class='stats'>"
          "<div><div class='n'>49</div><div class='l'>countries with 30-day visa-free entry, to 31 Dec 2028</div></div>"
          "<div><div class='n'>~9%</div><div class='l'>typical net tax refund on most goods, from a ¥200 basket</div></div>"
          "<div><div class='n'>22.91M</div><div class='l'>foreign entries in H1 2026, +20.4% (official, reported)</div></div>"
          "<div><div class='n'>¥2,399</div><div class='l'>DJI Osmo Pocket 3 in China vs US$439 in the US (checked 11 Sep 2026)</div></div></div>")
        main_html = head + byline + stats + p["body"] + faq_html + disclosure
    else:
        main_html = (crumb + f"<h1>{esc(p['h1'])}</h1>" + byline + tldr + p["body"]
                     + faq_html + disclosure)
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(p['title'])}</title><meta name="description" content="{esc(p['desc'])}">
<link rel="canonical" href="{url}"><meta name="robots" content="index, follow">
<meta property="og:title" content="{esc(p['title'])}"><meta property="og:description" content="{esc(p['desc'])}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}">
<meta property="og:image" content="{og}"><meta property="og:site_name" content="ChinaHaul.guide">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(p['title'])}">
<meta name="twitter:description" content="{esc(p['desc'])}"><meta name="twitter:image" content="{og}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.svg">
<link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body>
<header><div class="hwrap"><a class="logo" href="/">China<span>Haul</span>.guide</a><nav>{nav}</nav></div></header>
<main{wide}>{main_html}
<p class="updated">Last updated {UPDATED}. Prices and policies change — check the official source before you rely on a figure.</p>
</main>{footer_html()}</body></html>"""

TRUST = [
dict(slug="/editorial-policy/", schema="WebPage",
 title="Editorial Policy — ChinaHaul.guide",
 desc="How ChinaHaul.guide compiles prices and lists, dates its figures, handles corrections and keeps rankings independent of revenue.",
 h1="Editorial policy", sub="How we compile, date, correct and keep this guide honest.",
 crumb=[("Home","/"),("Editorial policy","")],
 body="""
<h2>Who runs this site</h2>
<p>ChinaHaul.guide is an independent English-language shopping guide. It is not affiliated with the Chinese government, any retailer, shopping agent or brand named on the site. Content is written and maintained by the ChinaHaul Guide editors; every page carries that byline, a published date and a last-updated date.</p>
<h2>How prices and lists are compiled</h2>
<ul>
<li>Policy facts cite the announcing authority and date (for example, the 1 December 2026 visa-free extension to 31 December 2028).</li>
<li>Prices carry the date checked and the store type. A single dated comparison is presented as exactly that, never as a live price feed.</li>
<li>Estimates and reported figures are labelled as estimates or reported, with the source type named.</li>
<li>Unverifiable social-media claims — including the widely quoted 100-million-plus TikTok view figure — are reported as claims and never used to size recommendations.</li>
<li>When a category is not cheaper in China, we say so. Negative findings are content, not failures.</li>
</ul>
<h2>Update cadence</h2>
<p>Policy pages are reviewed when an authority announces a change and at least quarterly. Price examples are re-checked or retired when they age past usefulness; the check date on the page is the date that matters. The sitemap last-modified date reflects the latest build.</p>
<h2>Corrections</h2>
<p>Send corrections with a source and date to hello@chinahaul.guide. Material corrections update the page and its last-updated date; we do not silently rewrite history on figures readers may have relied on.</p>
<h2>Independence</h2>
<p>No brand, retailer or agent pays for placement or ranking. Future affiliate links will be labelled and governed by our <a href="/affiliate-disclosure/">affiliate disclosure</a>. We do not publish invented reviews, testimonials, ratings or "as seen in" claims.</p>
"""),
dict(slug="/affiliate-disclosure/", schema="WebPage",
 title="Affiliate Disclosure — ChinaHaul.guide",
 desc="ChinaHaul.guide has no live affiliate links yet. When they are added they will be labelled and will not affect rankings.",
 h1="Affiliate disclosure", sub="No affiliate links are live today. Here is how they will work when they are.",
 crumb=[("Home","/"),("Affiliate disclosure","")],
 body="""
<p>As of the date on this page, ChinaHaul.guide contains <strong>no affiliate links</strong> and earns no commission from any link on the site. The free tools and guides are exactly that: free.</p>
<h2>Planned affiliate relationships</h2>
<p>We plan to add labelled affiliate links to services travellers already need — eSIM providers, attraction-ticket platforms, hotels, and possibly vetted personal shoppers, guides and proxy agents. If you buy through such a link we may earn a commission at no extra cost to you.</p>
<h2>Rules we will follow</h2>
<ul>
<li>Affiliate links will be labelled where they appear, not only on this page.</li>
<li>Commissions will not change guide rankings, city recommendations or price reporting.</li>
<li>We will not link to counterfeit or replica sellers or agents, at any commission rate.</li>
<li>Planned paid features (the 45-day Haul Pass and consults) are described on the <a href="/pricing/">pricing page</a> and are not on sale until checkout exists.</li>
</ul>
<p>Questions: hello@chinahaul.guide. See also our <a href="/editorial-policy/">editorial policy</a>.</p>
"""),
]

def main():
    pages = CORE + POLICY + CITIES + CATEGORIES + BLOG + TRUST
    slugs = [p["slug"] for p in pages]
    assert len(slugs) == len(set(slugs)), "duplicate slug"
    if os.path.isdir(SITE): shutil.rmtree(SITE)
    os.makedirs(os.path.join(SITE,"assets"))
    open(os.path.join(SITE,"assets","style.css"),"w").write(CSS)
    seal = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'>"
      "<rect width='64' height='64' rx='10' fill='#c8102e'/>"
      "<text x='32' y='45' font-size='34' font-family='Georgia,serif' fill='#fff' text-anchor='middle'>\u8d2d</text></svg>")
    for name in ("favicon.svg","apple-touch-icon.svg","logo.svg"):
        open(os.path.join(SITE,"assets",name),"w").write(seal)
    og_titles = {"og-home.svg":("ChinaHaul.guide","The China haul, planned properly"),
      "og-tools.svg":("Free tools","Tax refund calculator · checklist · visa checker"),
      "og-cities.svg":("City shopping guides","Shanghai · Shenzhen · Guangzhou · Beijing"),
      "og-categories.svg":("What to buy in China","Electronics · C-beauty · fashion · collectibles"),
      "og-policy.svg":("Policy explained","Visa-free entry · tax refunds · payments"),
      "og-blog.svg":("China haul blog","Long-tail guides for shoppers"),
      "og-pricing.svg":("Pricing","Free today · Haul Pass coming soon")}
    for fname,(t,sub) in og_titles.items():
        svg = ("<svg xmlns='http://www.w3.org/2000/svg' width='1200' height='630'>"
          "<rect width='1200' height='630' fill='#f8f5ef'/>"
          "<rect x='0' y='0' width='1200' height='14' fill='#c8102e'/>"
          "<rect x='1000' y='70' width='110' height='110' rx='16' fill='#c8102e' transform='rotate(-4 1055 125)'/>"
          "<text x='1055' y='148' font-size='64' font-family='Georgia,serif' fill='#fff' text-anchor='middle'>\u8d2d</text>"
          f"<text x='80' y='300' font-size='76' font-family='Georgia,serif' font-weight='600' fill='#191612'>{t}</text>"
          f"<text x='80' y='380' font-size='36' font-family='Arial' fill='#5f594e'>{sub}</text>"
          "<text x='80' y='540' font-size='28' font-family='Arial' letter-spacing='4' fill='#b91c1c'>CHINAHAUL.GUIDE</text></svg>")
        open(os.path.join(SITE,"assets",fname),"w").write(svg)
    for p in pages:
        d = os.path.join(SITE, p["slug"].strip("/"))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d,"index.html"),"w").write(page(p))
    # 404 (noindex, not in sitemap)
    nf = dict(slug="/404.html", title="Page not found — ChinaHaul.guide",
      desc="That page does not exist.", h1="Page not found", sub="Try the tools, city guides or blog instead.",
      body='<p><a class="btn" href="/">Go to the homepage</a></p>')
    open(os.path.join(SITE,"404.html"),"w").write(page(nf).replace(
      'content="index, follow"','content="noindex, follow"').replace(
      f'<link rel="canonical" href="{BASE}/404.html">',''))
    urls = "".join(f"<url><loc>{BASE}{s}</loc><lastmod>{UPDATED}</lastmod></url>\n" for s in slugs)
    open(os.path.join(SITE,"sitemap.xml"),"w").write(
      '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+urls+"</urlset>\n")
    open(os.path.join(SITE,"robots.txt"),"w").write(
      f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    llms = ["# ChinaHaul.guide\n",
      "> English-language guide to shopping in China for foreign visitors: the China haul trend, "
      "departure tax refunds, visa-free entry, city shopping guides, what to buy, and free planning tools.\n",
      "## Key pages\n"]
    for p in pages:
        llms.append(f"- [{p['h1']}]({BASE}{p['slug']}): {p['desc']}")
    open(os.path.join(SITE,"llms.txt"),"w").write("\n".join(llms)+"\n")
    print(f"built {len(pages)} pages")
    for s in slugs: print(s)

if __name__ == "__main__":
    main()
