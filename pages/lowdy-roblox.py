"""Writes the pages of lowdy-roblox.lowdy.app. Run: python3 pages/lowdy-roblox.py"""
from pathlib import Path

SITE = Path(__file__).parent.parent / "sites" / "lowdy-roblox"

# The link opens the newest release; assets/latest.js swaps it for the
# installer itself, so nothing here changes for a new version.
RB_REPO = "https://github.com/IAmDrCat/Lowdy-Account-Manager-Roblox-"
RB_DL = f"{RB_REPO}/releases/latest"

def page(name, title, description, body, head="", scripts=""):
    top = f'''<header class="top wrap">
  <a class="brand" href="https://lowdy.app/" title="All Lowdy apps"><img src="assets/raspberry.svg" alt="" width="30" height="30">Lowdy for Roblox</a>
  <nav aria-label="Main">
    <a class="wide" href="index.html#features">Features</a>
    <a class="wide" href="https://lowdy.app/">All apps</a>
    <a class="wide" href="{RB_REPO}">GitHub</a>
    <a class="get-it" href="index.html#download">Download</a>
  </nav>
</header>'''
    path = "" if name == "index" else f"{name}.html"
    robots = '<meta name="robots" content="noindex">\n<base href="/">\n' if name == "404" else f'<link rel="canonical" href="https://lowdy-roblox.lowdy.app/{path}">\n'
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{robots}<title>{title}</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#e5396b">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://lowdy-roblox.lowdy.app/{path}">
<meta property="og:image" content="https://lowdy-roblox.lowdy.app/assets/share.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/raspberry.svg" type="image/svg+xml">
<link rel="preload" href="assets/InterDisplay-Bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
{head}</head>
<body class="rb">
<a class="skip" href="#main">Skip to content</a>
{body.replace("{{top}}", top).strip()}
<footer>
  <div class="wrap">
    <div>
    <p class="credit">Lowdy was coded by Claude, Anthropic’s AI. I take no credit for it.</p>
    <p>Lowdy for Roblox is not affiliated with, made by or endorsed by Roblox Corporation. Roblox is a trademark of Roblox Corporation. Not an Anthropic product either.</p>
    </div>
    <nav aria-label="Footer"><a href="https://lowdy.app/">All Lowdy apps</a><a href="index.html">Home</a><a href="index.html#download">Download</a><a href="{RB_REPO}/releases">What’s new</a><a href="{RB_REPO}/issues">Report a problem</a></nav>
  </div>
</footer>
{scripts}</body>
</html>
'''
    (SITE / f"{name}.html").write_text(html, encoding="utf-8")

page("index", "Lowdy for Roblox: a multi-account manager for Windows",
  "Keep every Roblox account in one encrypted place, launch them together, follow friends, browse servers and rejoin by itself after a crash or a kick. Free for Windows.",
  f'''
<div class="hero">
{{{{top}}}}
<main id="main" class="wrap">
  <div class="pitch">
    <h1>All your Roblox accounts, one click away</h1>
    <div>
      <p class="lead">Lowdy keeps your accounts encrypted on your PC and starts as many as you like. Pick a game, a server or a friend to follow, and it takes everyone there.</p>
      <a class="button" href="{RB_DL}" data-latest>Download for Windows</a>
      <p class="state">Free, for Windows 10 and 11. <span data-version></span><a href="#download">How to install it</a></p>
    </div>
  </div>
</main>
<img class="window" src="assets/rb-hero.webp" width="1960" height="1192" alt="The Lowdy window with nine Roblox accounts as cards, and one account opened on the side with its Robux, a Robux trend and a Play button.">
</div>

<section class="band" id="features">
  <div class="wrap split">
    <div>
      <h2>Every account, at a glance</h2>
      <p class="say">See who is online, who is in a game and which game, their Robux, and whether a login has expired.</p>
      <ul class="points">
        <li><b>Add them the safe way</b><span>Log in through Roblox’s own page, so Lowdy never sees your password. Or paste a cookie, or bring everything over from Roblox Account Manager.</span></li>
        <li><b>Keep them tidy</b><span>Folders, tags, colors, favorites, nicknames and notes. Drag accounts into the order you like.</span></li>
        <li><b>Find one fast</b><span>Search names, tags and notes, or show only accounts that are in a game, online or expired.</span></li>
        <li><b>Open roblox.com as any account</b><span>In its own window, already signed in.</span></li>
      </ul>
    </div>
    <img loading="lazy" src="assets/rb-accounts.webp" width="1960" height="1218" alt="Nine accounts as cards showing who is online, in a game or rejoining. Two are selected, with buttons to launch, move, tag or check them together.">
  </div>
