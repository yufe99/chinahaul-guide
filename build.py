#!/usr/bin/env python3
"""Build chinahaul.guide v1 static site into site/."""
import html, json, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_core import CORE
from content_policy import POLICY
from content_cities import CITIES
from content_categories import CATEGORIES
from content_blog import BLOG
from content_field import FIELD

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, "site")
BASE = "https://chinahaul.guide"
UPDATED = "2026-12-29"
PRICE_CHECKED = "2026-12-24"
GA4_ID = "G-6B4NXXDETE"
CLARITY_ID = "zuc4f93dqo"
ANALYTICS = f"""<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA4_ID}');</script>
<script type="text/javascript">(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}})(window,document,"clarity","script","{CLARITY_ID}");</script>
"""

NAV = [("Tools","/tools/"),("Field Guides","/field-guides/"),("Cities","/cities/"),("Categories","/categories/"),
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
 ("Field guides",[("All field guides","/field-guides/"),
   ("Huaqiangbei floor by floor","/field-guides/huaqiangbei-floor-by-floor/"),
   ("Yiwu district by district","/field-guides/yiwu-district-by-district/"),
   ("Bargaining phrase cards","/tools/bargaining-phrase-cards/"),
   ("Size conversion charts","/tools/china-size-conversion-charts/"),
   ("Shipping your haul home","/field-guides/shipping-shopping-home-from-china/"),
   ("$100 / $300 / $1,000 hauls","/field-guides/budget-haul-examples/"),
   ("One-day shopping routes","/field-guides/one-day-shopping-itineraries/")]),
 ("Site",[("Blog","/blog/"),("Pricing","/pricing/"),("Account","/account/"),("Haul Pass pack","/pass/"),("For brands","/for-brands/"),("Newsletter","/newsletter/"),("About","/about/"),
   ("Contact","/contact/"),("Terms","/terms/"),("Privacy","/privacy/"),
   ("Refund policy","/refund-policy/"),("Editorial policy","/editorial-policy/"),("Affiliate disclosure","/affiliate-disclosure/"),("Sitemap","/sitemap.xml")]),
]

