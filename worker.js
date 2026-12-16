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
    // 0) Dominio senza www: un solo indirizzo per Google (301 verso www.padelmetrix.com)
    if (url.hostname === "padelmetrix.com") {
      url.hostname = "www.padelmetrix.com";
      url.protocol = "https:";
      return Response.redirect(url.toString(), 301);
    }
    // 0b) Radice: i browser che dichiarano it/en/es/fr vanno alla loro lingua (302);
    //     chi non dichiara la lingua (Googlebot) riceve la pagina radice vera, x-default del sito.
    if (url.pathname === "/") {
      const lingua = (request.headers.get("Accept-Language") || "").slice(0, 2).toLowerCase();
      const dest = { it: "/it/", en: "/en/", es: "/es/", fr: "/fr/" }[lingua];
      if (dest) {
        return new Response(null, {
          status: 302,
          headers: { Location: dest + url.search, Vary: "Accept-Language", "Cache-Control": "private, max-age=0" },
        });
      }
      const pagina = await env.ASSETS.fetch(request);
      const r = new Response(pagina.body, pagina);
      r.headers.set("Vary", "Accept-Language");
      return r;
    }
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
