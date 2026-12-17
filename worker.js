// One folder in "sites" per address: lowdy.app shows sites/home, and
// anything.lowdy.app shows sites/anything. New addresses also go in wrangler.jsonc.
const MAIN = "lowdy.app";
// Addresses from when lowdy.app was the launcher's own site.
const MOVED = /^\/(help|privacy)(\.html)?\/?$|^\/lowdy-launcher(\/|$)/;

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const sub = url.hostname.endsWith("." + MAIN) ? url.hostname.slice(0, -MAIN.length - 1) : "";
    const site = sub && sub !== "www" ? sub : "lowdy-launcher";
    if (site === "home" && MOVED.test(url.pathname)) {
      const path = url.pathname.replace(/^\/lowdy-launcher/, "") || "/";
      return Response.redirect(`https://lowdy-launcher.${MAIN}${path}${url.search}`, 302);
    }
    let path = url.pathname;
    if (path.endsWith("/")) path += "index.html";
    else if (!path.split("/").pop().includes(".")) path += ".html";
    const get = (file) => env.ASSETS.fetch(new Request(new URL(`/${site}${file}`, url), request));
    const found = await get(path);
    if (found.status !== 404) return found;
    const missing = await get("/404.html");
    return new Response(missing.body, { status: 404, headers: missing.headers });
  },
};