CSS = """
:root{--red:#d92b1f;--vermilion:#f04e23;--jade:#067a5e;--teal:#0a8fa3;--gold:#e8930c;--plum:#2a1454;--ink:#221238;--muted:#5c5470;--bg:#ffffff;--card:#fff;--line:#ece4f5;--serif:Georgia,'Iowan Old Style','Times New Roman',serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;color:var(--ink);line-height:1.65;font-size:17px;background:#ffffff}
a{color:#b91c1c;text-decoration:none;font-weight:600}a:hover{text-decoration:underline;text-underline-offset:3px}
header{position:sticky;top:0;z-index:20;background:linear-gradient(92deg,#2a1454 0%,#571c6e 38%,#a4133c 72%,#d92b1f 100%);box-shadow:0 6px 24px rgba(42,20,84,.35)}
.hwrap{max-width:1160px;margin:auto;padding:12px 18px;display:flex;gap:20px;align-items:center;flex-wrap:wrap}
.logo{font-family:var(--serif);font-weight:800;font-size:25px;color:#fff;letter-spacing:-.3px}.logo span{color:#ffc53d}.logo:hover{text-decoration:none}
nav{display:flex;gap:8px;flex-wrap:wrap;font-size:15px;margin-left:auto}
nav a{color:#fff;padding:6px 13px;border-radius:999px;background:rgba(255,255,255,.13);border:1px solid rgba(255,255,255,.25);font-weight:600}
nav a:hover{background:#ffc53d;color:#2a1454;text-decoration:none}
#account-slot a{background:#ffc53d;color:#2a1454;border-color:#ffc53d}
#account-slot a:hover{background:#fff;color:#b91c1c}
main{max-width:880px;margin:auto;padding:30px 18px 60px;position:relative}
main.wide{max-width:1160px}
h1{font-family:var(--serif);font-size:48px;font-weight:700;line-height:1.08;margin:14px 0 16px;letter-spacing:-.5px}
h2{font-family:var(--serif);font-size:30px;font-weight:700;margin:42px 0 12px;line-height:1.2}
h2::before{content:"";display:block;width:64px;height:7px;border-radius:99px;margin-bottom:12px;background:linear-gradient(90deg,var(--red),var(--gold),var(--jade))}
h3{font-size:20px;margin:26px 0 8px}
.sub{font-size:20px;color:#43365e;margin:0 0 22px}
mark{background:linear-gradient(180deg,transparent 55%,#ffd166 55%);color:inherit;padding:0 2px}
.card{background:var(--card);border:2px solid #efe6f7;border-top:8px solid var(--red);border-radius:20px;padding:22px 24px;margin:18px 0;box-shadow:0 14px 34px rgba(42,20,84,.14);transition:transform .22s ease,box-shadow .22s ease}
.card:hover{transform:translateY(-5px) rotate(-.3deg);box-shadow:0 20px 40px rgba(42,20,84,.18)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:18px;margin:22px 0}
.grid .card{margin:0}.grid h3{margin-top:2px}
.grid .card:nth-child(6n+1){border-top-color:var(--red);background:linear-gradient(180deg,#ffe3d9,#fff)}
.grid .card:nth-child(6n+2){border-top-color:var(--jade);background:linear-gradient(180deg,#d3f2e2,#fff)}
.grid .card:nth-child(6n+3){border-top-color:var(--gold);background:linear-gradient(180deg,#ffe9b8,#fff)}
.grid .card:nth-child(6n+4){border-top-color:var(--teal);background:linear-gradient(180deg,#cfeef6,#fff)}
.grid .card:nth-child(6n+5){border-top-color:#c2187a;background:linear-gradient(180deg,#fbd3e7,#fff)}
.grid .card:nth-child(6n+6){border-top-color:#6d28d9;background:linear-gradient(180deg,#e2d4ff,#fff)}
.btn{display:inline-block;background:linear-gradient(92deg,var(--red),var(--vermilion));color:#fff;padding:13px 24px;border-radius:999px;font-weight:800;border:0;cursor:pointer;font-size:16px;box-shadow:0 10px 22px rgba(217,43,31,.35);transition:transform .18s}
.btn:hover{transform:translateY(-2px) scale(1.02);text-decoration:none}
.btn.ghost{background:#fff;color:#b91c1c;border:2.5px solid var(--red);box-shadow:0 8px 18px rgba(42,20,84,.12)}
.btn:disabled{opacity:.55;cursor:not-allowed}
.tag{display:inline-block;background:var(--plum);color:#ffd166;font-size:12.5px;font-weight:800;padding:4px 12px;border-radius:999px;text-transform:uppercase;letter-spacing:.6px;transform:rotate(-1.5deg)}
.note{background:linear-gradient(92deg,#ffe9b8,#ffe9ec);border-left:6px solid var(--gold);padding:16px 20px;border-radius:0 16px 16px 0;margin:22px 0}
table{border-collapse:separate;border-spacing:0;width:100%;margin:18px 0;background:#fff;font-size:15.5px;border-radius:16px;overflow:hidden;box-shadow:0 10px 26px rgba(42,20,84,.12);font-variant-numeric:tabular-nums}
th,td{padding:11px 14px;text-align:left;vertical-align:top;border-bottom:1px solid #efe6f7}
th{background:linear-gradient(92deg,var(--plum),#571c6e);color:#fff}
tr:nth-child(even) td{background:#faf5ff}
label{display:block;font-weight:700;margin:16px 0 6px}
input,select{width:100%;padding:13px 14px;border:2px solid #d9c8ff;border-radius:14px;font-size:16px;background:#fff}
input:focus,select:focus{outline:3px solid rgba(232,147,12,.45);border-color:var(--gold)}
.result{font-size:19px;background:linear-gradient(135deg,#d3f2e2,#ffe9b8);border:2.5px dashed var(--jade);border-radius:18px;padding:20px 22px;margin:22px 0}
.big{font-size:40px;font-weight:900;color:var(--red)}
.checklist{list-style:none;padding:0}.checklist li{padding:8px 0;border-bottom:1.5px solid var(--line)}
.checklist input{width:auto;margin-right:10px;transform:scale(1.3);accent-color:var(--red)}
.price-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px;margin:26px 0}
.price{font-size:46px;font-weight:900;color:var(--plum)}.price small{font-size:16px;color:var(--muted);font-weight:500}
footer{background:linear-gradient(160deg,#1d0b3d,#2a1454 45%,#6d1039);color:#e9ddff;margin-top:56px}
.fwrap{max-width:1160px;margin:auto;padding:42px 18px;display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:28px}
footer h4{color:#ffc53d;margin:0 0 12px;font-size:15px;text-transform:uppercase;letter-spacing:1px}
footer ul{list-style:none;padding:0;margin:0}footer li{margin:7px 0;font-size:14.5px}footer a{color:#e9ddff;font-weight:500}
.fbase{max-width:1160px;margin:auto;padding:0 18px 34px;font-size:13.5px;color:#bda8e0}
.crumb{font-size:14px;color:var(--muted)}
.updated{font-size:14px;color:var(--muted)}
.byline{display:flex;gap:8px 18px;flex-wrap:wrap;font-size:14px;color:#43365e;background:#fff;border:2px solid #efe6f7;border-radius:999px;padding:9px 18px;margin:16px 0 22px}
.byline b{color:var(--red)}
.tldr{background:linear-gradient(120deg,#fff,#ffe9b8);border:2.5px solid var(--gold);padding:18px 22px;border-radius:20px;margin:0 0 26px;font-size:18px;box-shadow:8px 8px 0 rgba(232,147,12,.35)}
.tldr b:first-child{text-transform:uppercase;letter-spacing:1.5px;font-size:12.5px;color:var(--red);display:block;margin-bottom:5px}
.disclosure{font-size:14px;color:#43365e;background:#e2d4ff;border:2px solid #d9c8ff;border-radius:16px;padding:14px 18px;margin:28px 0}
/* hero */
.hero{display:grid;grid-template-columns:1.05fr .95fr;gap:34px;align-items:center;padding:44px 0 30px;position:relative}
.hero .kicker{display:inline-block;background:var(--jade);color:#fff;font-weight:800;letter-spacing:2px;text-transform:uppercase;font-size:12.5px;padding:6px 14px;border-radius:999px;transform:rotate(-1.5deg);box-shadow:0 8px 18px rgba(6,122,94,.35)}
.hero h1{font-size:66px;max-width:11ch;margin:18px 0}
.hero h1 .hl{background:linear-gradient(92deg,var(--red),#c2187a);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero-img{position:relative}
.hero-img img.main{width:100%;height:520px;object-fit:cover;border-radius:28px;border:6px solid #fff;box-shadow:0 30px 60px rgba(42,20,84,.35);transform:rotate(1.6deg)}
.hero-img img.mini{position:absolute;width:46%;height:190px;object-fit:cover;border-radius:20px;border:5px solid #fff;box-shadow:0 20px 40px rgba(42,20,84,.35);left:-34px;bottom:-30px;transform:rotate(-4deg)}
.sticker{position:absolute;z-index:3;background:#ffc53d;color:#2a1454;font-weight:900;padding:10px 16px;border-radius:999px;box-shadow:0 12px 24px rgba(42,20,84,.3);transform:rotate(-5deg);font-size:15px}
.sticker.s1{top:-16px;right:14px;background:var(--jade);color:#fff;transform:rotate(4deg)}
.sticker.s2{bottom:96px;right:-10px}
.seal{display:inline-grid;place-items:center;width:54px;height:54px;background:var(--red);color:#fff;font-family:var(--serif);font-size:26px;border-radius:12px;transform:rotate(-5deg);box-shadow:0 10px 20px rgba(217,43,31,.4);vertical-align:middle;margin-right:10px}
.marquee{overflow:hidden;background:linear-gradient(92deg,var(--red),#c2187a,#6d28d9,var(--teal));color:#fff;border-radius:999px;margin:34px 0 8px;padding:11px 0;box-shadow:0 14px 30px rgba(42,20,84,.3)}
.marquee-track{display:flex;gap:0;width:max-content;animation:scroll 30s linear infinite;font-weight:800;letter-spacing:.4px;white-space:nowrap}
.marquee span{padding:0 18px}
@keyframes scroll{to{transform:translateX(-50%)}}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px;margin:26px 0}
.stats>div{padding:22px;border-radius:22px;color:#fff;box-shadow:0 16px 34px rgba(42,20,84,.25)}
.stats>div:nth-child(1){background:linear-gradient(140deg,#d92b1f,#f04e23);transform:rotate(-.6deg)}
.stats>div:nth-child(2){background:linear-gradient(140deg,#067a5e,#0a8fa3);transform:rotate(.6deg)}
.stats>div:nth-child(3){background:linear-gradient(140deg,#6d28d9,#c2187a);transform:rotate(-.6deg)}
.stats>div:nth-child(4){background:linear-gradient(140deg,#b45309,#e8930c);transform:rotate(.6deg)}
.stats .n{font-family:var(--serif);font-size:42px;font-weight:800;line-height:1.05;color:#fff}
.stats .l{font-size:14px;color:rgba(255,255,255,.94);margin-top:6px}
.photo-strip{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:30px 0}
.photo-strip figure{margin:0;position:relative}
.photo-strip img{width:100%;height:240px;object-fit:cover;border-radius:22px;border:5px solid #fff;box-shadow:0 18px 38px rgba(42,20,84,.28)}
.photo-strip figure:nth-child(1){transform:rotate(-1.6deg)}.photo-strip figure:nth-child(2){transform:translateY(14px) rotate(1.2deg)}.photo-strip figure:nth-child(3){transform:rotate(-1deg)}
.photo-strip figcaption{position:absolute;left:14px;bottom:14px;background:rgba(29,11,61,.88);color:#ffd166;font-weight:800;font-size:13.5px;padding:6px 13px;border-radius:999px}
.banner{position:relative;margin:6px 0 24px}
.banner img{width:100%;height:300px;object-fit:cover;border-radius:26px;border:5px solid #fff;box-shadow:0 24px 48px rgba(42,20,84,.3)}
.banner .chip{position:absolute;left:20px;bottom:20px;background:#ffc53d;color:#2a1454;font-weight:900;padding:9px 18px;border-radius:999px;transform:rotate(-2deg);box-shadow:0 12px 24px rgba(42,20,84,.35)}
.reveal{animation:rise .7s ease both}
@keyframes rise{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
img{max-width:100%}
.btn-lg{font-size:18px;padding:16px 30px}
.cta-micro{font-size:14.5px;color:#43365e;margin:10px 0 0}
.trust-strip{display:flex;gap:10px 26px;flex-wrap:wrap;align-items:center;background:#faf5ff;border:2px solid #efe6f7;border-radius:18px;padding:14px 20px;margin:26px 0;font-size:15px}
.trust-strip b{color:var(--red)}
.share{border-top:2.5px solid var(--line);margin:36px 0 8px;padding-top:18px}
.share h2{font-size:22px;margin:0 0 12px}.share h2::before{display:none}
.share-btns{display:flex;gap:10px;flex-wrap:wrap}
.share-btns a,.share-btns button{display:inline-flex;align-items:center;min-height:44px;padding:9px 18px;border-radius:999px;border:2px solid var(--plum);background:#fff;color:var(--plum);font-weight:700;font-size:15px;cursor:pointer;font-family:inherit}
.share-btns a:hover,.share-btns button:hover{background:var(--plum);color:#ffd166;text-decoration:none}
.share-status{font-size:14.5px;color:var(--jade);font-weight:700;margin:10px 0 0;min-height:1.2em}
.newsletter-form .nl-row{display:flex;gap:12px;flex-wrap:wrap;align-items:stretch}
.newsletter-form input[type=email]{flex:1 1 260px;width:auto}
.newsletter-form .nl-consent{display:flex;gap:10px;align-items:flex-start;font-weight:400;font-size:15px;margin:14px 0 6px}
.newsletter-form .nl-consent input{width:auto;margin-top:5px;transform:scale(1.25);accent-color:var(--jade)}
.newsletter-form .nl-privacy{font-size:13.5px;color:var(--muted);margin:6px 0 0}
.newsletter-status{font-weight:700;color:var(--jade);margin:12px 0 0;min-height:1.2em}
.nl-hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.steps{counter-reset:step;list-style:none;padding:0}
.steps li{counter-increment:step;position:relative;padding:14px 18px 14px 66px;background:#fff;border:2px solid #efe6f7;border-radius:16px;margin:12px 0;box-shadow:0 8px 20px rgba(42,20,84,.08)}
.steps li::before{content:counter(step);position:absolute;left:16px;top:14px;width:36px;height:36px;display:grid;place-items:center;background:linear-gradient(140deg,var(--red),var(--vermilion));color:#fff;font-weight:900;border-radius:50%}
.steps b{display:block;font-size:17.5px}
@media(max-width:820px){.hero{grid-template-columns:1fr;padding-top:22px}.hero h1{font-size:44px}.hero-img img.main{height:340px}.hero-img img.mini{left:6px;height:140px}.sticker.s2{right:6px}.photo-strip{grid-template-columns:1fr}.photo-strip img{height:200px}h1{font-size:36px}body{font-size:16px;overflow-x:clip}.banner img{height:190px}
.hwrap{gap:10px;padding:10px 14px}nav{margin-left:0;flex-wrap:nowrap;overflow-x:auto;-webkit-overflow-scrolling:touch;max-width:100%;padding-bottom:4px;scrollbar-width:none}nav::-webkit-scrollbar{display:none}nav a{white-space:nowrap;padding:8px 14px}
table{display:block;overflow-x:auto;-webkit-overflow-scrolling:touch}th,td{min-width:130px}
.btn-lg{width:100%;text-align:center}.hero .btn.ghost{width:100%;text-align:center;margin-top:10px}
.byline{border-radius:18px}.price{font-size:40px}.big{font-size:34px}main{padding:22px 16px 48px}}
@media(prefers-reduced-motion:reduce){.card,.btn{transition:none}.card:hover,.btn:hover{transform:none}.marquee-track{animation:none}.reveal{animation:none}html{scroll-behavior:auto}}
@media print{header,footer,.noprint,.marquee,.banner{display:none}body{background:#fff}}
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

OG = {"/":"og-haul-suitcase.jpg","/tools/":"og-huaqiangbei.jpg","/cities/":"og-shanghai-neon.jpg",
 "/categories/":"og-market-treasures.jpg","/policy/":"og-shanghai-neon.jpg","/blog/":"og-haul-suitcase.jpg",
 "/pricing/":"og-market-treasures.jpg"}
def og_for(slug):
    for k,v in OG.items():
        if slug==k or (k!="/" and slug.startswith(k)): return v
    return "og-haul-suitcase.jpg"


BANNERS = [
 ("/cities/shenzhen", "huaqiangbei", "Huaqiangbei electronics market, Shenzhen", "Shenzhen · Huaqiangbei"),
 ("/cities/", "shanghai-neon", "Neon shopping street in Shanghai at dusk", "City shopping guides"),
 ("/categories/", "market-treasures", "Colourful Chinese market stall with blind-box toys, silk and tea", "What to buy"),
 ("/tools/", "huaqiangbei", "Electronics market stalls glowing with gadgets", "Free planning tools"),
 ("/policy/", "shanghai-neon", "Shanghai shopping street glowing at dusk", "Policy, explained plainly"),
 ("/blog/", "haul-suitcase", "Open suitcase packed with a China shopping haul", "From the blog"),
 ("/field-guides/huaqiangbei", "huaqiangbei", "Huaqiangbei electronics market floors, Shenzhen", "Field guide · Huaqiangbei"),
 ("/field-guides/", "market-treasures", "Colourful Chinese market stall with blind-box toys, silk and tea", "Field guides"),
 ("/for-brands/", "shanghai-neon", "Shanghai shopping street glowing at dusk", "For brands"),
 ("/newsletter/", "haul-suitcase", "Open suitcase packed with a China shopping haul", "Newsletter"),
 ("/pricing/", "market-treasures", "Market treasures: toys, silk, tea and lanterns", "Pricing"),
]
OG_ALT = {"og-haul-suitcase.jpg":"Open suitcase packed with a China shopping haul",
 "og-huaqiangbei.jpg":"Huaqiangbei electronics market, Shenzhen",
 "og-market-treasures.jpg":"Colourful Chinese market stall with blind-box toys, silk and tea",
 "og-shanghai-neon.jpg":"Shanghai shopping street glowing with neon at dusk"}

def banner_for(slug):
    # Tool detail pages and pricing keep the tool / price cards in the
    # first screen: title, one line, then the thing itself.
    if slug.startswith("/tools/") and slug != "/tools/": return ""
    if slug == "/pricing/": return ""
    for prefix, img, alt, chip in BANNERS:
        if slug.startswith(prefix):
            return (f"<div class='banner'><img src='/assets/{img}.webp' "
              f"srcset='/assets/{img}-900.webp 900w, /assets/{img}.webp 1600w' "
              f"sizes='(max-width:900px) 100vw, 880px' alt='{alt}' fetchpriority='high'>"
              f"<span class='chip'>{chip}</span></div>")
    return ""

def newsletter_card():
    # Real opt-in form: POSTs to /api/newsletter/subscribe, stored in
    # KV with consent timestamp. The newsletter is planned, not
    # sending yet, and the copy says so.
    return ("<div class='card' style='border-top-color:var(--jade);background:linear-gradient(120deg,#d3f2e2,#fff 60%,#ffe9b8)'>"
      "<h3>The Haul Letter — join the waitlist</h3>"
      "<p>One email a month, planned: new instant-refund stores, dated price checks, city field notes and "
      "policy changes that affect shoppers. <strong>Not sending yet</strong> — join the waitlist and the first "
      "issue will go to your address. No spam, no list-selling, unsubscribe link in every email.</p>"
      "<form class='newsletter-form' novalidate>"
      "<div class='nl-row'><label class='nl-hp' aria-hidden='true'>Company<input name='company' tabindex='-1' autocomplete='off'></label>"
      "<input type='email' name='email' required autocomplete='email' placeholder='you@example.com' aria-label='Email address'>"
      "<button class='btn' type='submit'>Join the waitlist</button></div>"
      "<label class='nl-consent'><input type='checkbox' name='consent'>"
      "<span>Yes, email me The Haul Letter (monthly, planned) and waitlist updates from ChinaHaul.guide.</span></label>"
      "<p class='nl-privacy'>We store your email, consent time and signup page only to send the newsletter. "
      "See the <a href='/privacy/'>privacy policy</a>; unsubscribe any time via the link in an issue or "
      "<a href='mailto:hello@chinahaul.guide'>hello@chinahaul.guide</a>.</p>"
      "<p class='newsletter-status' aria-live='polite'></p></form></div>")

def share_block(p, url):
    # Share card copy: page headline + canonical URL, prefilled per network.
    import urllib.parse
    text = html.unescape(p["h1"]) + " — ChinaHaul.guide"
    q = urllib.parse.quote
    links = [("Share on X", f"https://twitter.com/intent/tweet?text={q(text)}&url={q(url)}"),
      ("Facebook", f"https://www.facebook.com/sharer/sharer.php?u={q(url)}"),
      ("WhatsApp", f"https://wa.me/?text={q(text + ' ' + url)}"),
      ("Telegram", f"https://t.me/share/url?url={q(url)}&text={q(text)}"),
      ("Email", f"mailto:?subject={q(text)}&body={q(text + chr(10) + url)}")]
    btns = "".join(f"<a href='{u}' target='_blank' rel='noopener'>{t}</a>" for t, u in links)
    return (f"<div class='share' data-share-url='{url}' data-share-text='{esc(text)}'>"
      "<h2>Share this guide</h2><div class='share-btns'>" + btns +
      "<button type='button' class='share-copy'>Copy link</button>"
      "<button type='button' class='share-native' hidden>Share…</button></div>"
      "<p class='share-status' aria-live='polite'></p></div>")

SHARE_PREFIXES = ("/blog/", "/field-guides/", "/cities/", "/categories/", "/policy/", "/tools/")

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
    newsletter = newsletter_card()
    if p["slug"] in ("/blog/","/field-guides/","/newsletter/"):
        p = dict(p); p["body"] = p["body"] + newsletter
    if p["slug"].startswith("/field-guides/"):
        p = dict(p); p["body"] = p["body"] + (
          "<div class='card' style='border-top-color:var(--gold);background:linear-gradient(120deg,#ffe9b8,#fff 60%,#fbd3e7)'>"
          "<span class='tag'>Haul Pass · $14.99 / 45 days</span><h3>Take the printable pack</h3>"
          "<p>This guide stays free. The Haul Pass premium pack adds printable field-guide checklists, "
          "one-day itinerary print sheets, a tax-refund form checklist with tracker template and a "
          "China-vs-home price-check worksheet — one payment, no auto-renewal, 14-day refund while unused.</p>"
          "<p><a class='btn' href='/pricing/'>See pricing</a> <a class='btn ghost' href='/pass/'>Preview the pack</a></p></div>")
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
    if p.get("howto"):
        # Steps are rendered visibly below (steps_html) so the schema
        # matches what a reader sees on the page.
        ld.append({"@context":"https://schema.org","@type":"HowTo",
          "name":html.unescape(p["h1"]),"description":html.unescape(p["desc"]),
          "inLanguage":"en","step":[{"@type":"HowToStep","position":i+1,"name":n,"text":t}
            for i,(n,t) in enumerate(p["howto"])]})
    if p["slug"]=="/pricing/":
        # Real offer only: $14.99 / 45 days, one payment. No ratings —
        # there are no reviews to aggregate.
        ld.append({"@context":"https://schema.org","@type":"Product",
          "name":"ChinaHaul Haul Pass — 45 days",
          "description":"Printable field-guide checklists, one-day itinerary print sheets, a tax-refund form checklist with tracker template, and a China-vs-home price-check worksheet. One payment, no auto-renewal, 14-day refund while unused.",
          "image":BASE+"/assets/"+og_for(p["slug"]),"url":url,
          "brand":{"@type":"Organization","name":"ChinaHaul.guide"},
          "offers":{"@type":"Offer","price":"14.99","priceCurrency":"USD",
            "availability":"https://schema.org/InStock","url":url,
            "seller":{"@type":"Organization","name":"ChinaHaul.guide","url":BASE+"/"}}})
    if p["slug"]=="/":
        ld.append({"@context":"https://schema.org","@type":"Organization",
          "name":"ChinaHaul.guide","url":BASE+"/",
          "logo":BASE+"/assets/logo.svg","email":"hello@chinahaul.guide",
          "description":"Independent English-language guide to shopping in China: dated prices, policy explainers and free planning tools. Not affiliated with the Chinese government or any brand or retailer named on the site."})
    steps_html = ""
    if p.get("howto"):
        steps_html = ("<h2>Step by step</h2><ol class='steps'>" + "".join(
          f"<li><b>{esc(n)}</b>{esc(t)}</li>" for n,t in p["howto"]) + "</ol>")
    share_html = share_block(p, url) if p["slug"].startswith(SHARE_PREFIXES) else ""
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
      f"<span>Prices &amp; policies checked {PRICE_CHECKED}</span></div>")
    tldr = f"<div class='tldr'><b>The short answer</b>{p['sub']}</div>"
    disclosure = ("<div class='disclosure'><strong>Disclosure:</strong> ChinaHaul.guide is an independent "
      "guide, not affiliated with the Chinese government or any brand or retailer named here. "
      "No affiliate links are live yet; when they are added they will be labelled and will not change our rankings "
      "(see <a href='/affiliate-disclosure/'>affiliate disclosure</a> and <a href='/editorial-policy/'>editorial policy</a>). "
      "Prices and policies change — verify before you travel or buy.</div>")
    newsletter = newsletter_card()
    if p["slug"] in ("/blog/","/field-guides/"):
        p = dict(p); p["body"] = p["body"] + newsletter
    if p["slug"]=="/":
        head = ("<div class='hero reveal'><div><p class='kicker'>The independent China shopping guide</p>"
          f"<h1>{esc(p['h1']).replace('China haul', chr(60)+'span class='+chr(34)+'hl'+chr(34)+chr(62)+'China haul'+chr(60)+'/span'+chr(62))}</h1><p class='sub'>{p['sub']}</p>"
          "<p><a class='btn btn-lg' href='/tools/china-tax-refund-calculator/'>Calculate your tax refund →</a> "
          "<a class='btn ghost' href='/cities/'>Browse city guides</a></p>"
          "<p class='cta-micro'><strong>Free · no sign-up · runs in your browser.</strong> "
          "Trip coming up? The printable pack is the <a href='/pricing/'>Haul Pass — $14.99 for 45 days</a>, "
          "one payment, no auto-renewal.</p>"
          "<p><span class='seal' aria-hidden='true'>\u8d2d</span><strong>Free tools, dated prices, official sources.</strong> "
          "No affiliate links live yet — rankings stay honest.</p></div>"
          "<div class='hero-img'><span class='sticker s1'>~9% tax back</span>"
          "<img class='main' src='/assets/haul-suitcase.webp' srcset='/assets/haul-suitcase-900.webp 900w, /assets/haul-suitcase.webp 1600w' "
          "sizes='(max-width:820px) 100vw, 560px' alt='Open suitcase overflowing with a China shopping haul: drone, gimbal, smart glasses, blind-box toys, skincare, silk and sneakers on vermilion' fetchpriority='high'>"
          "<img class='mini' src='/assets/huaqiangbei-900.webp' alt='Neon-lit electronics market aisle in Shenzhen'>"
          "<span class='sticker s2'>Empty suitcase in. Full suitcase out.</span></div></div>"
          "<div class='marquee' aria-hidden='true'><div class='marquee-track'>"
          + "".join(f"<span>{x}</span>" for x in ["DJI gimbals \u2726","AI glasses \u2726","Blind boxes \u2726","C-beauty \u2726","Huaqiangbei \u2726","Silk &amp; tea \u2726","Sneakers \u2726","Tax refund ~9% \u2726","Visa-free 49 countries \u2726"]*2)
          + "</div></div>")
        stats = ("<div class='stats'>"
          "<div><div class='n'>49</div><div class='l'>countries with 30-day visa-free entry, to 31 Dec 2028</div></div>"
          "<div><div class='n'>~9%</div><div class='l'>typical net tax refund on most goods, from a ¥200 basket</div></div>"
          "<div><div class='n'>22.91M</div><div class='l'>foreign entries in H1 2026, +20.4% (official, reported)</div></div>"
          "<div><div class='n'>¥2,399</div><div class='l'>DJI Osmo Pocket 3 in China vs US$439 in the US (checked 11 Sep 2026)</div></div></div>")
        strip = ("<div class='photo-strip'>"
          "<figure><img src='/assets/shanghai-neon-900.webp' alt='Shanghai shopping street glowing with neon at dusk' loading='lazy' decoding='async'><figcaption>Shanghai after dark</figcaption></figure>"
          "<figure><img src='/assets/huaqiangbei-900.webp' alt='Huaqiangbei electronics market, Shenzhen' loading='lazy' decoding='async'><figcaption>Huaqiangbei, Shenzhen</figcaption></figure>"
          "<figure><img src='/assets/market-treasures-900.webp' alt='Market stall with blind-box toys, silk, tea and lanterns' loading='lazy' decoding='async'><figcaption>Market treasures</figcaption></figure></div>")
        trust = ("<div class='trust-strip'><span><b>Independent guide</b> — not affiliated with the Chinese "
          "government or any brand named here</span>"
          "<span><b>Dated figures</b> — official statistic, price check or labelled estimate, "
          "per our <a href='/editorial-policy/'>editorial policy</a></span>"
          "<span><b>No affiliate links live yet</b> — see <a href='/affiliate-disclosure/'>disclosure</a></span>"
          "<span><b>Corrections welcome</b> — <a href='mailto:hello@chinahaul.guide'>hello@chinahaul.guide</a></span></div>")
        main_html = head + trust + byline + stats + strip + p["body"] + newsletter + faq_html + disclosure
    else:
        main_html = (crumb + banner_for(p["slug"]) + f"<h1>{esc(p['h1'])}</h1>" + byline + tldr + p["body"]
                     + steps_html + faq_html + share_html + disclosure)
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(p['title'])}</title><meta name="description" content="{esc(p['desc'])}">
<link rel="canonical" href="{url}"><meta name="robots" content="index, follow">
<meta property="og:title" content="{esc(p['title'])}"><meta property="og:description" content="{esc(p['desc'])}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}">
<meta property="og:image" content="{og}"><meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630"><meta property="og:image:alt" content="{esc(OG_ALT.get(og_for(p['slug']),'ChinaHaul.guide'))}">
<meta property="og:site_name" content="ChinaHaul.guide"><meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(p['title'])}">
<meta name="twitter:description" content="{esc(p['desc'])}"><meta name="twitter:image" content="{og}">
<meta name="twitter:image:alt" content="{esc(OG_ALT.get(og_for(p['slug']),'ChinaHaul.guide'))}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/style.css">
<link rel="manifest" href="/manifest.json">
{ANALYTICS}<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body>
<header><div class="hwrap"><a class="logo" href="/">China<span>Haul</span>.guide</a><nav>{nav}<span id="account-slot"></span></nav></div></header>
<main{wide}>{main_html}
<p class="updated">Last updated {UPDATED}. Prices and policies change — check the official source before you rely on a figure.</p>
</main>{footer_html()}<script src="/assets/account.js" defer></script><script src="/assets/newsletter.js" defer></script><script src="/assets/share.js" defer></script></body></html>"""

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
<li>The 45-day Haul Pass ($14.99, one payment, no auto-renewal) is described on the <a href="/pricing/">pricing page</a>; checkout is live. Consults remain planned.</li>
</ul>
<p>Questions: hello@chinahaul.guide. See also our <a href="/editorial-policy/">editorial policy</a>.</p>
"""),
]

def main():
    pages = CORE + POLICY + CITIES + CATEGORIES + BLOG + FIELD + TRUST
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
    import glob as _g
    for _f in _g.glob(os.path.join(ROOT,"assets-src","opt","*.webp")) + _g.glob(os.path.join(ROOT,"assets-src","opt","og-*.jpg")):
        shutil.copy(_f, os.path.join(SITE,"assets",os.path.basename(_f)))
    og_titles = {"og-home.svg":("ChinaHaul.guide","The China haul, planned properly"),
      "og-tools.svg":("Free tools","Tax refund calculator · checklist · visa checker"),
      "og-cities.svg":("City shopping guides","Shanghai · Shenzhen · Guangzhou · Beijing"),
      "og-categories.svg":("What to buy in China","Electronics · C-beauty · fashion · collectibles"),
      "og-policy.svg":("Policy explained","Visa-free entry · tax refunds · payments"),
      "og-blog.svg":("China haul blog","Long-tail guides for shoppers"),
      "og-pricing.svg":("Pricing","Free guides · Haul Pass $14.99 / 45 days")}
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
    # Account + premium pack pages: noindex, excluded from sitemap.
    account_body = """
