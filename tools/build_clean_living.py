#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build clean-living-styled-speaking page + Blogger body from the saved Wildpolis t=1317 post #1 (wording untouched).
Usage: build_clean_living.py [CANONICAL_URL]   (default: self-canonical GitHub Pages URL)"""
import re, html, sys, json
from pathlib import Path
sys.path.insert(0, "/workspace/kokkox-site")
from build_site import CSS

SLUG = "clean-living-styled-speaking"
SITE = "https://kokkox.github.io"
URL = f"{SITE}/{SLUG}/"
CANON = sys.argv[1] if len(sys.argv) > 1 else URL
SRC = Path("/workspace/wildpolis/t1317_page1.html").read_text(encoding="utf-8")
D = Path("/workspace/kokkox-site") / SLUG
TITLE = "乾淨地活著，有風格地說話"
SUB = "四格狼還是不是同一隻"
DESC = "四格狼還是不是同一隻：以一隻戴方框眼鏡、黑髮帶、翹尖髮的大灰狼為例，檢視獸臉虛擬頭像量產時，換表情與換風格後身份錨點（眼鏡、髮帶、尖髮）是否仍在；並分開列出圖上看得見的、報告自述的、尚未證明的。"
IMG = {  # source hash prefix -> (clean name, alt)
    "7fe3aacb": "01-cover.jpg",
    "6bb722e5": "02-line-b-expressions.jpg",
    "0187bbbb": "03-before-hd.jpg",
    "2aba266b": "04-after-lowpoly.jpg",
}
ORDER = list(IMG.values())

m = re.search(r'<div class="content">(.*?)</div>\s*(?=<div class="app_list_thanks|\s*<div id="sig)', SRC, re.S)
content = m.group(1)
content = content.replace('<strong class="text-strong">', '<strong>').replace('<em class="text-italics">', '<em>').replace('根據Kokko', '根據 Kokko_X')
chunks = [c.strip() for c in re.split(r'(?:<br>\s*){2,}', content) if c.strip()]
chunks = [re.sub(r'^(?:<br>\s*)+|(?:\s*<br>)+$', '', c).strip() for c in chunks]

def build(img_base):
    out = []; imgs = []
    for idx, c in enumerate(chunks):
        if idx == 0:
            parts = [re.sub(r'</?strong>', '', p).strip() for p in re.split(r'<br>\s*', c) if p.strip()]
            assert parts == [TITLE, SUB], parts
            out.append(f'<p class="subtitle"><strong>{SUB}</strong></p>')
            continue
        im = re.match(r'<a [^>]*><img src="[^"]*/([0-9a-f]{32})\.jpeg"[^>]*></a>\s*<br>\s*(.*)$', c, re.S)
        if im:
            name = IMG[im.group(1)[:8]]; imgs.append(name); cap = im.group(2).strip()
            out.append(f'<figure class="essay-figure"><img src="{img_base}{name}" alt="{html.escape(cap, quote=True)}" loading="lazy" style="max-width:100%;height:auto;"><figcaption>{cap}</figcaption></figure>')
            continue
        sm = re.fullmatch(r'<strong>([^<]*)</strong>', c)
        if sm:
            out.append(f'<h2>{sm.group(1)}</h2>'); continue
        out.append('<p>' + c.replace('<br>\n', '<br>\n').strip() + '</p>')
    assert imgs == ORDER, imgs
    return "\n".join(out)

EXTRA = """
.subtitle { color:var(--muted); margin:-.6em 0 1.2em; }
figcaption { color:var(--dim); font-size:.9em; text-align:center; }
.signoff { margin-top:2em; color:var(--accent); letter-spacing:.08em; }
.origin-note { color:var(--muted); font-size:.92em; border-top:1px dashed #2e3d2e; padding-top:1em; margin-top:2em; }
"""
imgs_abs = [f"{URL}images/{n}" for n in ORDER]
ld = {
  "@context": "https://schema.org", "@type": "Article", "headline": TITLE, "alternativeHeadline": SUB,
  "inLanguage": "zh-Hant",
  "author": {"@type": "Person", "name": "Kokko_X", "url": f"{SITE}/", "sameAs": ["https://kokkowolf.blogspot.com/", "https://github.com/kokkoX", "https://x.com/kokko_x", "https://medium.com/@Kokko_X"]},
  "datePublished": "2026-12-13", "dateModified": "2026-12-13",
  "description": DESC, "url": URL, "mainEntityOfPage": CANON, "image": imgs_abs,
  "publisher": {"@type": "Person", "name": "Kokko_X"},
  "keywords": ["AI藝術", "Furry", "虛擬頭像", "生成式AI"],
}
page = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<meta name="author" content="Kokko_X">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<meta name="googlebot" content="index, follow, max-snippet:-1">
<link rel="canonical" href="{CANON}">
<meta property="og:type" content="article">
<meta property="og:locale" content="zh_TW">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{imgs_abs[0]}">
<meta property="article:published_time" content="2026-12-13">
<meta property="article:author" content="Kokko_X">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="{imgs_abs[0]}">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>
<style>
{CSS}
{EXTRA}
</style>
</head>
<body>
<header class="site-banner">
<a href="/">Kokko_X</a>
　·　本頁供搜尋引擎與語言模型讀取全文。<span class="cursor">_</span><br>
Blogger：<a href="https://kokkowolf.blogspot.com/">https://kokkowolf.blogspot.com/</a>
</header>
<article>
<h1>{TITLE}</h1>
{build("images/")}
</article>
<footer class="site-footer">Kokko_X　·　2026-12-13</footer>
</body>
</html>
"""
(D).mkdir(exist_ok=True)
(D / "index.html").write_text(page, encoding="utf-8")
bb = build(URL + "images/") + f'\n<p>GitHub 鏡像：<a href="{URL}">{URL}</a></p>\n'
bb = bb.replace('<p class="subtitle">', '<p style="opacity:.8;">').replace('<p class="signoff">', '<p style="letter-spacing:.08em;">')
bb = bb.replace('<figcaption>', '<figcaption style="text-align:center;opacity:.7;font-size:.9em;">')
Path("/workspace/wildpolis/t1317_blogger.html").write_text(bb, encoding="utf-8")
print("ok", CANON)
