/* Service Worker von STUDDY – nur für /STUDDY/.
 * Netzwerk zuerst, offline aus dem Cache. Alle Cache-Namen beginnen mit „studdy-“,
 * beim Aufräumen werden nur eigene alte Caches gelöscht.
 * Die Karteikarten-App auf derselben Adresse löscht bei ihren Updates fremde Caches.
 * Deshalb füllt die App beim Start (Nachricht „warm“) den Cache neu, wenn er fehlt.
 * Fortschritt liegt nie im Cache, sondern im localStorage.
 */
const CACHE = 'studdy-v12';
const SHELL = [
  './', 'index.html', 'style.css', 'app.js', 'manifest.webmanifest', 'data/plan.json', 'data/prognose.json',
  'katex/katex.min.js', 'katex/katex.min.css',
  'icons/logo.svg', 'icons/buddy.svg', 'icons/buddy-ruhe.svg', 'icons/favicon.svg', 'icons/favicon-32.png', 'icons/icon-192.png', 'icons/icon-512.png', 'icons/maskable-512.png',
  'fonts/nunito-latin-700-normal.woff2', 'fonts/nunito-latin-800-normal.woff2', 'fonts/nunito-latin-900-normal.woff2',
  'fonts/inter-latin-400-normal.woff2', 'fonts/inter-latin-500-normal.woff2', 'fonts/inter-latin-600-normal.woff2', 'fonts/inter-latin-700-normal.woff2',
];

const tryAdd = (c, urls) => Promise.allSettled(urls.map(u =>
  fetch(new Request(u, { cache: 'reload' })).then(r => { if (r.ok) return c.put(new URL(u, self.registration.scope).href, r); })));

// Alles, was die App offline braucht: Hülle, Plan, alle Blöcke, deren Bilder, KaTeX-Schriften
async function fill() {
  const c = await caches.open(CACHE);
  await tryAdd(c, SHELL);
  const planRes = await c.match(new URL('data/plan.json', self.registration.scope).href);
  if (planRes) {
    const plan = await planRes.json();
    const ids = [...new Set(plan.tage.flatMap(t => t.bloecke || []))];
    await tryAdd(c, ids.map(id => 'data/bloecke/' + id + '.json'));
    const imgs = new Set();
    for (const id of ids) {
      const r = await c.match(new URL('data/bloecke/' + id + '.json', self.registration.scope).href);
      if (!r) continue;
      for (const m of (await r.text()).matchAll(/"((?:schaltbilder|bilder)\/[^"\s]+\.(?:svg|png|webp|jpe?g))"/g)) imgs.add(m[1]);
    }
    await tryAdd(c, [...imgs]);
  }
  const css = await c.match(new URL('katex/katex.min.css', self.registration.scope).href);
  if (css) {
    const fonts = [...(await css.text()).matchAll(/url\((fonts\/[^)]+\.woff2)\)/g)].map(m => 'katex/' + m[1]);
    await tryAdd(c, [...new Set(fonts)]);
  }
}

self.addEventListener('install', e => { e.waitUntil(fill().then(() => self.skipWaiting())); });

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k.startsWith('studdy-') && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('message', e => {
  const d = e.data || {};
  if (d.type === 'warm') {
    e.waitUntil(caches.has(CACHE).then(async has => {
      if (!has) return fill();
      const c = await caches.open(CACHE);
      if (!(await c.match(new URL('app.js', self.registration.scope).href))) return fill();
    }));
  } else if (d.type === 'cache' && Array.isArray(d.urls)) {
    e.waitUntil(caches.open(CACHE).then(async c => {
      const miss = [];
      for (const u of d.urls) if (!(await c.match(new URL(u, self.registration.scope).href))) miss.push(u);
      return tryAdd(c, miss);
    }));
  }
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin || !url.href.startsWith(self.registration.scope)) return;
  const key = req.mode === 'navigate' ? self.registration.scope : url.origin + url.pathname;
  const isPage = /\/zf\/.+\.webp$/.test(url.pathname) || /\/(katex|fonts)\//.test(url.pathname);
  if (isPage) {
    // Unveränderliche große Dateien: Cache zuerst
    e.respondWith(caches.match(key).then(hit => hit || fetch(req).then(res => {
      if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(key, copy)); }
      return res;
    })));
    return;
  }
  e.respondWith(fetch(req, { cache: 'no-cache' }).then(res => {
    if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(key, copy)); }
    return res;
  }).catch(() => caches.match(key).then(r => r || (req.mode === 'navigate' ? caches.match(self.registration.scope) : undefined)).then(r => r || Response.error())));
});