<div id="account-box"><p>Checking your sign-in…</p></div>
<script>
(function(){
  var box=document.getElementById('account-box');
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  var params=new URLSearchParams(location.search);
  function render(me,cfg){
    if(me&&me.signedIn){
      var until=me.pass_until_iso?me.pass_until_iso.slice(0,10):'';
      box.innerHTML='<div class="card"><h3>'+esc(me.name||me.email)+'</h3>'
        +'<p>'+esc(me.email)+'</p>'
        +'<p><strong>Plan:</strong> '+(me.plan==='haul-pass'
            ?'Haul Pass — active to '+until+' ('+me.pass_days_left+' days left, no auto-renewal)'
            :'Free — all guides and tools, no account needed')+'</p>'
        +(me.plan==='haul-pass'
            ?'<p><a class="btn" href="/pass/">Open the premium pack</a></p>'
            :'<p><a class="btn" href="/pricing/">Get the Haul Pass — $14.99 / 45 days</a></p>')
        +'<p><a href="/api/auth/logout">Sign out</a></p></div>';
    }else if(cfg&&cfg.sign_in_ready){
      box.innerHTML='<div class="card"><h3>Sign in</h3><p>Sign in with Google to buy the Haul Pass ($14.99, 45 days, one payment, no auto-renewal) and open the premium pack. Guides and tools need no account.</p>'
        +'<p><a class="btn" href="/api/auth/google/start?returnTo=/account/">Sign in with Google</a></p></div>';
    }else{
      box.innerHTML='<div class="card"><h3>Sign-in is temporarily unavailable</h3><p>Google sign-in is temporarily unavailable, so Haul Pass checkout ($14.99, 45 days, one payment, no auto-renewal) cannot be completed right now. Nothing has been charged, and every guide and tool on this site is free without an account. Please try again later or email hello@chinahaul.guide.</p>'
        +'<p><a class="btn" href="/pricing/">See pricing</a> <a class="btn ghost" href="/tools/">Use the free tools</a></p></div>';
    }
  }
  Promise.all([
    fetch('/api/auth/config').then(function(r){return r.json();}).catch(function(){return{};}),
    fetch('/api/auth/me').then(function(r){return r.ok?r.json():null;}).catch(function(){return null;})
  ]).then(function(res){
    var cfg=res[0],me=res[1];
    if(params.get('waffo_success')&&me&&me.signedIn){
      box.innerHTML='<p>Payment received — confirming your Haul Pass…</p>';
      fetch('/api/pay/reconcile').then(function(){return fetch('/api/auth/me');})
        .then(function(r){return r.ok?r.json():me;})
        .then(function(me2){render(me2,cfg);
          if(me2&&me2.plan!=='haul-pass'){box.innerHTML+='<p class="note">If you just paid and the pass is not showing yet, the payment confirmation may still be in flight — reload in a minute, or email hello@chinahaul.guide with your order id.</p>';}});
    }else{render(me,cfg);}
  });
})();
</script>
"""
    pass_body = """
