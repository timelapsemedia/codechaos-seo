// Cloudflare Pages Function (05.12.2026): Google-Search-Console-Verifizierungsdatei ohne Umleitung ausliefern.
// Pages leitet /x.html sonst per 308 auf /x um; laut Google-Hilfe 9008080 folgt die HTML-Datei-Pruefung Umleitungen evtl. nicht.
export function onRequest() {
  return new Response("google-site-verification: googleb1cf9a94c5d3cb74.html", {
    headers: { "content-type": "text/html; charset=utf-8" },
  });
}
