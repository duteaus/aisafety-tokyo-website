#!/usr/bin/env python3
"""Builds the AI Safety Tokyo pages from one shared header/footer so every page stays consistent."""
import os, html
OUT = os.environ.get("AIST_OUT") or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "public")
EMAIL = "contact@aisafety.tokyo"

# Footer links for top-level pages that have sections instead of a dropdown
FOOT_SUB = {"outreach": [("academic", "Academic organizations", "outreach.html#academic"), ("government", "Governmental organizations", "outreach.html#government"), ("private", "Private sector", "outreach.html#private"), ("media", "Media", "outreach.html#media")]}

# Navigation, from the "Website" sheet of the plan
NAV = [
    ("about", "About", None, [("mission", "Our mission", "mission.html"), ("team", "Who we are", "team.html"), ("story", "Founding story", "story.html")]),
    ("events", "Events", None, [("benkyokai", "Monthly seminar", "benkyokai.html"), ("pizza", "AI Safety Meetups", "pizza.html")]),
    ("capacity", "Training", None, [("technical", "Technical AI safety", "technical.html"), ("governance", "AI governance", "governance.html"), ("incubator", "Incubator program", "incubator.html")]),
    ("outreach", "Outreach", "outreach.html", None),
    ("conference", "Conference", None, [("conference-2027", "2027 Tokyo Conference", "conference-2027.html"), ("past-conferences", "Past conferences", "past-conferences.html")]),
]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,300;9..40,400;9..40,500;9..40,700&family=DotGothic16&family=Zen+Kaku+Gothic+New:wght@400;500&display=swap" rel="stylesheet">')

def head(title, search, css=""):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{html.escape(search)}">
{FONTS}
<link rel="stylesheet" href="assets/site.css">\n<link rel="stylesheet" href="assets/header.css">
{f"<style>{css}</style>" if css else ""}
</head><body>
'''

def header(active, parent=None):
    items = []
    for key, label, href, sub in NAV:
        if sub:
            on = ' class="on"' if parent == key else ""
            subs = "".join(f'<li><a href="{h}"{" aria-current=page" if k == active else ""}>{l}</a></li>' for k, l, h in sub)
            items.append(f'<div class="nd"><button type="button"{on} aria-haspopup="true">{label}</button><ul>{subs}</ul></div>')
        else:
            on = ' class="on" aria-current="page"' if key == active else ""
            items.append(f'<a href="{href}"{on}>{label}</a>')
    return f'''<header class="site-header"><a class="brand" href="index.html">AI Safety Tokyo</a><button class="menu-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="navigation"><span></span><span></span></button><nav id="navigation" aria-label="Main navigation">{"".join(items)}</nav></header>
'''

RIDGE = ('<svg class="ridge" viewBox="0 0 1200 80" preserveAspectRatio="none" aria-hidden="true">'
         '<path fill="#2e2c27" d="M0 80V58C90 54 170 50 250 52 330 54 380 44 450 40 520 36 560 46 620 44 680 42 720 34 770 30L812 12Q826 4 840 5 852 6 862 13L908 32C960 44 1030 50 1100 52 1150 53 1180 55 1200 56V80Z"/>'
         '<path fill="#1c1b18" d="M0 80V68C120 64 260 66 400 63 520 61 640 66 760 64 900 62 1040 66 1200 64V80Z"/></svg>')

def footer():
    cols = []
    for key, label, href, sub in NAV:
        sub = sub or FOOT_SUB.get(key)
        if sub:
            cols.append(f'<div><h3>{label}</h3><ul>' + "".join(f'<li><a href="{h}">{l}</a></li>' for _, l, h in sub) + "</ul></div>")
    return f'''<footer class="foot">{RIDGE}<div class="wrap">
<div class="fgrid">
<div><h2>AI Safety Tokyo</h2><p>Learn. Connect.<br><span class="nw">AI safety from Japan.</span></p><p>email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div>
{"".join(cols)}
</div>
<p class="legal">© 2026 一般社団法人AI Safety Tokyo (AI Safety Tokyo General Incorporated Association) · Corporate Number 2011005010403</p>
</div></footer>
<script src="assets/site.js"></script>
<script src="assets/events.js"></script>
</body></html>
'''

def photo_header(eyebrow, jp_eyebrow, kanji, h1, lead, extra=""):
    return f'''<section class="ph"><img src="assets/hero.jpg" alt="Mount Fuji and Tokyo at sunset">
<div class="wrap">
<p class="eye">{eyebrow}{f' <span lang="ja">{jp_eyebrow}</span>' if jp_eyebrow else ""}</p>
<h1>{h1}</h1>
<p class="lead">{lead}</p>{extra}
{f'<div class="kanji" lang="ja" aria-hidden="true" data-k="{kanji}"><span>{kanji}</span></div>' if kanji else ""}
</div></section>
'''

def write(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", name, len(text))

import pages  # page bodies live in pages.py
for name, (title, search, css, active, parent, body) in pages.PAGES.items():
    hdr = header(active, parent)
    if name == "index.html":
        write(name, pages.home_page(FONTS, search, hdr))
        continue
    write(name, head(title, search, css) + hdr + body(photo_header) + footer())
