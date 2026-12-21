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
DMG = "https://github.com/noivuduc/applock-releases/releases/download/v1.0.0/AppLock-1.0.0.dmg"
BUY = "https://buy.polar.sh/polar_cl_5lF2OUSlJgv3lxVvGRRo73DZfQf9AcK5XVZJH17jL31"
MAIL = "support@noivuduc.com"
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
<a href="https://polar.sh/applock/portal" data-portal><span data-i18n="manage"></span> ↗</a>
<a href="/privacy/" data-i18n="privacy"></a>
<a href="mailto:{MAIL}">{MAIL}</a>
<span class="coord">18.34°N 105.90°E</span>
</footer>'''


def page(path, title_key, title_en, desc, current, body, extra_head=""):
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_en} · Noi Vu Duc Apps</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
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
<span hidden data-i18n-title="{title_key}"></span>
<div class="shell">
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
<div class="links"><a href="/support/" data-i18n="support"></a><a href="/privacy/" data-i18n="privacy"></a><a href="mailto:{MAIL}">{MAIL}</a></div>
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

NOTFOUND = '''<div class="section" style="gap:10px;padding:48px 0">
<h1 class="h1" data-i18n="nfTitle"></h1>
<p class="muted" data-i18n="nfBody"></p>
<a class="btn" style="align-self:flex-start" href="/"><span data-i18n="nfBack"></span></a>
</div>'''

page("/", "discover", "Discover", "Apps for Mac and iPhone by Noi Vu Duc, including AppLock, a time-locked app blocker for Mac.", "home", HOME)
page("/applock/", "tagShort", "AppLock — Time-locked app blocker for Mac", "Lock apps on your Mac for a set time. No early exits. $2, one-time.", "app", APP)
page("/support/", "support", "Support", "Help with buying, license keys and AppLock.", "support", SUPPORT)
page("/privacy/", "pTitle", "Privacy", "What Noi Vu Duc Apps and AppLock collect: almost nothing.", "privacy", PRIVACY)
page("/404.html", "nfTitle", "Page not found", "Page not found.", "404", NOTFOUND)
