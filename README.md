# Lowdy's websites

| Address | Folder | Text |
|---|---|---|
| lowdy.app | `sites/home` | `pages/home.py` |
| lowdy-launcher.lowdy.app | `sites/lowdy-launcher` | `pages/lowdy-launcher.py` |
| lowdy-roblox.lowdy.app | `sites/lowdy-roblox` | `pages/lowdy-roblox.py` |

Cloudflare puts every push to `main` online. After changing a file in `pages`, run it with Python.

## Add an app

1. Make a folder with its name in `sites`, such as `sites/my-app`, with an `index.html`.
2. Add `{ "pattern": "my-app.lowdy.app", "custom_domain": true }` to `routes` in `wrangler.jsonc`.
3. Add it to `APPS` in `pages/home.py`, with a picture in `sites/home/assets`, and run `python3 pages/home.py`.

The launcher's download button gets `lowdy-launcher-setup.exe` from https://github.com/IAmDrCat/Lowdy-launcher, with a link to `lowdy-launcher-windows.zip` for people who don't want Setup.

Lowdy for Roblox's download button opens the newest release of https://github.com/IAmDrCat/Lowdy-Account-Manager-Roblox-, and `sites/lowdy-roblox/assets/latest.js` points it at the installer itself.

Coded by Claude, Anthropic's AI. Not an Anthropic product.
