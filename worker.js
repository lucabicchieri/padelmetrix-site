// Redirect 301 verso la pagina unica del modello (anni precedenti e vecchi confronti anno su anno).
// La mappa è generata da scripts/genera_schede.py in data/redirect_modelli.json.
// Il worker entra in gioco solo quando nessun file statico corrisponde all'indirizzo richiesto.
import mappa from "./data/redirect_modelli.json";

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    let path = url.pathname;
    if (!path.endsWith("/")) path += "/";
    const dest = mappa[path];
    if (dest) {
      return Response.redirect(new URL(dest + url.search, url.origin).toString(), 301);
    }
    return env.ASSETS.fetch(request);
  },
};
