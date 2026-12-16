"""Writes the four pages from one shared header and footer. Run: python3 build.py"""
from pathlib import Path

def page(name, title, description, body, head="", scripts=""):
    here = lambda n: ' aria-current="page"' if n == name else ""
    top = f'''<header class="top wrap">
  <a class="brand" href="index.html"><img src="assets/icon.svg" alt="" width="30" height="30">Lowdy</a>
  <nav aria-label="Main">
    <a class="wide" href="index.html#features">Features</a>
    <a href="help.html"{here("help")}>Help</a>
    <a href="privacy.html"{here("privacy")}>Privacy</a>
    <a href="index.html#download">Download</a>
  </nav>
</header>'''
    path = "" if name == "index" else f"{name}.html"
    robots = '<meta name="robots" content="noindex">\n<base href="/">\n' if name == "404" else f'<link rel="canonical" href="https://lowdy.net/{path}">\n'
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{robots}<title>{title}</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#2c3c46">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://lowdy.net/{path}">
<meta property="og:image" content="https://lowdy.net/assets/share.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/icon.svg" type="image/svg+xml">
<link rel="preload" href="assets/InterDisplay-Bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
{head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{body.replace("{{top}}", top).strip()}
<footer>
  <div class="wrap">
    <p>Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft. Minecraft is a trademark of Mojang Synergies AB.</p>
    <nav aria-label="Footer"><a href="index.html">Home</a><a href="help.html">Help</a><a href="privacy.html">Privacy</a><a href="index.html#download">Download</a></nav>
  </div>
</footer>
{scripts}</body>
</html>
'''
    Path(f"{name}.html").write_text(html, encoding="utf-8")

page("index", "Lowdy Launcher for Minecraft: Java Edition",
  "A Windows launcher for Minecraft: Java Edition that keeps every version, its mods and its worlds in separate instances.",
  '''
<div class="hero">
{{top}}
<main id="main" class="pitch wrap">
  <div>
    <h1>Keep every Minecraft world in its own place.</h1>
    <p class="lead">Lowdy is a Windows launcher for Minecraft: Java Edition. Each version you play gets its own worlds, mods and options, and starts with one click.</p>
    <div class="actions">
      <a class="button" href="#download"><span data-when="soon">See download status</span><span data-when="out" hidden>Download for Windows</span></a>
      <a class="plain" href="help.html">Read the help</a>
    </div>
    <p class="state" data-when="soon">Not released yet.</p>
    <p class="state" data-when="out" hidden>Version <span data-release="version"></span> for Windows 10 and 11.</p>
  </div>
</main>
<img class="window" src="assets/launcher-downloading.webp" width="1960" height="1320" alt="The Lowdy window, with three instances listed on the left and Minecraft 26.4 downloading. Green spreads over a row of basalt columns to show progress.">
<canvas id="cliff" aria-hidden="true"></canvas>
</div>

<section class="band" id="features">
  <div class="wrap split">
    <div>
      <h2>Separate instances, so nothing gets mixed up</h2>
      <p class="say">Run a modded world on an older version next to a plain one on the newest. A change in one never touches the other.</p>
      <ul class="points">
        <li><b>Pick any version</b><span>Releases, snapshots, betas and alphas, straight from Mojang’s own list.</span></li>
        <li><b>Add Fabric with one checkbox</b><span>For Minecraft 1.14 and later. Lowdy keeps the same Fabric version until you change it, so mods don’t break on their own.</span></li>
        <li><b>Delete without panic</b><span>Deleted instances go to the recycle bin, worlds included.</span></li>
      </ul>
    </div>
    <div class="shot"><img class="dialog" loading="lazy" src="assets/launcher-new-instance.webp" width="1012" height="992" alt="The New instance dialog, with a name, a searchable list of Minecraft versions and a Fabric checkbox."></div>
  </div>
</section>

<section class="band raised">
  <div class="wrap split flip">
    <div class="shot"><img loading="lazy" src="assets/launcher-instances.webp" width="1496" height="610" alt="An instance called Survival, with a Play button and buttons for Folder, Edit, Repair and Delete."></div>
    <div>
      <h2>Press Play and it sorts out the rest</h2>
      <ul class="points">
        <li><b>The right Java, every time</b><span>Each version needs a certain Java. Lowdy gets it from Mojang, so you don’t install anything yourself.</span></li>
        <li><b>Damaged files get replaced</b><span>Repair checks the game files against Mojang’s checksums and downloads bad ones again.</span></li>
        <li><b>Crashes you can read</b><span>The game’s log shows up in the launcher, ready to copy when you ask someone for help.</span></li>
      </ul>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <h2>The details</h2>
    <dl class="facts">
      <div><dt>Sign-in</dt><dd>Your Microsoft account, on Microsoft’s own page. Lowdy never sees your password.</dd></div>
      <div><dt>Full game</dt><dd>Needs an account that owns Minecraft: Java Edition.</dd></div>
      <div><dt>Demo</dt><dd>Works without signing in, on Minecraft 1.6 and later.</dd></div>
      <div><dt>Offline</dt><dd>Installed versions still start in single player after you’ve signed in once.</dd></div>
      <div><dt>Settings</dt><dd>Memory, window size, extra Java arguments, or your own Java.</dd></div>
      <div><dt>Tracking</dt><dd>None. No ads either. <a href="privacy.html">See what Lowdy connects to</a>.</dd></div>
    </dl>
  </div>
</section>

<section class="band get" id="download">
  <div class="wrap">
    <div data-when="soon">
      <h2>Not ready to download yet</h2>
      <p class="say">Mojang has to approve a new launcher before anyone can sign in with it. Once Lowdy is approved, the Windows download will be right here.</p>
      <p class="say">If you see a Lowdy download anywhere else, it isn’t from us.</p>
    </div>
    <div data-when="out" hidden>
      <h2>Download Lowdy</h2>
      <p class="say">Extract the zip, then open <b>lowdy-launcher.exe</b>. There is nothing to install.</p>
      <a class="button" id="download-link" href="#download" download>Download for Windows</a>
    </div>
    <dl>
      <div data-when="soon"><dt>Status</dt><dd>Not released</dd></div>
      <div data-when="out" hidden><dt>Version</dt><dd data-release="version"></dd></div>
      <div data-when="out" hidden><dt>Released</dt><dd data-release="date"></dd></div>
      <div data-when="out" hidden><dt>Size</dt><dd data-release="size"></dd></div>
      <div><dt>System</dt><dd>Windows 10 or 11, 64-bit</dd></div>
      <div><dt>Account</dt><dd>Minecraft: Java Edition for the full game, none for the demo</dd></div>
      <div data-when="out" hidden><dt>SHA-256</dt><dd><code data-release="sha256"></code></dd></div>
    </dl>
  </div>
</section>
''', '<link rel="stylesheet" href="assets/home.css">\n',
'<script src="assets/release.js"></script>\n<script src="assets/home.js"></script>\n')

def doc(name, title, description, heading, intro, sections):
    toc = "".join(f'<a href="#{i}">{t}</a>' for i, t, _ in sections)
    body = "\n".join(f'<section id="{i}">\n<h2>{t}</h2>\n{b.strip()}\n</section>' for i, t, b in sections)
    page(name, title, description, f'''
<div class="page-head">
{{{{top}}}}
<div class="title wrap"><h1>{heading}</h1><p>{intro}</p></div>
</div>
<div class="doc wrap">
<nav class="toc" aria-label="On this page">{toc}</nav>
<main id="main">
{body}
</main>
</div>
''')

doc("help", "Help - Lowdy Launcher", "How to start a game, sign in, add mods and fix problems in Lowdy Launcher.",
  "Help", "How to get playing, and what to do when something goes wrong.", [
("start", "Start your first game", '''
<ol>
<li>Open Lowdy and choose <b>New instance</b>.</li>
<li>Give it a name and pick a version. The newest release is already selected.</li>
<li>Choose <b>Create</b>, then <b>Play</b>. Without an account the button says <b>Play demo</b>.</li>
</ol>
<p>The first start downloads the game and Java, which can take several minutes. After that it only downloads what is missing.</p>'''),
("sign-in", "Sign in", '''
<ol>
<li>Choose <b>Sign in</b> at the bottom left.</li>
<li>Choose <b>Copy code and open page</b>. Your browser opens a Microsoft page.</li>
<li>Paste the code there and sign in with the account that owns Minecraft: Java Edition.</li>
<li>Go back to Lowdy. Your player name appears when it’s done.</li>
</ol>
<p>Only enter a code that your own copy of Lowdy is showing you. If someone sends you a code to enter, don’t: it would sign them in to your account.</p>'''),
("mods", "Add Fabric mods", '''
<ol>
<li>Tick <b>Use the Fabric mod loader</b> when you create an instance, or turn it on later with <b>Edit</b>.</li>
<li>Choose <b>Mods</b> to open the instance’s mods folder.</li>
<li>Put your mod files in it, then choose <b>Play</b>.</li>
</ol>
<p>A mod must match both your Minecraft version and Fabric. Many mods also need a separate mod called Fabric API. Mods can run any code on your computer, so only use ones from sources you trust.</p>'''),
("problems", "Fix a problem", '''
<h3>The game crashes or won’t start</h3>
<p>Read the last lines of the log in Lowdy. If you use mods, take out the newest one and try again. If you don’t, choose <b>Repair</b>.</p>
<h3>The game is slow or runs out of memory</h3>
<p>Change <b>Memory for the game</b> in Settings. Leave at least 2 to 4 GB for Windows itself.</p>
<h3>Windows warns about the program</h3>
<p>Windows shows “Windows protected your PC” for programs it doesn’t know. Check that you downloaded Lowdy from lowdy.net and that the SHA-256 matches the one on the download section before you continue.</p>
<h3>Sign-in says the account doesn’t own the game</h3>
<p>Make sure you used the Microsoft account you bought Minecraft: Java Edition with.</p>'''),
("files", "Find your files", '''
<p>Choose <b>Folder</b> in Lowdy to open an instance. Worlds are in <code>saves</code>, mods in <code>mods</code> and screenshots in <code>screenshots</code>.</p>
<p>Everything Lowdy stores is in <code>%LOCALAPPDATA%\\LowdyLauncher\\data</code>. To back up an instance, copy its folder while the game is closed.</p>
<p>Back up your worlds before you change an instance’s version. Minecraft converts worlds to the new version, and they may not open in the old one again.</p>'''),
("remove", "Remove Lowdy", '''
<p>Copy any worlds you want to keep. Then delete <code>lowdy-launcher.exe</code> and the <code>LowdyLauncher</code> folder in <code>%LOCALAPPDATA%</code>.</p>'''),
])

doc("privacy", "Privacy - Lowdy Launcher", "What Lowdy Launcher stores on your computer, which services it connects to, and what this website collects.",
  "Privacy", "Lowdy has no servers of its own, no ads and no tracking. What it knows stays on your computer.", [
("stores", "What Lowdy stores", '''
<p>These stay on your computer:</p>
<ul>
<li>Your player name, player ID and sign-in tokens. On Windows they are encrypted for your Windows account.</li>
<li>Your settings and list of instances.</li>
<li>The game, Java, and everything in your instances, such as worlds and mods.</li>
</ul>
<p>Lowdy never sees your Microsoft password. You type it on Microsoft’s page, in your own browser.</p>'''),
("connects", "What Lowdy connects to", '''
<ul>
<li><b>Microsoft and Xbox Live</b>, when you sign in and when a sign-in needs renewing.</li>
<li><b>Minecraft services</b>, to check that you own the game and get your player name.</li>
<li><b>Mojang</b>, to download the version list, the game and Java.</li>
<li><b>Fabric</b>, only for instances that use it.</li>
</ul>
<p>As with any connection, these services can see your IP address. Their own privacy policies cover what they do with it. Minecraft itself, and any mods you add, make connections that Lowdy doesn’t control.</p>'''),
("access", "How your Microsoft account is used", '''
<p>Lowdy asks for permission to sign you in to Xbox Live and to stay signed in. It uses that only to start Minecraft as you. It can’t read your email, files or contacts.</p>'''),
("delete", "How to remove your data", '''
<p>Choose <b>Sign out</b> in Lowdy to delete the saved sign-in from your computer. You can also remove Lowdy’s access in your Microsoft account, under the apps you’ve given access to.</p>
<p>To delete everything, follow <a href="help.html#remove">the steps to remove Lowdy</a>.</p>'''),
("website", "This website", '''
<p>lowdy.net sets no cookies and uses no analytics. The company that hosts the site may keep standard logs, which can include your IP address.</p>'''),
("changes", "Changes to this page", '''
<p>If what Lowdy stores or connects to changes, this page will change with it. Last updated 16 December 2026.</p>'''),
])

page("404", "Page not found - Lowdy Launcher", "This page does not exist.", '''
<div class="page-head">
{{top}}
<main id="main" class="title wrap"><h1>There’s no page here</h1><p>The address may be mistyped, or the page has moved. <a href="index.html">Go to the home page</a> or <a href="help.html">look in the help</a>.</p></main>
</div>
''')
