#!/usr/bin/env python3
"""Sinh các trang HTML của store.noivuduc.com từ khung chung. Chạy: python3 build.py"""
import html as _html
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).parent
# Lấy chuỗi tiếng Anh từ assets/site.js để điền sẵn vào HTML (cho máy tìm kiếm và khi tắt JS).
_JS = """
const vm = require('vm'), fs = require('fs');
const code = fs.readFileSync(process.argv[1], 'utf8');
const ctx = { document: { addEventListener() {} }, navigator: {}, localStorage: {}, location: {}, URLSearchParams };
console.log(JSON.stringify(vm.runInNewContext(code + ';STR', ctx).en));
"""
EN = json.loads(subprocess.check_output(["node", "-e", _JS, str(ROOT / "assets/site.js")]))


def fill(html):
    def rep(m):
        v = EN.get(m.group(2))
        if not isinstance(v, str):
            raise SystemExit(f"thiếu chuỗi: {m.group(2)}")
        return m.group(1) + _html.escape(v, quote=False) + m.group(3)
    return re.sub(r'(data-i18n="(\w+)"[^>]*>)(</)', rep, html)
SITE = "https://store.noivuduc.com"
DMG = "https://github.com/noivuduc/applock-releases/releases/download/v1.2.1/AppLock-1.2.1.dmg"
BUY = "https://buy.polar.sh/polar_cl_5lF2OUSlJgv3lxVvGRRo73DZfQf9AcK5XVZJH17jL31"
MAIL = "support@noivuduc.com"
PAGES = []
EXT = ('<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
       'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg>')


def side(current):
    def item(href, key, view=None, cur=False):
        attrs = f' data-view="{view}"' if view else ""
        if cur:
            attrs += ' aria-current="page"'
        return f'<a href="{href}"{attrs}><span class="dot"></span><span data-i18n="{key}"></span></a>'
    browse = "\n".join([
        item("/", "discover", "all" if current == "home" else None),
        item("/?p=mac", "mac", "mac" if current == "home" else None, current == "app"),
        item("/?p=ios", "ios", "ios" if current == "home" else None),
        item("/?p=direct", "direct", "direct" if current == "home" else None),
    ])
    return f'''<aside class="side">
<a class="brand" href="/"><span class="mark" aria-hidden="true">N</span>Noi Vu Duc Apps</a>
<nav class="nav" data-i18n-label="browse" aria-label="Browse">
{browse}
</nav>
<nav class="nav" data-i18n-label="help" aria-label="Help">
{item("/support/", "support", None, current == "support")}
<a href="https://polar.sh/applock/portal" data-portal><span class="dot"></span><span data-i18n="manage"></span><span class="ext">{EXT}</span></a>
</nav>
<div class="lang">
<span class="muted" style="font-size:12px" data-i18n="language"></span>
<div class="seg" role="group" data-i18n-label="language" aria-label="Language">
<button type="button" data-lang="en" aria-pressed="false" lang="en" aria-label="English"><span class="long">English</span><span class="short" aria-hidden="true">EN</span></button>
<button type="button" data-lang="vi" aria-pressed="false" lang="vi" aria-label="Tiếng Việt"><span class="long">Tiếng Việt</span><span class="short" aria-hidden="true">VI</span></button>
</div>
</div>
</aside>'''


FOOT = f'''<footer class="foot">
<span>© 2026 Noi Vu Duc</span>
<a href="/support/" data-i18n="support"></a>
<a href="/guides/block-apps-on-mac/" data-href-en="/guides/block-apps-on-mac/" data-href-vi="/vi/chan-ung-dung-tren-mac/" data-i18n="guide"></a>
<a href="https://polar.sh/applock/portal" data-portal><span data-i18n="manage"></span> ↗</a>
<a href="/privacy/" data-i18n="privacy"></a>
<a href="/terms/" data-i18n="terms"></a>
<a href="mailto:{MAIL}">{MAIL}</a>
<span class="coord">18.34°N 105.90°E</span>
</footer>'''


