// Dateien > 25 MiB (Cloudflare-Pages-Grenze) liegen auf dem Medien-Host (Hetzner, seit 05.12.2026).
// Statische Dateien kommen wie bisher aus dem Build; nur bei 404 wird die Datei vom Medien-Host durchgereicht,
// damit alte Post-URLs (Buffer, Crucible-Posts, story-serien) unter codechaos-official.de/images/social/ weiter 200 liefern.
const MEDIEN = "https://medien.codechaos-official.de/cc";

export async function onRequest(ctx) {
  const statisch = await ctx.next();
  if (statisch.status !== 404) return statisch;
  const { pathname } = new URL(ctx.request.url);
  if (!/^\/images\/social\/[A-Za-z0-9._-]+\.(mp4|mov|jpg|jpeg|png|webp)$/.test(pathname)) return statisch;
  const kopf = new Headers();
  const range = ctx.request.headers.get("range");
  if (range) kopf.set("range", range);
  const quelle = await fetch(MEDIEN + pathname, { method: ctx.request.method, headers: kopf, cache: "no-store" });
  if (!quelle.ok && quelle.status !== 206) return statisch;
  const antwort = new Headers();
  for (const k of ["content-type", "content-length", "content-range", "accept-ranges", "last-modified", "etag"]) {
    const v = quelle.headers.get(k);
    if (v) antwort.set(k, v);
  }
  antwort.set("cache-control", "no-store");
  return new Response(quelle.body, { status: quelle.status, headers: antwort });
}