</section>

<section class="band sky" id="launch">
  <div class="wrap">
    <h2>Launch them all, the way you want</h2>
    <p class="say">One bar understands place IDs, game links, private server links, share links and @usernames.</p>
    <ul class="points across">
      <li><b>Many at once</b><span>Run several Roblox windows side by side, each named after its account.</span></li>
      <li><b>Follow a friend</b><span>Type their @username and every account joins whatever server they’re in.</span></li>
      <li><b>Tidy windows</b><span>Arrange every Roblox window into a grid with one click.</span></li>
      <li><b>Presets</b><span>Save a group of accounts and a game, then start them all again later.</span></li>
    </ul>
  </div>
</section>

<section class="band day" id="servers">
  <div class="wrap">
    <div class="over">
      <h2>Choose the server, not just the game</h2>
      <p class="say">See every server with its players, ping and frame rate. Join one, join the emptiest one that fits everyone, or spread your accounts across different servers.</p>
    </div>
    <img loading="lazy" src="assets/rb-servers.webp" width="1960" height="1218" alt="The server browser for a game, listing servers with player bars, ping, frame rate and a Join button for each.">
  </div>
</section>

<section class="band">
  <div class="wrap split flip">
    <img loading="lazy" src="assets/rb-sessions.webp" width="1960" height="1218" alt="The Sessions page: three accounts running, one rejoining, with uptime, rejoin count and an auto-rejoin switch for each.">
    <div>
      <h2>Back in the game by itself</h2>
      <p class="say">If a client closes, crashes, freezes or gets kicked, Lowdy starts it again and puts the account back where it was.</p>
      <ul class="points">
        <li><b>Spots disconnects</b><span>Error 277, kicks and frozen windows, using the account’s Roblox status.</span></li>
        <li><b>Tries a fresh server</b><span>If the old one keeps failing.</span></li>
        <li><b>Tells you</b><span>With a desktop notification, or in your Discord channel.</span></li>
      </ul>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <h2>Good to know</h2>
    <dl class="facts">
      <div><dt>Where are my accounts kept?</dt><dd>Only on your PC, in one encrypted file. Lock it with a master password or with your Windows account.</dd></div>
      <div><dt>Who gets my cookies?</dt><dd>Only roblox.com. Lowdy has no servers of its own, and no ads or tracking.</dd></div>
      <div><dt>Does it update itself?</dt><dd>Yes. It checks for a new version when it starts, and installs it while no Roblox windows are running. You can turn that off in Settings.</dd></div>
      <div><dt>Can I move to another PC?</dt><dd>Yes. Export a password-protected backup and restore it on the other PC.</dd></div>
      <div><dt>Is this allowed by Roblox?</dt><dd>Running several accounts and automation may go against Roblox’s Terms of Use. Use it at your own risk.</dd></div>
      <div><dt>Does it run on Mac or Linux?</dt><dd>There is no download for them, only for 64&#8209;bit Windows 10 and 11.</dd></div>
    </dl>
  </div>
</section>

<section class="band get" id="download">
  <div class="wrap split">
    <div>
      <h2>Get Lowdy for Roblox</h2>
      <a class="button" href="{RB_DL}" data-latest>Download for Windows</a>
      <p class="state">An installer for 64&#8209;bit Windows 10 and 11. <span data-version></span></p>
      <p class="state"><a href="{RB_REPO}/releases">See what’s new in each version</a></p>
    </div>
    <ol class="steps">
      <li><b>Open the installer</b><span>It’s called something like <b>Lowdy_1.1.0_x64-setup.exe</b>.</span></li>
      <li><b>Let Windows know it’s fine</b><span>Windows warns about programs it hasn’t seen much. Choose <b>More info</b>, then <b>Run anyway</b>. Only do this if you downloaded Lowdy here or from its GitHub page.</span></li>
      <li><b>Close Roblox, then open Lowdy</b><span>Choose how to lock your accounts, then add your first one. New versions arrive on their own from now on.</span></li>
    </ol>
  </div>
</section>
''', '<link rel="stylesheet" href="assets/home.css">\n', '<script src="assets/latest.js" defer></script>\n')

page("404", "Page not found - Lowdy for Roblox", "This page does not exist.", '''
<div class="page-head">
{{top}}
<main id="main" class="title wrap"><h1>There’s no page here</h1><p>The address may be mistyped, or the page has moved. <a href="index.html">Go to the home page</a>.</p></main>
</div>
''')