def page(path, title_key, title_en, desc, current, body, extra_head="", lang="en", sitemap=True, fixed_lang=False):
    if sitemap:
        PAGES.append(path)
    tspan = f'<span hidden data-i18n-title="{title_key}"></span>\n' if title_key else ""
    html = f'''<!doctype html>
<html lang="{lang}"{" data-fixed-lang" if fixed_lang else ""}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_en} · Noi Vu Duc Apps</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:title" content="{title_en}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/assets/applock.png">
<meta name="theme-color" content="#F3F3F0" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111214" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/assets/mark.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=Geist+Mono:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/assets/style.css">
<script src="/assets/site.js" defer></script>
{extra_head}</head>
<body>
{tspan}<div class="shell">
{side(current)}
<main class="main" id="main">
{body}
{FOOT}
</main>
</div>
</body>
</html>
'''
    out = ROOT / path.strip("/") / "index.html" if path != "/404.html" else ROOT / "404.html"
    if path == "/":
        out = ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(fill(html))
    print("wrote", out.relative_to(ROOT))


def t(key, tag="span", cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-i18n="{key}"></{tag}>'


HOME = f'''<h1 class="h1" id="view-title" data-i18n="discover"></h1>
<article class="feature" id="featured" aria-labelledby="ft">
<div class="art">
<img src="/assets/applock.png" alt="" width="132" height="132">
<p class="big" data-i18n="ftTitle"></p>
</div>
<div class="bar">
<div style="flex:1 1 360px;min-width:0">
<div class="eyebrow" data-i18n="eyebrow"></div>
<h2 id="ft" style="font-size:24px;font-weight:700;margin:4px 0">AppLock</h2>
<p class="muted" style="max-width:56ch" data-i18n="ftBody"></p>
</div>
<div style="display:flex;gap:12px;flex-wrap:wrap">
<a class="btn" href="/applock/"><span data-i18n="buy"></span></a>
</div>
</div>
</article>
<section class="section" aria-labelledby="all">
<div style="display:flex;align-items:baseline;justify-content:space-between;gap:12px">
<h2 class="h2" id="all" data-i18n="allApps"></h2>
<span class="muted mono" style="font-size:13px" id="app-count"></span>
</div>
<div class="rows" id="app-list"><a class="row" href="/applock/"><img src="/assets/applock.png" alt="" width="64" height="64"><span class="txt"><span class="nm">AppLock</span><span class="sub">Time-locked app blocker</span><span class="meta">macOS · Direct download</span></span><span class="pill">$2</span></a></div>
<p class="empty" id="app-empty" hidden data-i18n="none"></p>
</section>
<section class="section" aria-labelledby="why">
<h2 class="h2" id="why" data-i18n="whyTitle"></h2>
<div class="grid3">
<div class="card">{t("w1h", "h3")}{t("w1p", "p")}</div>
<div class="card">{t("w2h", "h3")}{t("w2p", "p")}</div>
<div class="card">{t("w3h", "h3")}{t("w3p", "p")}</div>
</div>
</section>'''

DL_ICON = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
           'stroke-linejoin="round" aria-hidden="true"><path d="M12 4v12"/><path d="m7 11 5 5 5-5"/><path d="M5 20h14"/></svg>')


def stat(k, v, n, vkey=None):
    vv = f'<dd data-i18n="{vkey}"></dd>' if vkey else f"<dd>{v}</dd>"
    nn = f'<dd data-i18n="{n}"></dd>' if n else "<dd>&nbsp;</dd>"
    return f'<div><dt data-i18n="{k}"></dt>{vv}{nn}</div>'


def kv(k, v=None, vkey=None):
    vv = f'<dd data-i18n="{vkey}"></dd>' if vkey else f"<dd>{v}</dd>"
    return f'<div><dt data-i18n="{k}"></dt>{vv}</div>'


