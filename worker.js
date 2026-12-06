// 1) Redirect 301 verso la pagina unica del modello (anni precedenti e vecchi confronti anno su anno).
//    La mappa è generata da scripts/genera_schede.py in data/redirect_modelli.json.
// 2) Pagine in inglese: per chi visita dal Regno Unito (e Irlanda) i link Amazon.com diventano Amazon.co.uk
//    con il codice di affiliazione britannico.
import mappa from "./data/redirect_modelli.json";

const UK = { host: "www.amazon.co.uk", tag: "padelmetrix0c-21" };
const PAESI_UK = new Set(["GB", "IE"]);

class LinkAmazonUK {
  element(el) {
    const href = el.getAttribute("href");
    if (!href || !href.includes("amazon.com")) return;
    try {
      const u = new URL(href);
      if (u.hostname !== "www.amazon.com" && u.hostname !== "amazon.com") return;
      u.hostname = UK.host;
      u.searchParams.set("tag", UK.tag);
      el.setAttribute("href", u.toString());
    } catch (e) {
      /* link non valido: lo lasciamo com'è */
    }
  }
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    let path = url.pathname;
    if (!path.endsWith("/")) path += "/";
    const dest = mappa[path];
    if (dest) {
      return Response.redirect(new URL(dest + url.search, url.origin).toString(), 301);
    }
    const res = await env.ASSETS.fetch(request);
    const paese = request.cf && request.cf.country;
    const html = (res.headers.get("content-type") || "").includes("text/html");
    if (url.pathname.startsWith("/en/") && PAESI_UK.has(paese) && html) {
      const out = new HTMLRewriter().on('a[href*="amazon.com"]', new LinkAmazonUK()).transform(res);
      const r = new Response(out.body, out);
      r.headers.set("Vary", "Accept-Encoding");
      r.headers.set("Cache-Control", "private, max-age=0, must-revalidate");
      return r;
    }
    return res;
  },
};