<div id="pass-box"><p>Checking your Haul Pass…</p></div>
<script>
(function(){
  var box=document.getElementById('pass-box');
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  var teaser='<div class="card"><span class="tag">Haul Pass · $14.99 / 45 days</span>'
    +'<h3>The premium pack</h3><ul>'
    +'<li>Printable field-guide checklists (Huaqiangbei, Yiwu, Guangzhou, silk/pearl/jade checks)</li>'
    +'<li>One-day itinerary print sheets for six cities</li>'
    +'<li>Tax-refund form checklist and tracker template</li>'
    +'<li>China-vs-home price-check worksheet</li></ul>'
    +'<p>One payment, no auto-renewal, 14-day refund while unused. All published guides and tools stay free.</p>'
    +'<p><a class="btn" href="/pricing/">See pricing</a> <a class="btn ghost" href="/account/">Sign in</a></p></div>';
  fetch('/api/pass/content').then(function(r){return r.json().then(function(d){return{ok:r.ok,d:d};});})
  .then(function(res){
    if(res.ok&&res.d.pack){
      var html='<p><strong>Haul Pass active</strong> to '+esc((res.d.pass_until_iso||'').slice(0,10))
        +' ('+res.d.pass_days_left+' days left, no auto-renewal).</p>';
      res.d.pack.sections.forEach(function(sec){
        html+='<div class="card"><h3>'+esc(sec.title)+'</h3><ul class="checklist">'
          +sec.items.map(function(i){return '<li><input type="checkbox">'+esc(i)+'</li>';}).join('')
          +'</ul></div>';
      });
      html+='<p class="noprint"><button class="btn" onclick="window.print()">Print the pack</button></p>';
      box.innerHTML=html;
    }else{box.innerHTML=teaser;}
  }).catch(function(){box.innerHTML=teaser;});
})();
</script>
"""
    for slug,title,desc,h1,sub,body in [
      ("/account/","Your account — ChinaHaul.guide","Sign in with Google, see your plan and Haul Pass expiry.","Your account","Plan, expiry and premium pack in one place.",account_body),
      ("/pass/","Haul Pass premium pack — ChinaHaul.guide","Printable checklists, itinerary sheets, refund tracker and price worksheet for Haul Pass holders.","Haul Pass premium pack","$14.99 for 45 days, one payment, no auto-renewal.",pass_body)]:
        pg=dict(slug=slug,title=title,desc=desc,h1=h1,sub=sub,body=body,
                crumb=[("Home","/"),(h1,"")])
        d=os.path.join(SITE,slug.strip("/")); os.makedirs(d,exist_ok=True)
        open(os.path.join(d,"index.html"),"w").write(page(pg).replace(
          'content="index, follow"','content="noindex, follow"').replace(
          f'<link rel="canonical" href="{BASE}{slug}">',''))
    # Pages Functions + config + frontend account script + manifest.
    # Source lives at repo root because site/ is rebuilt from scratch.
    if os.path.isdir(os.path.join(ROOT,"functions")):
        shutil.copytree(os.path.join(ROOT,"functions"),os.path.join(SITE,"functions"))
    for src,dst in [(os.path.join(ROOT,"wrangler.toml"),os.path.join(SITE,"wrangler.toml")),
                    (os.path.join(ROOT,"static_extra","account.js"),os.path.join(SITE,"assets","account.js")),
                    (os.path.join(ROOT,"static_extra","newsletter.js"),os.path.join(SITE,"assets","newsletter.js")),
                    (os.path.join(ROOT,"static_extra","share.js"),os.path.join(SITE,"assets","share.js")),
                    (os.path.join(ROOT,"static_extra","manifest.json"),os.path.join(SITE,"manifest.json")),
                    (os.path.join(ROOT,"static_extra","favicon.ico"),os.path.join(SITE,"favicon.ico")),
                    (os.path.join(ROOT,"static_extra","favicon.png"),os.path.join(SITE,"favicon.png")),
                    (os.path.join(ROOT,"static_extra","apple-touch-icon.png"),os.path.join(SITE,"apple-touch-icon.png"))]:
        if os.path.isfile(src): shutil.copy(src,dst)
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