APP = f'''<section class="hero" aria-labelledby="name">
<img src="/assets/applock.png" alt="AppLock" width="152" height="152">
<div class="info">
<h1 id="name">AppLock</h1>
<p class="tag" data-i18n="tag"></p>
<a href="/" style="font-size:14px;text-decoration:none">Noi Vu Duc</a>
<div class="cta">
<a class="btn" href="{BUY}"><span data-i18n="buy"></span></a>
<a class="link" href="{DMG}">{DL_ICON}<span data-i18n="download"></span></a>
</div>
<p class="muted" style="font-size:13px;margin-top:4px"><span data-i18n="note"></span> <span data-i18n="bought"></span> <a href="https://polar.sh/applock/portal" data-portal><span data-i18n="manage"></span> ↗</a></p>
</div>
</section>
<dl class="stats">
{stat("sPrice", "$2", "sPriceN")}
{stat("sReq", "macOS 14", "sReqN")}
<div><dt data-i18n="sSize"></dt><dd data-i18n="sizeV"></dd><dd>DMG</dd></div>
{stat("sLang", "EN · VI", "sLangN")}
{stat("sLic", "3", "sLicN")}
</dl>
<div class="cols">
<div class="wide">
<section class="section" aria-labelledby="about">
<h2 class="h2" id="about" data-i18n="about"></h2>
<p class="lead" data-i18n="about1"></p>
</section>
<section class="section" aria-labelledby="how">
<h3 class="h3" id="how" data-i18n="howH"></h3>
<ol class="steps">
<li><span class="num" aria-hidden="true">1</span><strong data-i18n="st1h"></strong><span data-i18n="st1p"></span></li>
<li><span class="num" aria-hidden="true">2</span><strong data-i18n="st2h"></strong><span data-i18n="st2p"></span></li>
<li><span class="num" aria-hidden="true">3</span><strong data-i18n="st3h"></strong><span data-i18n="st3p"></span></li>
</ol>
</section>
<div class="pair">
<section class="section" aria-labelledby="hard">
<h3 class="h3" id="hard" data-i18n="hardH"></h3>
<ul class="ticks"><li data-i18n="h1"></li><li data-i18n="h2"></li><li data-i18n="h3"></li><li data-i18n="h4"></li><li data-i18n="h5"></li></ul>
</section>
<section class="section" aria-labelledby="daily">
<h3 class="h3" id="daily" data-i18n="dailyH"></h3>
<ul class="ticks"><li data-i18n="d1"></li><li data-i18n="d2"></li><li data-i18n="d3"></li><li data-i18n="d4"></li></ul>
</section>
</div>
<p class="limit"><strong data-i18n="limitH"></strong> <span data-i18n="limitP"></span></p>
<section class="section" aria-labelledby="new">
<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:8px">
<h2 class="h2" id="new" data-i18n="whatsNew"></h2>
<span class="muted mono" style="font-size:13px" data-i18n="ver"></span>
</div>
<p data-i18n="first"></p>
<a href="https://github.com/noivuduc/applock-releases/releases" style="font-size:14px"><span data-i18n="allReleases"></span> ↗</a>
</section>
<section class="section" aria-labelledby="priv">
<h2 class="h2" id="priv" data-i18n="privH"></h2>
<div class="grid3">
<div class="card">{t("noData", "h3")}{t("noDataP", "p")}</div>
<div class="card">{t("adminH", "h3")}{t("adminP", "p")}</div>
</div>
</section>
<section class="section" aria-labelledby="info">
<h2 class="h2" id="info" data-i18n="info"></h2>
<dl class="kv">
{kv("iDev", "Noi Vu Duc")}
{kv("iCat", vkey="iCatV")}
{kv("iCompat", vkey="iCompatV")}
{kv("sLang", vkey="sLangN")}
{kv("sPrice", vkey="iPriceV")}
{kv("iPay", "Polar")}
{kv("iSec", vkey="iSecV")}
{kv("iUpd", vkey="iUpdV")}
</dl>
<div class="links"><a href="/support/" data-i18n="support"></a><a href="/privacy/" data-i18n="privacy"></a><a href="/terms/" data-i18n="terms"></a><a href="mailto:{MAIL}">{MAIL}</a></div>
</section>
</div>
</div>'''


def qa(i):
    return f'<details{" open" if i == 1 else ""}><summary data-i18n="q{i}"></summary><p data-i18n="a{i}"></p></details>'


