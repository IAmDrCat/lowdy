"""Writes lowdy.app, the list of all apps. Add an app to APPS, then run: python3 pages/home.py"""
from pathlib import Path

SITE = Path(__file__).parent.parent / "sites" / "home"
APPS = [
    {
        "name": "Lowdy Launcher",
        "text": "A Minecraft: Java Edition launcher for Windows. Every version keeps its own worlds and mods, and it runs servers for your friends.",
        "url": "https://lowdy-launcher.lowdy.app/",
        "image": "lowdy-launcher.webp", "width": 1960, "height": 1320,
        "alt": "The Lowdy Launcher window, with a Play button and two worlds.",
    },
    {
        "name": "Lowdy for Roblox",
        "text": "A multi-account manager for Roblox on Windows. Keep every account encrypted in one place, launch them together, pick a server or follow a friend.",
        "url": "https://lowdy-roblox.lowdy.app/",
        "image": "lowdy-roblox.webp", "width": 1960, "height": 1192,
        "alt": "The Lowdy for Roblox window, with nine accounts as cards and one opened on the side.",
    },
]

def app(a):
    return f'''<li>
      <img src="assets/{a["image"]}" width="{a["width"]}" height="{a["height"]}" alt="{a["alt"]}">
      <div>
        <h2>{a["name"]}</h2>
        <p>{a["text"]}</p>
        <a class="more" href="{a["url"]}">See {a["name"]}<span aria-hidden="true">→</span></a>
      </div>
    </li>'''

def page(file, title, description, body, head="", script=""):
    (SITE / file).write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{head}<title>{title}</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#1c2328">
<link rel="icon" href="assets/icon.svg" type="image/svg+xml">
<link rel="preload" href="assets/InterDisplay-Bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/Inter-Medium.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
<link rel="stylesheet" href="assets/home.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="hero">
<header class="top wrap"><a class="brand" href="/"><img src="assets/mark.svg" alt="" width="28" height="28">Lowdy</a><nav aria-label="Main"><a href="https://github.com/IAmDrCat">GitHub</a></nav></header>
<main id="main" class="wrap">
{body}
</main>
</div>
<footer>
  <div class="wrap">
    <div>
    <p class="credit">Lowdy’s apps are coded by Claude, Anthropic’s AI. I take no credit for them.</p>
    <p>Not an Anthropic product. This site sets no cookies and uses no analytics.</p>
    </div>
    <nav aria-label="Footer"><a href="https://github.com/IAmDrCat">GitHub</a></nav>
  </div>
</footer>
</body>
</html>
''', encoding="utf-8")

page("index.html", "Lowdy apps", "Free apps for Windows by Lowdy: Lowdy Launcher for Minecraft: Java Edition and Lowdy for Roblox.", f'''<h1>Free apps for Windows</h1>
<p class="lead">Simple tools for Minecraft and Roblox, coded by Claude. More are on the way.</p>
<ul class="apps">
    {"".join(app(a) for a in APPS)}
</ul>''', '''<link rel="canonical" href="https://lowdy.app/">
<meta property="og:title" content="Lowdy apps">
<meta property="og:description" content="Free apps for Windows by Lowdy.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://lowdy.app/">
''')
page("404.html", "Page not found - Lowdy", "This page does not exist.", '''<h1>There’s no page here</h1>
<p class="lead">The address may be mistyped, or the page has moved. <a href="/">See all Lowdy apps</a>.</p>''', '<meta name="robots" content="noindex">\n<base href="/">\n')
