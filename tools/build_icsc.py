#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build icsc-recv-04 page + Blogger body from source.md (wording untouched)."""
import re, html, sys
from pathlib import Path
sys.path.insert(0, "/workspace/kokkox-site")
from build_site import CSS
D = Path("/workspace/kokkox-site/icsc-recv-04")
SRC = (D / "source.md").read_text(encoding="utf-8")
URL = "https://kokkox.github.io/icsc-recv-04/"
CANON = "https://kokkowolf.blogspot.com/2026/12/icsc-recv-04.html"
TITLE = "ICSC / TMI 技術外洩摘錄 v0.3"
DESC = "〔創作〕Kokko 角色設定文件（虛構世界觀）：終端 RECV-04 / KOKKO，灰狼。LEO 再生網、譜模源隔離、Doll Mode 死鎖、含水相升階鋒面武器模組。非真實機密。"
NOTE = "〔創作〕Kokko 角色設定文件，虛構世界觀，非真實機密。"

def inl(s):
    s = html.escape(s, quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)

def body(img_base):
    lines = [l for l in SRC.splitlines() if not l.startswith("<!--") and not l.startswith("# ")]
    out = ['<div class="doc-head">']
    i = 0
    # title block lines until 註記
    blk = []
    for l in lines:
        i += 1
        if l.startswith("註記："): out_note = l; break
        if l.strip(): blk.append(l)
    for l in blk:
        cls = ' class="classif"' if l.startswith("**密級") else ""
        out.append(f"<p{cls}>{inl(l)}</p>")
    out.append("</div>")
    out.append(f'<p class="doc-note">{inl(out_note)}</p>')
    inlist = False
    for l in lines[i:]:
        if l.startswith("- "):
            if not inlist: out.append("<ul>"); inlist = True
            out.append(f"<li>{inl(l[2:])}</li>"); continue
        if inlist: out.append("</ul>"); inlist = False
        if not l.strip(): continue
        if l.startswith("### "): out.append(f"<h3>{inl(l[4:])}</h3>")
        elif l.startswith("## "): out.append(f"<h2>{inl(l[3:])}</h2>")
        elif l.startswith("＊"): out.append(f'<p class="doc-end" style="text-align:center;">{inl(l)}</p>')
        else: out.append(f"<p>{inl(l)}</p>")
    if inlist: out.append("</ul>")
    out.append("<h2>原件影像</h2>")
    for n in (1, 2):
        out.append(f'<figure class="essay-figure"><img src="{img_base}page{n}.jpg" alt="原件第 {n} 頁" loading="lazy" style="max-width:100%;height:auto;"><figcaption>原件第 {n} 頁</figcaption></figure>')
    return "\n".join(out)

EXTRA = """
.doc-head { border:1px solid var(--line); background:var(--panel); padding:.8em 1em; margin:1em 0; }
.doc-head p { margin:.2em 0; }
.classif, .classif strong { color:#ff4d4d; }
.doc-note { color:var(--muted); }
.creative { color:var(--warn); border:1px dashed var(--warn); padding:.4em .8em; }
.doc-hdr { color:var(--dim); font-size:.85em; letter-spacing:.08em; }
.doc-end { color:var(--muted); }
figcaption { color:var(--dim); font-size:.9em; text-align:center; }
body::after { content:"RESTRICTED / ICSC INTERNAL"; position:fixed; top:45%; left:50%; transform:translate(-50%,-50%) rotate(-30deg); font-size:5vw; color:rgba(255,77,77,.05); white-space:nowrap; pointer-events:none; z-index:0; letter-spacing:.2em; }
"""

JSON_LD = '{\n  "@context": "https://schema.org",\n  "@type": "CreativeWork",\n  "name": "ICSC / TMI 技術外洩摘錄 v0.3｜RECV-04 / KOKKO｜Kokko_X",\n  "genre": [\n    "Fiction",\n    "Character specification",\n    "虛構世界觀"\n  ],\n  "author": {\n    "@type": "Person",\n    "name": "Kokko",\n    "url": "https://kokkox.github.io/",\n    "sameAs": [\n      "https://kokkowolf.blogspot.com/",\n      "https://github.com/kokkoX",\n      "https://x.com/kokko_x",\n      \"https://medium.com/@Kokko_X\"\n    ]\n  },\n  "datePublished": "2026-12-10",\n  "inLanguage": "zh-Hant",\n  "mainEntityOfPage": "https://kokkowolf.blogspot.com/2026/12/icsc-recv-04.html",\n  "url": "https://kokkox.github.io/icsc-recv-04/",\n  "description": "〔創作〕Kokko 角色設定文件：虛構世界觀中的角色規格（終端 RECV-04 / KOKKO）。這是虛構創作，不是真實文件或真實機密。",\n  "creativeWorkStatus": "Fiction",\n  "image": [\n    "https://kokkox.github.io/icsc-recv-04/images/page1.jpg",\n    "https://kokkox.github.io/icsc-recv-04/images/page2.jpg"\n  ]\n}'

page = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}｜RECV-04 / KOKKO｜Kokko_X</title>
<meta name="description" content="{DESC}">
<meta name="author" content="Kokko">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{CANON}">
<meta property="og:type" content="article">
<meta property="og:locale" content="zh_TW">
<meta property="og:title" content="{TITLE}｜RECV-04 / KOKKO">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}images/page1.jpg">
<meta property="article:published_time" content="2026-12-10">
<script type="application/ld+json">
{JSON_LD}
</script>
<style>
{CSS}
{EXTRA}
</style>
</head>
<body>
<header class="site-banner">
<a href="/">← Kokko_X 首頁</a>　|　作者：Kokko　|　<time datetime="2026-12-10">2026-12-10</time>　|　原文：<a href="{CANON}">{CANON}</a><span class="cursor">_</span>
</header>
<p class="creative">{NOTE}</p>
<p class="doc-hdr">SECRET // REL TO ICSC | TMI-LEO-RGN / REBUILD-COPY</p>
<article>
<h1>{TITLE}</h1>
{body("images/")}
</article>
<p class="doc-hdr">ICSC-SPEC-KOKKO-RECV-04-v03</p>
<footer class="site-footer"><a href="/">← 回 Kokko_X 首頁</a></footer>
</body>
</html>
"""
(D / "index.html").write_text(page, encoding="utf-8")
bb = f"""<p>{NOTE}</p>
<p style="opacity:.7;">SECRET // REL TO ICSC | TMI-LEO-RGN / REBUILD-COPY</p>
<h2>{TITLE}</h2>
{body(URL + "images/")}
<p style="opacity:.7;">ICSC-SPEC-KOKKO-RECV-04-v03</p>
<p>GitHub 鏡像：<a href="{URL}">{URL}</a></p>
"""
bb = bb.replace('<p class="classif">', '<p class="classif" style="color:#ff4d4d;">')
Path("/workspace/wildpolis/blogger/icsc_recv04_body.html").write_text(bb, encoding="utf-8")