SUPPORT = f'''<div class="section" style="gap:6px">
<h1 class="h1" data-i18n="support"></h1>
<p class="muted" style="max-width:60ch" data-i18n="supLead"></p>
</div>
<div class="grid3">
<section class="card" style="padding:24px;gap:10px" aria-labelledby="mg">
<h2 id="mg" style="font-size:18px;font-weight:600" data-i18n="manage"></h2>
<p style="flex:1" data-i18n="manageP"></p>
<a class="btn" style="align-self:flex-start" href="https://polar.sh/applock/portal" data-portal><span data-i18n="openPurchases"></span> ↗</a>
</section>
<section class="card" style="padding:24px;gap:10px" aria-labelledby="ct">
<h2 id="ct" style="font-size:18px;font-weight:600" data-i18n="contact"></h2>
<p style="flex:1" data-i18n="contactP"></p>
<a class="btn soft" style="align-self:flex-start" href="mailto:{MAIL}">{MAIL}</a>
</section>
</div>
<section class="section faq" aria-labelledby="faq">
<h2 class="h2" id="faq" data-i18n="faq"></h2>
<div>{"".join(qa(i) for i in range(1, 7))}</div>
</section>'''

PRIVACY = f'''<div class="section prose" style="gap:6px">
<h1 class="h1" data-i18n="pTitle"></h1>
<p class="muted" data-i18n="pLead"></p>
</div>
{"".join(f'<section class="section prose"><h2 class="h2" data-i18n="{h}"></h2><p data-i18n="{p}"></p></section>' for h, p in [("pSiteH","pSite"),("pBuyH","pBuy"),("pAppH","pApp"),("pMailH","pMail")])}
<p class="muted" style="font-size:13px"><span data-i18n="pUpdated"></span> · <a href="mailto:{MAIL}">{MAIL}</a></p>'''

TERMS = f'''<div class="section prose" style="gap:6px">
<h1 class="h1" data-i18n="tTitle"></h1>
<p class="muted" data-i18n="tLead"></p>
</div>
{"".join(f'<section class="section prose"><h2 class="h2" data-i18n="{h}"></h2><p data-i18n="{p}"></p></section>' for h, p in [('tUseH', 'tUse'), ('tLockH', 'tLock'), ('tRiskH', 'tRisk'), ('tSvcH', 'tSvc'), ('tLicH', 'tLic'), ('tPayH', 'tPay'), ('tUpdH', 'tUpd'), ('tWarrH', 'tWarr'), ('tChgH', 'tChg')])}
<p class="muted" style="font-size:13px"><span data-i18n="tUpdated"></span> · <a href="mailto:{MAIL}">{MAIL}</a></p>'''

NOTFOUND = '''<div class="section" style="gap:10px;padding:48px 0">
<h1 class="h1" data-i18n="nfTitle"></h1>
<p class="muted" data-i18n="nfBody"></p>
<a class="btn" style="align-self:flex-start" href="/"><span data-i18n="nfBack"></span></a>
</div>'''


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>\n"


AUTHOR = {"@type": "Person", "name": "Noi Vu Duc", "url": SITE + "/"}
LD_HOME = ld({"@context": "https://schema.org", "@type": "WebSite", "name": "Noi Vu Duc Apps", "url": SITE + "/"})
LD_APP = ld({
    "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "AppLock",
    "description": "Lock apps on your Mac for a set time, from 1 minute to 30 days. No early exits.",
    "url": SITE + "/applock/", "image": SITE + "/assets/applock.png",
    "applicationCategory": "UtilitiesApplication", "operatingSystem": "macOS 14 or later",
    "softwareVersion": "1.2.1", "downloadUrl": DMG, "fileSize": "4.3 MB", "inLanguage": ["en", "vi"],
    "author": AUTHOR,
    "offers": {"@type": "Offer", "price": "2.00", "priceCurrency": "USD", "url": BUY},
})

LASTMOD = "2026-12-30"
GUIDE_EN, GUIDE_VI = "/guides/block-apps-on-mac/", "/vi/chan-ung-dung-tren-mac/"
ALT = (f'<link rel="alternate" hreflang="en" href="{SITE}{GUIDE_EN}">\n'
       f'<link rel="alternate" hreflang="vi" href="{SITE}{GUIDE_VI}">\n'
       f'<link rel="alternate" hreflang="x-default" href="{SITE}{GUIDE_EN}">\n')


def guide_ld(title, lang, path):
    return ld({"@context": "https://schema.org", "@type": "Article", "headline": title, "inLanguage": lang,
               "datePublished": LASTMOD, "dateModified": LASTMOD, "author": AUTHOR,
               "mainEntityOfPage": SITE + path, "image": SITE + "/assets/applock.png"})


def table(head, rows):
    th = "".join(f'<th scope="col">{h}</th>' for h in head)
    body = "".join("<tr>" + f'<th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f'<div class="tblwrap"><table class="cmp"><thead><tr><td></td>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def guide(g):
    secs = "".join(f'<section class="section prose"><h2 class="h2">{h}</h2>{b}</section>' for h, b in g["sections"])
    picks = "".join(f"<li>{x}</li>" for x in g["picks"])
    return (f'<article class="guide" lang="{g["lang"]}">\n'
            f'<div class="section prose" style="gap:8px">\n<h1 class="h1">{g["title"]}</h1>\n'
            f'<p class="lead">{g["lead"]}</p>\n'
            f'<p class="muted" style="font-size:13px">{g["updated"]} · {g["other"]}</p>\n</div>\n'
            f'{secs}\n'
            f'<section class="section"><h2 class="h2">{g["tblH"]}</h2>{table(g["tblHead"], g["tblRows"])}</section>\n'
            f'<section class="section prose"><h2 class="h2">{g["pickH"]}</h2><ul>{picks}</ul></section>\n'
            f'<section class="section prose card" style="padding:24px;gap:10px">\n'
            f'<h2 style="font-size:18px;font-weight:600">{g["ctaH"]}</h2>\n<p>{g["ctaP"]}</p>\n'
            f'<div style="display:flex;gap:12px;flex-wrap:wrap;align-items:center">'
            f'<a class="btn" href="{BUY}">{g["ctaBuy"]}</a><a href="/applock/">{g["ctaMore"]}</a></div>\n'
            f'</section>\n</article>')


EN_GUIDE = guide({
    "lang": "en",
    "title": "How to block apps on a Mac for a set time",
    "lead": "You want Steam or Discord gone for the next three hours, and you don’t want to be able to change your mind. "
            "Here are four ways to do it on macOS, and what each one can and can’t do.",
    "updated": "Updated Dec 30, 2026",
    "other": f'<a href="{GUIDE_VI}" lang="vi">Đọc bằng tiếng Việt</a>',
    "sections": [
        ("1. Screen Time (built into macOS)",
         "<p>Open System Settings → Screen Time → App Limits. A limit is a daily time budget for an app or category. "
         "Downtime blocks apps on a schedule.</p>"
         "<p>When a limit runs out, macOS offers to ignore it. Turn on “Block at End of Limit” and set a Screen Time passcode, "
         "and ignoring the limit then needs the passcode. That holds only if someone else keeps the passcode.</p>"
         "<p>Screen Time is free and also limits websites in Safari. It has no “lock this for the next three hours” button.</p>"),
        ("2. SelfControl",
         "<p>SelfControl is free and open source. It blocks websites and mail servers until the timer ends, "
         "even if you restart the Mac or delete the app.</p>"
         "<p>It doesn’t block apps. A game or a chat app that you open keeps working.</p>"),
        ("3. Cold Turkey Blocker",
         "<p>The free version blocks websites. App blocking, schedules and locked blocks are in the paid Pro version, "
         "sold as a one-time purchase. Website blocking uses a browser extension in each browser.</p>"),
        ("4. AppLock",
         "<p>AppLock is the app we make. It blocks apps and websites. Websites are blocked by domain through the system, "
         "so it works in every browser without an extension, but not when a browser uses its own secure DNS or a VPN is on.</p>"
         "<ul><li>Pick apps, or a group such as Games or Social, and a duration from 1 minute to 30 days.</li>"
         "<li>The lock starts at once. If you want a buffer, turn on a 5-minute wait in Settings and cancel during it.</li>"
         "<li>A background service closes a locked app every time it opens. Apps already open get 30 seconds to save. "
         "There is no unlock button and no way to end a lock early; you can only extend it.</li>"
         "<li>Daily limits give a group a set number of minutes per day, counted while its apps are open; when time is up they stay closed until 0:00.</li>"
         "<li>Loosening a schedule or a daily limit takes effect after 24 hours. You can’t uninstall AppLock while a lock, schedule or limit is active.</li></ul>"
         "<p>It needs macOS 14 or later and costs $2, once.</p>"),
    ],
    "tblH": "At a glance",
    "tblHead": ["Screen Time", "SelfControl", "Cold Turkey", "AppLock"],
    "tblRows": [
        ["Blocks apps", "Yes", "No", "Pro only", "Yes"],
        ["Blocks websites", "Yes (Safari)", "Yes", "Yes", "Yes (not with a browser’s secure DNS or a VPN)"],
        ["Can’t be ended early", "Only if someone else has the passcode", "Yes", "Pro, with a lock", "Yes"],
        ["Lock for a set time from now", "No", "Yes", "Yes", "Yes"],
        ["Price", "Free", "Free", "Free; Pro is a one-time purchase", "$2, one-time"],
    ],
    "pickH": "Which one to pick",
    "picks": ["Only websites: SelfControl.",
              "Apps and websites in one tool, and the Pro price is fine: Cold Turkey Pro.",
              "Apps and websites, with no way out until the timer ends, for $2: AppLock.",
              "Someone else sets the limits and keeps the passcode: Screen Time."],
    "ctaH": "Try AppLock",
    "ctaP": "Download it and look around for free. Locking an app needs a $2 license.",
    "ctaBuy": "Buy for $2", "ctaMore": "See what AppLock does",
})

VI_GUIDE = guide({
    "lang": "vi",
    "title": "Cách chặn ứng dụng trên Mac trong một khoảng thời gian",
    "lead": "Bạn muốn Steam hay Discord biến mất trong ba giờ tới, và không muốn mình đổi ý giữa chừng. "
            "Dưới đây là bốn cách làm trên macOS, mỗi cách làm được gì và không làm được gì.",
    "updated": "Cập nhật 30/12/2026",
    "other": f'<a href="{GUIDE_EN}" lang="en">Read in English</a>',
    "sections": [
        ("1. Thời gian sử dụng (có sẵn trong macOS)",
         "<p>Mở Cài đặt hệ thống → Thời gian sử dụng → Giới hạn ứng dụng. Mỗi giới hạn là số phút được dùng một app "
         "hoặc một nhóm app trong ngày. Giờ nghỉ chặn app theo lịch.</p>"
         "<p>Khi hết giờ, macOS cho phép bỏ qua giới hạn. Bật “Chặn khi hết giới hạn” và đặt mật mã Thời gian sử dụng "
         "thì phải nhập mật mã mới bỏ qua được. Cách này chỉ chặt khi người khác giữ mật mã.</p>"
         "<p>Tính năng này miễn phí và chặn được cả trang web trong Safari, nhưng không có nút “khóa trong ba giờ tới”.</p>"),
        ("2. SelfControl",
         "<p>SelfControl miễn phí, mã nguồn mở. App chặn trang web và máy chủ thư cho đến khi hết giờ, "
         "kể cả khi khởi động lại máy hay xóa app.</p>"
         "<p>SelfControl không chặn app. Game hay app chat mở lên vẫn chạy bình thường.</p>"),
        ("3. Cold Turkey Blocker",
         "<p>Bản miễn phí chặn trang web. Chặn app, lịch và khóa không tắt được nằm trong bản Pro trả phí một lần. "
         "Chặn web cần cài tiện ích cho từng trình duyệt.</p>"),
        ("4. AppLock",
         "<p>AppLock là app do chúng tôi làm. App chặn cả ứng dụng lẫn trang web. Trang web bị chặn theo tên miền qua hệ thống, "
         "nên dùng được với mọi trình duyệt mà không cần tiện ích, nhưng không chặn được khi trình duyệt bật DNS bảo mật riêng hoặc khi dùng VPN.</p>"
         "<ul><li>Chọn app hoặc một nhóm như Game, Mạng xã hội, rồi chọn thời gian từ 1 phút đến 30 ngày.</li>"
         "<li>Khóa bắt đầu ngay. Muốn có khoảng đệm thì bật chờ 5 phút trong Cài đặt và hủy trong lúc chờ.</li>"
         "<li>Một dịch vụ chạy nền đóng app bị khóa mỗi lần nó mở lên. App đang mở có 30 giây để lưu. "
         "Không có nút mở khóa, không có cách kết thúc sớm; chỉ gia hạn thêm được.</li>"
         "<li>Giới hạn mỗi ngày cho một nhóm số phút được dùng, tính khi app trong nhóm đang mở; hết giờ thì app bị đóng tới 0:00.</li>"
         "<li>Nới lịch hoặc giới hạn mỗi ngày có hiệu lực sau 24 giờ. Không gỡ được AppLock khi còn khóa, lịch hoặc giới hạn.</li></ul>"
         "<p>Cần macOS 14 trở lên, giá $2, trả một lần.</p>"),
    ],
    "tblH": "So sánh nhanh",
    "tblHead": ["Thời gian sử dụng", "SelfControl", "Cold Turkey", "AppLock"],
    "tblRows": [
        ["Chặn app", "Có", "Không", "Chỉ bản Pro", "Có"],
        ["Chặn trang web", "Có (Safari)", "Có", "Có", "Có (trừ khi trình duyệt bật DNS bảo mật riêng hoặc dùng VPN)"],
        ["Không kết thúc sớm được", "Chỉ khi người khác giữ mật mã", "Có", "Bản Pro, khi bật khóa", "Có"],
        ["Khóa một khoảng tính từ bây giờ", "Không", "Có", "Có", "Có"],
        ["Giá", "Miễn phí", "Miễn phí", "Miễn phí; Pro trả một lần", "$2, một lần"],
    ],
    "pickH": "Nên chọn cách nào",
    "picks": ["Chỉ cần chặn web: SelfControl.",
              "Cần chặn cả app lẫn web trong một công cụ và chấp nhận giá bản Pro: Cold Turkey Pro.",
              "Chặn cả app lẫn web, không có đường lui cho đến khi hết giờ, giá $2: AppLock.",
              "Có người khác đặt giới hạn và giữ mật mã: Thời gian sử dụng."],
    "ctaH": "Dùng thử AppLock",
    "ctaP": "Tải về và xem thử miễn phí. Muốn khóa app thì cần license $2.",
    "ctaBuy": "Mua với giá $2", "ctaMore": "Xem AppLock làm được gì",
})


def write_seo():
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    urls = "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{LASTMOD}</lastmod></url>\n" for u in PAGES)
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    print("wrote robots.txt, sitemap.xml")


page("/", "discover", "Discover", "Apps for Mac and iPhone by Noi Vu Duc, including AppLock, a time-locked app blocker for Mac.", "home", HOME, LD_HOME)
page("/applock/", "tagShort", "AppLock — Time-locked app blocker for Mac", "Lock apps on your Mac for a set time. No early exits. $2, one-time.", "app", APP, LD_APP)
page("/support/", "support", "Support", "Help with buying, license keys and AppLock.", "support", SUPPORT)
page("/privacy/", "pTitle", "Privacy", "What Noi Vu Duc Apps and AppLock collect: almost nothing.", "privacy", PRIVACY)
page("/terms/", "tTitle", "Terms of Use", "Terms of Use for AppLock: how locks work, what you agree to, licenses, payment and refunds.", "terms", TERMS)
page("/404.html", "nfTitle", "Page not found", "Page not found.", "404", NOTFOUND, sitemap=False)
page(GUIDE_EN, None, "How to block apps on a Mac for a set time",
     "Four ways to block apps on macOS for a set time: Screen Time, SelfControl, Cold Turkey and AppLock, compared.",
     "guide", EN_GUIDE, ALT + guide_ld("How to block apps on a Mac for a set time", "en", GUIDE_EN), fixed_lang=True)
page(GUIDE_VI, None, "Cách chặn ứng dụng trên Mac trong một khoảng thời gian",
     "Bốn cách chặn ứng dụng trên Mac: Thời gian sử dụng, SelfControl, Cold Turkey và AppLock, so sánh cụ thể.",
     "guide", VI_GUIDE, ALT + guide_ld("Cách chặn ứng dụng trên Mac trong một khoảng thời gian", "vi", GUIDE_VI), lang="vi", fixed_lang=True)
write_seo()
