/* STUDDY – zwei Lernblöcke am Tag.
 * Plan, Inhalte und Programm sind getrennt: data/plan.json (Tage) und data/bloecke/<id>.json (Blöcke).
 * Ein neuer Block braucht nur eine neue JSON-Datei und einen Eintrag in plan.json.
 * Fortschritt liegt nur im localStorage (Schlüssel „studdy.…“), nie im Cache.
 */
(() => {
  'use strict';
  const APP_URL = 'https://superpuff027.github.io/STUDDY/';
  const KEY = 'studdy.state';
  const app = document.getElementById('app');
  const overlay = document.getElementById('overlay');
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Hilfen ---------- */
  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const $ = (sel, root = document) => root.querySelector(sel);
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

  function tex(src, display) {
    if (window.katex) {
      try { return katex.renderToString(src, { displayMode: display, throwOnError: false, output: 'html' }); } catch (e) { /* unten */ }
    }
    return '<code>' + esc(src) + '</code>';
  }
  // Inline: `code`, $…$, $$…$$, **fett**, [Text](#ziel)
  function fmt(s) {
    const keep = [];
    const hold = html => '\u0000' + (keep.push(html) - 1) + '\u0000';
    let t = String(s == null ? '' : s)
      .replace(/`([^`]+)`/g, (m, c) => hold('<code>' + esc(c) + '</code>'))
      .replace(/\$\$([^$]+?)\$\$|\$([^$\n]+?)\$/g, (m, d, i) => hold(tex(d != null ? d : i, d != null)));
    t = esc(t).replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
      .replace(/\[([^\]]+)\]\((#[^)\s]*)\)/g, '<a href="$2">$1</a>');
    return t.replace(/\u0000(\d+)\u0000/g, (m, n) => keep[+n]);
  }
  // Blöcke: Absätze (Leerzeile), "- " Listen, "1. " Listen, ```code```
  function rich(text) {
    const src = String(text || '').trim();
    if (!src) return '';
    const parts = src.split(/```/);
    return parts.map((p, i) => i % 2 ? '<pre><code>' + esc(p.replace(/^\w*\n/, '')) + '</code></pre>' : richPlain(p)).join('');
  }
  function richPlain(src) {
    const kind = l => /^\s*[-•]\s+/.test(l) ? 'ul' : /^\s*\d+[.)]\s+/.test(l) ? 'ol' : 'p';
    return src.trim().split(/\n\s*\n/).filter(Boolean).map(b => {
      // Zeilen in Gruppen gleicher Art (Absatz, Aufzählung, Nummerierung) teilen
      const groups = [];
      for (const l of b.split('\n')) {
        const k = kind(l), g = groups[groups.length - 1];
        if (g && g.k === k) g.lines.push(l); else groups.push({ k, lines: [l] });
      }
      return groups.map(g => g.k === 'p' ? '<p>' + g.lines.map(fmt).join('<br>') + '</p>'
        : `<${g.k}>` + g.lines.map(l => '<li>' + fmt(l.replace(/^\s*(?:[-•]|\d+[.)])\s+/, '')) + '</li>').join('') + `</${g.k}>`).join('');
    }).join('');
  }
  // Formeln brechen nie um. Zu breite Formeln werden verkleinert (bis 60 %), danach notfalls quer scrollbar.
  function fitMath(root = document) {
    root.querySelectorAll('.katex-display').forEach(d => {
      const k = d.firstElementChild; if (!k) return;
      k.style.fontSize = '';
      let f = 1;
      while (d.scrollWidth > d.clientWidth + 1 && f > 0.6) { f = Math.max(0.6, f - 0.04); k.style.fontSize = f + 'em'; }
    });
    root.querySelectorAll('.katex').forEach(k => {
      if (k.closest('.katex-display')) return;
      const box = k.parentElement && k.parentElement.closest('p, li, .t, .frage, .part, .opt, .q, .a, .s, td, div');
      if (!box) return;
      k.style.fontSize = '';
      let f = 1.06;
      while (k.getBoundingClientRect().width > box.clientWidth + 1 && f > 0.62) { f -= 0.04; k.style.fontSize = f + 'em'; }
    });
  }
  let fitTimer;
  const refit = () => { clearTimeout(fitTimer); fitTimer = setTimeout(() => fitMath(document), 60); };
  addEventListener('resize', refit);
  if (document.fonts) document.fonts.addEventListener('loadingdone', refit);

  function toast(msg) {
    const t = document.createElement('div'); t.className = 'toast'; t.textContent = msg;
    document.body.appendChild(t); setTimeout(() => t.remove(), 3200);
  }

  /* ---------- Datum (Europe/Berlin, zum Testen ?datum=JJJJ-MM-TT) ---------- */
  const WD = ['Sonntag', 'Montag', 'Dienstag', 'Mittwoch', 'Donnerstag', 'Freitag', 'Samstag'];
  const WDS = ['So', 'Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa'];
  const MON = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember'];
  function today() {
    const q = new URLSearchParams(location.search).get('datum');
    if (q && /^\d{4}-\d{2}-\d{2}$/.test(q)) return q;
    return new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Berlin', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date());
  }
  const D = s => new Date(s + 'T12:00:00Z');
  const iso = d => d.toISOString().slice(0, 10);
  const addDays = (s, n) => { const d = D(s); d.setUTCDate(d.getUTCDate() + n); return iso(d); };
  const longDate = s => { const d = D(s); return `${WD[d.getUTCDay()]}, ${d.getUTCDate()}. ${MON[d.getUTCMonth()]}`; };
  const shortDate = s => { const d = D(s); return `${WDS[d.getUTCDay()]} ${d.getUTCDate()}.${d.getUTCMonth() + 1}.`; };

  /* ---------- Speicher ---------- */
  let state;
  function loadState() {
    try { state = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { state = {}; }
    norm();
  }
  function norm() {
    state.v = 1; state.bl = state.bl || {}; state.set = Object.assign({ t1: '10:00', t2: '14:00' }, state.set || {});
  }
  function save() {
    const json = JSON.stringify(state);
    try { localStorage.setItem(KEY, json); } catch (e) { toast('Speichern fehlgeschlagen'); }
    idbPut(json);
  }
  // Zweite Kopie in IndexedDB: Falls localStorage leer ist (z. B. von einer anderen App auf derselben Adresse geleert), stellt boot() daraus wieder her.
  function idb() {
    return new Promise((res, rej) => {
      if (!window.indexedDB) return rej(new Error('kein IndexedDB'));
      const r = indexedDB.open('studdy', 1);
      r.onupgradeneeded = () => r.result.createObjectStore('kv');
      r.onsuccess = () => res(r.result); r.onerror = () => rej(r.error);
    });
  }
  function idbPut(json) { idb().then(db => { const tx = db.transaction('kv', 'readwrite'); tx.objectStore('kv').put(json, KEY); tx.oncomplete = () => db.close(); }).catch(() => {}); }
  function idbGet() { return idb().then(db => new Promise(res => { const r = db.transaction('kv').objectStore('kv').get(KEY); r.onsuccess = () => { res(r.result || null); db.close(); }; r.onerror = () => { res(null); db.close(); }; })).catch(() => null); }
  async function restoreIfLost() {
    if (localStorage.getItem(KEY)) { if (!(await idbGet())) idbPut(localStorage.getItem(KEY)); return; }
    const json = await idbGet();
    if (json) { try { localStorage.setItem(KEY, json); state = JSON.parse(json); norm(); } catch (e) { /* egal */ } }
  }
  // Dauerhaften Speicher anfragen, damit der Browser die Daten nicht bei Platzmangel löscht
  let persisted = null;
  async function askPersist() {
    try {
      if (!navigator.storage || !navigator.storage.persist) return;
      persisted = await navigator.storage.persisted();
      if (!persisted) persisted = await navigator.storage.persist();
    } catch (e) { /* egal */ }
  }
  const bs = id => (state.bl[id] = state.bl[id] || {});

  /* ---------- Daten ---------- */
  let plan, blocks = {};
  const fach = id => (plan.faecher[id] || { name: id, farbe: '#ddd' });
  const fc = id => `--fc:${fach(id).farbe}`;

  async function loadData() {
    const r = await fetch('data/plan.json', { cache: 'no-cache' });
    plan = await r.json();
    const ids = [...new Set(plan.tage.flatMap(t => t.bloecke || []))];
    await Promise.all(ids.map(async id => {
      try { const rr = await fetch('data/bloecke/' + id + '.json', { cache: 'no-cache' }); blocks[id] = await rr.json(); }
      catch (e) { console.warn('Block fehlt', id); }
    }));
  }

  function dayInfo(date) {
    const t = plan.tage.find(x => x.datum === date);
    if (t) return Object.assign({ art: (t.bloecke && t.bloecke.length) ? 'lern' : 'frei' }, t);
    const z = plan.zeitraeume.find(z => date >= z.von && date <= z.bis);
    if (z) return (z.frei || []).includes(date) ? { datum: date, art: 'frei', zeitraum: z } : { datum: date, art: 'offen', zeitraum: z };
    return { datum: date, art: date < plan.start ? 'vorher' : 'nachher' };
  }
  const dayBlocks = t => (t.bloecke || []).map(id => blocks[id]).filter(Boolean);
  function nextLearnDay(from) {
    return plan.tage.filter(t => t.datum > from && (t.bloecke || []).length).sort((a, b) => a.datum < b.datum ? -1 : 1)[0];
  }

  /* ---------- Fortschritt ---------- */
  const kern = b => (b.aufgaben || []).filter(a => a.stufe !== 'bonus');
  const isOn = (b, kind, it) => { const s = bs(b.id)[kind] || {}; return it.id in s ? !!s[it.id] : !!it.erledigt; };
  function progress(b) {
    const th = b.themen || [], k = kern(b), q = (b.fragen || []).length ? 1 : 0;
    const total = th.length + k.length + q;
    const done = th.filter(t => isOn(b, 'th', t)).length + k.filter(a => isOn(b, 'au', a)).length + (q && bs(b.id).quiz ? 1 : 0);
    return total ? done / total : 0;
  }
  function isDone(b) {
    if ((b.fragen || []).length) return !!bs(b.id).quiz;
    return progress(b) >= 1;
  }

  /* ---------- Symbole ---------- */
  const ICON = {
    dots: '<svg viewBox="0 0 24 24" fill="currentColor"><circle cx="5" cy="12" r="2.2"/><circle cx="12" cy="12" r="2.2"/><circle cx="19" cy="12" r="2.2"/></svg>',
    back: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>',
    x: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>',
    check: '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
    down: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>',
    go: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg>',
  };
  const SYM = {
    schaltungstheorie: '<path d="M2 12h4l1.6-4.5 3.2 9 3.2-9 3.2 9L18.8 12H22"/>',
    analysis: '<path d="M16 3.5c-2.3-1.2-4.5.2-4.5 3.3v10.4c0 3.1-2.2 4.5-4.5 3.3"/>',
    linalg: '<path d="M7.5 4H4v16h3.5M16.5 4H20v16h-3.5"/><circle cx="9.5" cy="9" r="1" fill="currentColor"/><circle cx="14.5" cy="9" r="1" fill="currentColor"/><circle cx="9.5" cy="15" r="1" fill="currentColor"/><circle cx="14.5" cy="15" r="1" fill="currentColor"/>',
    digitaltechnik: '<path d="M5 5.5h6.5a6.5 6.5 0 0 1 0 13H5z"/><path d="M18 12h4M1.5 9H5M1.5 15H5"/>',
    computertechnik: '<rect x="6" y="6" width="12" height="12" rx="2.5"/><path d="M9.5 2.5V6M14.5 2.5V6M9.5 18v3.5M14.5 18v3.5M2.5 9.5H6M2.5 14.5H6M18 9.5h3.5M18 14.5h3.5"/>',
    programmieren: '<path d="M9 3.5c-2 0-3 1-3 3v2.3c0 1.6-1 3.2-3 3.2 2 0 3 1.6 3 3.2v2.3c0 2 1 3 3 3M15 3.5c2 0 3 1 3 3v2.3c0 1.6 1 3.2 3 3.2-2 0-3 1.6-3 3.2v2.3c0 2-1 3-3 3"/>',
  };
  const sym = id => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${SYM[id] || '<circle cx="12" cy="12" r="6"/>'}</svg>`;
  const chip = f => `<span class="chip" style="${fc(f)}">${sym(f)}${esc(fach(f).kurz || fach(f).name)}</span>`;

  /* ---------- Router ---------- */
  function go(hash) { if (location.hash === hash) route(); else location.hash = hash; }
  addEventListener('hashchange', route);
  function route() {
    const h = decodeURIComponent(location.hash.replace(/^#\/?/, ''));
    const [a, b, c] = h.split('/');
    closeOverlay();
    if (a === 'b' && blocks[b]) {
      renderBlock(blocks[b]);
      if (c === 'folien') openShow(blocks[b]);
      else if (c === 'vorab') openVorab(blocks[b]);
      else if (c === 'quiz') openQuiz(blocks[b]);
    } else if (a === 'menu') { renderToday(); openMenu(b === 'hinter' ? 'hinter' : 'vor'); }
    else if (a === 'zf' && b) renderPages(b, +c || 1);
    else if (a === 'zf') renderZfList();
    else if (a === 'kz' && blocks[b]) renderShort(blocks[b]);
    else if (a === 'set') renderSettings();
    else if (a === 'prog') renderPrognose();
    else renderToday();
    if (!c) scrollTo(0, 0);
    refit();
  }

  function topbar(left, title, right = '') {
    return `<div class="top">${left}<div class="title">${title || ''}</div>${right || '<span style="width:46px"></span>'}</div>`;
  }
  const menuBtn = `<button class="iconbtn" data-go="#menu" aria-label="Menü öffnen">${ICON.dots}</button>`;
  const backBtn = (to = '#') => `<button class="iconbtn" data-go="${to}" aria-label="Zurück">${ICON.back}</button>`;
  const brand = `<div class="brand"><img src="icons/logo.svg" alt="">STUDDY</div>`;

  /* ---------- Heute ---------- */
  function blockCard(b) {
    const p = progress(b), done = isDone(b);
    return `<div class="bcwrap fade-in" style="${fc(b.fach)}"><button class="blockcard" data-go="#b/${esc(b.id)}">
      <div class="band"><span class="sym">${sym(b.fach)}</span><span class="fach">${esc(fach(b.fach).name)}</span><span class="nr">Block ${b.block}</span></div>
      <div class="body"><h2>${fmt(b.titel)}</h2><p>${fmt(b.beschreibung)}</p>
      <div class="meta"><span>${Math.round((b.dauerMin || 120) / 60)} h</span><div class="bar"><i style="width:${Math.round(p * 100)}%"></i></div>
      ${done ? '<span class="pill done">fertig</span>' : `<span>${Math.round(p * 100)} %</span>`}</div></div></button>${quickRow(b)}</div>`;
  }
  // Direkt-Knöpfe unter der Blockkarte: Abfrage, Slideshow, Abschlussabfrage
  function quickRow(b) {
    const s = bs(b.id), btn = (step, label, ok) => `<button class="qb ${ok ? 'done' : ''}" data-go="#b/${esc(b.id)}/${step}">${ok ? ICON.check || '' : ''}${label}</button>`;
    const q = [];
    if (hasVorab(b)) q.push(btn('vorab', 'Abfrage vorher', s.vorab));
    if ((b.folien || []).length) q.push(btn('folien', 'Slideshow', s.seen));
    if ((b.fragen || []).length) q.push(btn('quiz', 'Abschlussabfrage', s.quiz));
    if (q.length) return `<div class="quick">${q.join('')}</div>`;
    if (!(b.themen || []).length) return '<div class="quick none">Altklausur-Tag: keine Slideshow und keine Abfrage. Die Aufgaben stehen im Block.</div>';
    return '<div class="quick none">Slideshow und Abfrage für diesen Block kommen noch.</div>';
  }
  function renderToday() {
    const d = today(), t = dayInfo(d);
    let body = '';
    if (t.art === 'lern') {
      const bl = dayBlocks(t);
      const allDone = bl.length && bl.every(isDone);
      body = `<div class="date">${esc(longDate(d))}</div><p class="lead">${fmt(t.satz || 'Zwei Blöcke, je zwei Stunden.')}</p>` + bl.map(blockCard).join('');
      if (allDone) {
        const n = nextLearnDay(d);
        body += `<div class="calm fade-in"><img class="buddy" src="icons/buddy.svg" alt=""><h2>Beide Blöcke geschafft</h2><p>Zwei neue Steine liegen auf deinem Turm.</p>${n ? nextBox(n) : ''}</div>`;
      }
    } else if (t.art === 'frei') {
      const n = nextLearnDay(d);
      body = `<div class="date">${esc(longDate(d))}</div><div class="calm fade-in"><img class="buddy" src="icons/buddy-ruhe.svg" alt=""><h2>Heute ist frei</h2><p>Kein Block heute. Erhol dich.</p>${n ? nextBox(n) : ''}</div>`;
    } else if (t.art === 'klausur') {
      body = `<div class="date">${esc(longDate(d))}</div><div class="calm fade-in" style="background:#1F1A3D;color:#fff"><img class="buddy" src="icons/buddy.svg" alt=""><div class="chips" style="justify-content:center;margin-bottom:10px">${(t.faecher || []).map(chip).join('')}</div><h2>${esc(t.titel || 'Klausur')}</h2><p style="color:#CFC8F2">Viel Erfolg.</p></div>`;
    } else if (t.art === 'probe') {
      body = `<div class="date">${esc(longDate(d))}</div><div class="calm fade-in"><div class="chips" style="justify-content:center;margin-bottom:10px">${(t.faecher || []).map(chip).join('')}</div><h2>${esc(t.titel)}</h2><p>${fmt(t.satz || 'Unter Klausurbedingungen: Zeit stoppen, keine Hilfsmittel, danach mit der Lösung vergleichen.')}</p></div>`;
    } else if (t.art === 'offen') {
      body = `<div class="date">${esc(longDate(d))}</div><div class="calm fade-in"><h2>Noch keine Blöcke</h2><p>Für diesen Zeitraum stehen erst die Schwerpunkte fest.</p>${periodBox(t.zeitraum)}</div>`;
    } else if (t.art === 'vorher') {
      body = `<div class="date">${esc(longDate(d))}</div><div class="calm"><h2>Der Plan beginnt am ${esc(shortDate(plan.start))}</h2></div>`;
    } else {
      body = `<div class="date">${esc(longDate(d))}</div><div class="calm"><img class="buddy" src="icons/buddy.svg" alt=""><h2>Alle Klausuren sind vorbei</h2><p>Dein Turm hat ${countDone()} Steine.</p></div>`;
    }
    app.innerHTML = topbar(menuBtn, '', brand) + body + backupHint();
  }
  // Nach 3 fertigen Blöcken und dann alle 7 Tage an eine Sicherungsdatei erinnern
  function backupHint() {
    const n = countDone(); if (n < 3) return '';
    if (state.lastExport && addDays(state.lastExport, 7) > today()) return '';
    return `<div class="next" style="margin-top:14px"><div class="k">Sicherung</div><p style="margin:6px 0 10px">${state.lastExport ? `Deine letzte Sicherung ist vom ${esc(shortDate(state.lastExport))}.` : 'Du hast schon ' + n + ' Blöcke geschafft und noch keine Sicherung.'} Eine Datei in Google Drive schützt deinen Stand, falls Chrome seine Daten verliert.</p><button class="btn soft wide" data-act="export">Jetzt sichern</button></div>`;
  }
  function nextBox(n) {
    return `<div class="next"><div class="k">Nächster Lerntag · ${esc(shortDate(n.datum))}</div>${dayBlocks(n).map(b => `<div style="margin-top:6px">${chip(b.fach)} <span style="font-weight:600">${fmt(b.titel)}</span></div>`).join('')}</div>`;
  }
  function periodBox(z) {
    return `<div class="next"><div class="k">${esc(shortDate(z.von))} bis ${esc(shortDate(z.bis))}</div>${(z.schwerpunkte || []).map(s => `<div style="margin-top:6px">${chip(s.fach)} ${fmt(s.text)}</div>`).join('')}</div>`;
  }
  function countDone() { return Object.values(blocks).filter(isDone).length; }

  /* ---------- Menü ---------- */
  let menuTab = 'vor';
  function openMenu(tab) {
    menuTab = tab || menuTab;
    showOverlay(`<div class="screen menu"><div class="inner">${topbar(`<button class="iconbtn" data-close aria-label="Menü schließen">${ICON.x}</button>`, 'Menü')}
      ${towerHtml()}
      <div class="tabs" role="tablist"><button role="tab" class="${menuTab === 'vor' ? 'on' : ''}" data-tab="vor">Vor mir</button><button role="tab" class="${menuTab === 'hinter' ? 'on' : ''}" data-tab="hinter">Hinter mir</button></div>
      <div id="daylist">${menuTab === 'vor' ? listAhead() : listBehind()}</div>
      <div class="links"><button data-go="#zf">Zusammenfassungen</button><button data-go="#prog">Prognose</button><button data-go="#set">Einstellungen</button><button data-go="#set/daten">Daten sichern</button></div>
    </div></div>`);
  }
  function towerHtml() {
    const done = Object.values(blocks).filter(isDone).sort((a, b) => (a.datum + a.block) < (b.datum + b.block) ? -1 : 1);
    const stones = done.slice(-14).map((b, i) => `<span class="stone" style="${fc(b.fach)};animation-delay:${i * 40}ms"></span>`).join('');
    return `<div class="towerbox"><div class="tower">${stones || '<span class="empty">Noch kein Stein</span>'}</div><div class="tl"><b>${done.length}</b><span>${done.length === 1 ? 'Block fertig' : 'Blöcke fertig'}. Jeder fertige Block legt einen Stein auf den Turm.</span></div></div>`;
  }
  function dayRow(t, isToday) {
    const d = D(t.datum), bl = dayBlocks(t);
    let title, sub = '', cls = '';
    if (t.art === 'frei') { title = 'Ruhetag'; cls = 'rest'; }
    else if (t.art === 'klausur') { title = t.titel; cls = 'exam'; sub = 'Viel Erfolg'; }
    else if (t.art === 'probe') { title = t.titel; sub = 'Probeklausur'; }
    else { title = bl.map(b => b.titel).join(' · '); }
    const dots = bl.length ? `<div class="dots">${bl.map(b => `<span class="chip" style="${fc(b.fach)}">${sym(b.fach)}${isDone(b) ? '✓ ' : ''}${esc(fach(b.fach).kurz || fach(b.fach).name)}</span>`).join('')}</div>` : (t.faecher ? `<div class="dots">${t.faecher.map(chip).join('')}</div>` : '');
    const prev = bl.length ? `<div class="prev">${bl.map(b => {
      const q = bs(b.id).quiz;
      const res = t.datum < today() || q ? `<div class="res">${Math.round(progress(b) * 100)} % abgehakt${q ? ` · Abschlussabfrage ${q.pct} % · ${STUFE[q.stufe].name}` : ''}</div>` : '';
      return `<div class="pb"><b>${fmt(b.titel)}</b><div style="color:var(--ink2)">${fmt(b.beschreibung)}</div>${res}${(b.themen || []).length ? `<ul>${b.themen.map(x => `<li>${fmt(x.titel)}</li>`).join('')}</ul>` : ''}<button class="btn soft" style="min-height:42px;font-size:15px" data-go="#b/${esc(b.id)}">${t.datum < today() ? 'Öffnen und nachholen' : 'Block ansehen'}</button></div>`;
    }).join('')}</div>` : '';
    return `<div class="day ${cls} ${isToday ? 'today' : ''}"><button class="dh" ${bl.length ? 'data-toggle' : ''}><span class="dd"><b>${d.getUTCDate()}</b><span>${WDS[d.getUTCDay()]} ${MON[d.getUTCMonth()].slice(0, 3)}</span></span><span class="di"><div class="t">${fmt(title)}</div>${sub ? `<div class="s">${esc(sub)}</div>` : ''}${dots}</span>${bl.length ? `<span class="more">${ICON.down}</span>` : ''}</button>${prev}</div>`;
  }
  function listAhead() {
    const d0 = today(), end = plan.ende;
    let html = '', seenZ = new Set();
    for (let d = d0 < plan.start ? plan.start : d0; d <= end; d = addDays(d, 1)) {
      const t = dayInfo(d);
      if (t.zeitraum && !plan.tage.find(x => x.datum === d)) {
        if (!seenZ.has(t.zeitraum.von)) {
          seenZ.add(t.zeitraum.von);
          const z = t.zeitraum;
          const fr = (z.frei || []).filter(x => x >= d);
          html += `<div class="period"><div class="t">${esc(shortDate(d))} bis ${esc(shortDate(z.bis))}${fr.length ? ` <span class="tag">frei: ${fr.map(shortDate).join(', ')}</span>` : ''}</div>${(z.schwerpunkte || []).map(s => `<div class="s">${chip(s.fach)} ${fmt(s.text)}</div>`).join('')}<div class="s" style="color:var(--ink3)">${d > z.von ? 'Für diese Tage gibt es noch keine Blöcke.' : 'Die Tagesblöcke kommen noch.'}</div></div>`;
        }
        continue;
      }
      if (t.art === 'vorher' || t.art === 'nachher') continue;
      html += dayRow(t, d === d0);
    }
    return html || '<p class="note">Nichts mehr geplant.</p>';
  }
  function listBehind() {
    const d0 = today();
    const past = plan.tage.filter(t => t.datum < d0).sort((a, b) => a.datum < b.datum ? 1 : -1);
    return past.length ? past.map(t => dayRow(Object.assign({ art: (t.bloecke || []).length ? 'lern' : 'frei' }, t), false)).join('') : '<p class="note">Noch keine vergangenen Tage.</p>';
  }

  /* ---------- Block ---------- */
  function vorabSource(b) {
    const src = b.abfrageVon && blocks[b.abfrageVon];
    if (!src || !(src.fragen || []).length) return null;
    return src;
  }
  // Abfrage vorher: Wiederholung vom letzten Lerntag und/oder Einstiegsfragen zum heutigen Block
  const hasVorab = b => !!(vorabSource(b) || (b.fragen || []).length);
  function vorabText(b) {
    const v = bs(b.id).vorab, src = vorabSource(b), hasV = (b.fragen || []).length;
    if (v) {
      if (v.skipped && !v.vortest) return 'übersprungen';
      const parts = [];
      if (v.n) parts.push(`Wiederholung ${v.richtig} von ${v.n}`);
      if (v.vortest) parts.push(`Einstieg ${v.vortest.richtig} von ${v.vortest.n}`);
      return parts.join(' · ') + ' · nochmal';
    }
    const parts = [];
    if (src) parts.push(`3 Fragen zu „${plain(src.titel)}“`);
    if (hasV) parts.push('3 Fragen zum heutigen Thema, bevor du es lernst');
    return parts.join(', dann ') + '. Etwa 5 min';
  }
  function pickVortest(b) {
    const byTheme = {};
    for (const q of shuffle(b.fragen || [])) (byTheme[q.thema] = byTheme[q.thema] || []).push(q);
    return shuffle(Object.keys(byTheme)).slice(0, 3).map(t => byTheme[t].find(q => q.typ !== 'reihenfolge') || byTheme[t][0]);
  }
  function renderBlock(b) {
    const s = bs(b.id), p = progress(b), src = vorabSource(b);
    const hasFolien = (b.folien || []).length > 0, hasFragen = (b.fragen || []).length > 0;
    const steps = [];
    if (hasVorab(b)) steps.push(stepBtn('vorab', s.vorab ? 'done' : '', 'Abfrage vorher', vorabText(b)));
    if (hasFolien) steps.push(stepBtn('folien', s.seen ? 'done' : '', 'Slideshow', s.seen ? 'angesehen · nochmal ansehen' : 'Das kommt heute dran, etwa 10 min'));
    if (hasFragen) steps.push(stepBtn('quiz', s.quiz ? 'done' : '', 'Abschlussabfrage', s.quiz ? `${s.quiz.pct} % · ${STUFE[s.quiz.stufe].name} · nochmal` : '8 Fragen mit Auflösung, etwa 15 min'));
    const hasZf = (b.themen || []).some(t => t.zusammenfassung);
    const hasPdf = (b.themen || []).some(t => t.pdf);
    app.innerHTML = topbar(backBtn('#'), shortDate(b.datum) + ' · Block ' + b.block, menuBtn) + `
      <div class="hero fade-in" style="${fc(b.fach)}"><div class="k">${sym(b.fach)}${esc(fach(b.fach).name)} · ${Math.round((b.dauerMin || 120) / 60)} h</div>
        <h1>${fmt(b.titel)}</h1><p>${fmt(b.beschreibung)}</p><div class="bar"><i style="width:${Math.round(p * 100)}%"></i></div></div>
      ${!hasFolien && !hasFragen && (b.themen || []).length ? '<p class="note">Folien, Kurz-Zusammenfassung und Fragen für diesen Block kommen noch. Themen und Aufgaben stehen schon.</p>' : ''}
      ${steps.length ? `<div class="steps">${steps.map((x, i) => x.replace('§', i + 1)).join('')}</div>` : ''}
      ${progLink(b)}
      ${b.ablauf ? `<p class="note">${fmt(b.ablauf)}</p>` : ''}
      ${themenHtml(b)}
      ${aufgabenHtml(b)}
      ${hasZf || hasPdf || (b.zfLinks || []).length ? `<div class="sec">Zusammenfassung</div><div class="list" style="padding:8px 16px">${hasPdf ? `<div class="s" style="margin-bottom:4px">PDF zum Abschreiben, je Thema:</div>${b.themen.filter(t => t.pdf).map(t => `<a class="zflink" href="${esc(t.pdf)}" target="_blank" rel="noopener">${fmt(t.titel)} ${ICON.go}</a>`).join('<br>')}<br>` : ''}${hasZf ? `<a class="zflink" href="#kz/${esc(b.id)}">Kurz-Zusammenfassung in der App ${ICON.go}</a><br>` : ''}${(b.zfLinks || []).map(zfLink).join('<br>')}</div>` : ''}
      <div class="sec">Mitschrift und Notizen</div>
      <textarea class="notes" data-notes="${esc(b.id)}" placeholder="Hier kannst du später deine Zentralübungs-Mitschrift oder eigene Notizen zu diesem Block eintragen.">${esc(s.notiz || '')}</textarea>`;
  }
  function stepBtn(kind, cls, t, sub) {
    return `<button class="step ${cls}" data-step="${kind}"><span class="n">${cls === 'done' ? '✓' : '§'}</span><span><div class="t">${t}</div><div class="s">${fmt(sub)}</div></span><span class="go">${ICON.go}</span></button>`;
  }
  function zfLink(l) {
    const doc = plan.zusammenfassungen.find(z => z.id === l.doc);
    if (!doc) return `<span class="note">${esc(l.text)}</span>`;
    return `<a class="zflink" href="#zf/${esc(l.doc)}/${l.seite || 1}">${esc(l.text || doc.titel)} ${ICON.go}</a>`;
  }
  function checkBox(b, kind, it) {
    const on = isOn(b, kind, it);
    return `<button class="check ${on ? 'on' : ''}" role="checkbox" aria-checked="${on}" aria-label="abhaken" data-check="${kind}" data-b="${esc(b.id)}" data-i="${esc(it.id)}">${ICON.check}</button>`;
  }
  function themenHtml(b) {
    const th = b.themen || [];
    if (!th.length) return '';
    return `<div class="sec">Themen <span class="sub">· ${th.filter(t => isOn(b, 'th', t)).length} von ${th.length}</span></div><div class="list">${th.map(t => `
      <div class="item" data-item>
        <div class="line">${checkBox(b, 'th', t)}<div class="txt"><div class="t">${fmt(t.titel)}</div>${t.skript ? `<div class="s">Skript ${fmt(t.skript)}</div>` : ''}</div><button class="more" data-open aria-label="Details">${ICON.down}</button></div>
        <div class="detail">
          ${t.lernziel ? `<div class="k">Lernziel</div><p>${fmt(t.lernziel)}</p>` : ''}
          ${t.skript ? `<div class="k">Skript</div><p>${fmt(t.skript)}</p>` : ''}
          ${t.pdf || t.zusammenfassung || (t.zfLinks || []).length ? `<div class="k">Zusammenfassung</div>${t.pdf ? `<a class="zflink" href="${esc(t.pdf)}" target="_blank" rel="noopener">Zusammenfassung als PDF ${ICON.go}</a><br>` : ''}${t.zusammenfassung ? `<a class="zflink" href="#kz/${esc(b.id)}/${esc(t.id)}">Kurz-Zusammenfassung ${ICON.go}</a><br>` : ''}${(t.zfLinks || []).map(zfLink).join('<br>')}` : ''}
          ${(t.karten || []).length ? `<div class="k">Karten zum Antippen</div><div class="cards">${t.karten.map(k => `<button class="kk" data-flip><div class="q">${fmt(k.term)}</div><div class="hint">Antippen zum Umdrehen</div><div class="a rich">${rich(k.def)}${k.img ? `<img src="${esc(k.img)}" alt="" style="display:block;max-width:100%;margin:6px auto 0;background:#fff;border-radius:8px">` : ''}</div></button>`).join('')}</div>` : ''}
          ${t.kartenSet ? `<div class="k">Lernset</div><p>${fmt(t.kartenSet)} in der <a href="https://superpuff027.github.io/karteikarten/" target="_blank" rel="noopener">Karteikarten-App</a></p>` : ''}
        </div>
      </div>`).join('')}</div>${b.karten ? `<p class="note">Karten: ${fmt(b.karten)} in der <a href="https://superpuff027.github.io/karteikarten/" target="_blank" rel="noopener">Karteikarten-App</a>.</p>` : ''}`;
  }
  const ART = [
    ['altklausur', 'Altklausur'], ['probeklausur', 'Probeklausur'], ['zentraluebung', 'Zentralübung'],
    ['tutor', 'Tutor-/Übungsblatt'], ['praktikum', 'Programmieraufgaben'], ['aufgabenskript', 'Aufgabenskript'], ['uebung', 'Übungsskript'], ['karten', 'Berechnungs-Karten'], ['eigene', 'Zum Selberschreiben'],
  ];
  function aufgabenHtml(b) {
    const au = b.aufgaben || [];
    if (!au.length) return '';
    const k = kern(b);
    let html = `<div class="sec">Aufgaben <span class="sub">· Kern ${k.filter(a => isOn(b, 'au', a)).length} von ${k.length}</span></div>`;
    for (const [art, label] of ART) {
      const list = au.filter(a => a.art === art);
      if (!list.length) continue;
      html += `<div class="sec" style="margin-top:14px">${label}</div><div class="list">${list.map(a => `
        <div class="item" ${a.details ? 'data-item' : ''}><div class="line">${checkBox(b, 'au', a)}<div class="txt"><div class="t">${fmt(a.text)}</div><div class="s">${a.stufe === 'bonus' ? '<span class="tag">Bonus</span>' : '<span class="tag kern">Kern</span>'}${a.quelle ? `<span class="tag">${fmt(a.quelle)}</span>` : ''}${a.pdfSeite ? `<span class="tag">PDF S. ${esc(a.pdfSeite)}</span>` : ''}${a.loesung === false ? '<span class="tag warn">keine offizielle Lösung</span>' : ''}</div>${a.hinweisPdf || a.loesungPdf ? `<div class="lz">${a.hinweisPdf ? `<a class="zflink" href="${esc(a.hinweisPdf)}" target="_blank" rel="noopener">Hinweise ${ICON.go}</a>` : ''}${a.loesungPdf ? `<a class="zflink" href="${esc(a.loesungPdf)}" target="_blank" rel="noopener">Lösung ${ICON.go}</a>` : ''}</div>` : ''}</div>${a.details ? `<button class="more" data-open aria-label="Details">${ICON.down}</button>` : ''}</div>
        ${a.details ? `<div class="detail rich">${rich(a.details)}</div>` : ''}</div>`).join('')}</div>`;
    }
    html += `<p class="note">Erst ohne Lösung rechnen, dann vergleichen. Für den Fortschritt zählen nur Kern-Aufgaben.</p>`;
    return html;
  }
  const plain = s => String(s || '').replace(/\$([^$]+)\$/g, '$1').replace(/\*\*/g, '');

  // Klicks
  document.addEventListener('click', e => {
    const el = e.target.closest('[data-go],[data-close],[data-tab],[data-toggle],[data-check],[data-open],[data-flip],[data-step],[data-act]');
    if (!el) return;
    if (el.dataset.go) { go(el.dataset.go); return; }
    if (el.hasAttribute('data-close')) { history.length > 1 && /^#\/?menu/.test(location.hash) ? history.back() : go('#'); return; }
    if (el.dataset.tab) { menuTab = el.dataset.tab; openMenu(); return; }
    if (el.hasAttribute('data-toggle')) { el.parentElement.classList.toggle('open'); refit(); return; }
    if (el.dataset.check) { toggleCheck(el); return; }
    if (el.hasAttribute('data-open')) { el.closest('[data-item]').classList.toggle('open'); refit(); return; }
    if (el.hasAttribute('data-flip')) { el.classList.toggle('flip'); refit(); return; }
    if (el.dataset.step) { const id = location.hash.split('/')[1]; go(`#b/${id}/${el.dataset.step}`); return; }
    if (el.dataset.act) actions[el.dataset.act](el);
  });
  document.addEventListener('input', e => {
    const t = e.target;
    if (t.dataset.notes) { bs(t.dataset.notes).notiz = t.value; save(); }
  });
  function toggleCheck(el) {
    const b = blocks[el.dataset.b], kind = el.dataset.check;
    const list = kind === 'th' ? b.themen : b.aufgaben;
    const it = list.find(x => x.id === el.dataset.i);
    const s = bs(b.id); s[kind] = s[kind] || {};
    const on = !isOn(b, kind, it);
    s[kind][it.id] = on ? 1 : 0;
    const wasDone = isDone(b);
    save();
    el.classList.toggle('on', on); el.setAttribute('aria-checked', on);
    el.classList.remove('pop'); void el.offsetWidth; el.classList.add('pop');
    const bar = $('.hero .bar > i'); if (bar) bar.style.width = Math.round(progress(b) * 100) + '%';
    if (!wasDone && isDone(b)) toast('Fertig. Ein neuer Stein liegt auf dem Turm.');
    // Zähler in den Überschriften aktualisieren
    setTimeout(() => { const y = scrollY; renderBlock(b); scrollTo(0, y); refit(); }, 420);
  }

  /* ---------- Block starten: Abfrage → Slideshow → Themenliste ---------- */
  function startFlow(b) {
    const s = bs(b.id);
    if (hasVorab(b) && !s.vorab) return go(`#b/${b.id}/vorab`);
    if ((b.folien || []).length && !s.seen) return go(`#b/${b.id}/folien`);
    go(`#b/${b.id}`);
  }
  // Antippen einer Blockkarte auf der Startseite startet den Ablauf
  app.addEventListener('click', e => {
    const card = e.target.closest('.blockcard');
    if (!card) return;
    e.stopPropagation(); e.preventDefault();
    const id = card.dataset.go.split('/')[1];
    startFlow(blocks[id]);
  }, true);

  /* ---------- Overlay ---------- */
  function showOverlay(html) { overlay.innerHTML = html; overlay.classList.add('on'); document.body.style.overflow = 'hidden'; refit(); }
  function closeOverlay() { overlay.classList.remove('on'); overlay.innerHTML = ''; document.body.style.overflow = ''; document.onkeydown = null; clearInterval(timerId); }

  /* ---------- Slideshow ---------- */
  const BG = { fach: null, hell: '#FFFFFF', dunkel: '#1F1A3D', haupt: '#6A4DFF', blass: '#F6F4FF' };
  function slidesOf(b) {
    const au = b.aufgaben || [];
    const nK = kern(b).length;
    const intro = { farbe: 'fach', kick: `${fach(b.fach).name} · Block ${b.block}`, titel: 'Das kommt heute dran', teile: [{ big: plain(b.titel) }, { liste: (b.themen || []).map(t => t.titel) }, { text: `${(b.themen || []).length} Themen, ${nK} Kern-Aufgabe${nK === 1 ? '' : 'n'}${au.length > nK ? `, ${au.length - nK} Bonus` : ''}.` }] };
    const outro = { farbe: 'haupt', kick: 'Jetzt du', titel: 'Los geht’s', teile: [{ text: 'Themen abhaken, Kern-Aufgaben erst ohne Lösung rechnen, am Ende die Abschlussabfrage.' }], final: true };
    return [intro, ...(b.folien || []), outro];
  }
  let timerId;
  function openShow(b) {
    const slides = slidesOf(b), seen = bs(b.id).seen;
    const cycle = ['hell', 'fach', 'dunkel', 'blass'];
    let ci = 0;
    const html = slides.map((s, i) => {
      const key = s.farbe || (s.typ === 'falle' ? 'dunkel' : cycle[ci++ % cycle.length]);
      const bg = key === 'fach' ? fach(b.fach).farbe : BG[key];
      const dark = key === 'dunkel' || key === 'haupt';
      let delay = 0;
      const part = p => {
        const st = `style="animation-delay:${(delay += 1) * 260 + 120}ms"`;
        if (p.formel != null) return `<div class="part formel anim" ${st}>${tex(p.formel, true)}</div>`;
        if (p.bild) return `<div class="part bild anim" ${st}><img src="${esc(p.bild)}" alt="${esc(p.alt || '')}"></div>`;
        if (p.liste) return `<div class="part anim" ${st}><ul>${p.liste.map(x => `<li>${fmt(x)}</li>`).join('')}</ul></div>`;
        if (p.big) return `<div class="part big anim" ${st}>${fmt(p.big)}</div>`;
        return `<div class="part anim rich" ${st}>${rich(p.text)}</div>`;
      };
      return `<section class="slide ${dark ? 'dark' : ''}" data-i="${i}" style="--sbg:${bg};--sfg:${dark ? '#fff' : '#1F1A3D'}" aria-roledescription="Folie" aria-label="Folie ${i + 1} von ${slides.length}">
        <div class="tapzone l" data-nav="-1"></div><div class="tapzone r" data-nav="1"></div>
        <div class="wrap">${s.kick ? `<div class="kick">${esc(s.kick)}</div>` : (s.typ === 'falle' ? '<div class="kick">Typische Falle</div>' : '')}<h2>${fmt(s.titel)}</h2>${(s.teile || []).map(part).join('')}
        ${s.final ? `<div class="final"><button class="btn wide" data-act="showDone" style="background:#fff;color:#1F1A3D">Zur Themenliste</button></div>` : ''}</div></section>`;
    }).join('');
    showOverlay(`<div class="show" id="show"><div class="bars">${slides.map(() => '<i></i>').join('')}</div>
      ${seen ? '<button class="skip" data-act="showDone">Überspringen</button>' : ''}
      <button class="x" data-act="showClose" aria-label="Schließen">${ICON.x}</button>${html}</div>`);
    const show = $('#show'); let cur = 0;
    const secs = [...show.querySelectorAll('.slide')], bars = [...show.querySelectorAll('.bars i')];
    function set(i) {
      cur = Math.max(0, Math.min(secs.length - 1, i));
      secs.forEach((s, k) => {
        s.style.transform = k === cur ? 'none' : `translateX(${k < cur ? -100 : 100}%)`;
        s.style.opacity = k === cur ? 1 : 0;
        s.classList.toggle('active', k === cur);
        s.setAttribute('aria-hidden', k !== cur);
      });
      bars.forEach((x, k) => x.classList.toggle('on', k <= cur));
      show.classList.toggle('dark', secs[cur].classList.contains('dark'));
      fitMath(secs[cur]);
      if (cur === secs.length - 1) { bs(b.id).seen = 1; save(); }
    }
    set(0);
    show.addEventListener('click', e => { const n = e.target.closest('[data-nav]'); if (n) set(cur + +n.dataset.nav); });
    let x0 = null, y0 = null;
    show.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
    show.addEventListener('touchend', e => {
      if (x0 == null) return;
      const dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy)) { set(cur + (dx < 0 ? 1 : -1)); e.preventDefault(); }
      x0 = null;
    });
    document.onkeydown = e => {
      if (e.key === 'ArrowRight' || e.key === ' ') { set(cur + 1); e.preventDefault(); }
      else if (e.key === 'ArrowLeft') set(cur - 1);
      else if (e.key === 'Escape') actions.showClose();
    };
  }
  const actions = {
    showDone() { const id = location.hash.split('/')[1]; bs(id).seen = 1; save(); go('#b/' + id); },
    showClose() { const id = location.hash.split('/')[1]; go('#b/' + id); },
  };

  /* ---------- Fragen ---------- */
  const STUFE = {
    sitzt: { name: 'Sitzt', cls: 'sitzt' },
    fast: { name: 'Fast da', cls: 'fast' },
    nochmal: { name: 'Nochmal ran', cls: 'nochmal' },
  };
  function parseNum(s) {
    s = String(s).trim().replace(/\s/g, '').replace(/−/g, '-').replace(',', '.');
    const fr = s.match(/^(-?\d+(?:\.\d+)?)\/(\d+(?:\.\d+)?)$/);
    if (fr) return +fr[1] / +fr[2];
    return s === '' || isNaN(+s) ? NaN : +s;
  }
  function checkAnswer(q, ans) {
    if (q.typ === 'auswahl') return ans === q.richtig;
    if (q.typ === 'wahrfalsch') return ans === q.richtig;
    if (q.typ === 'zahl') {
      const v = parseNum(ans); if (isNaN(v)) return false;
      const tol = q.toleranz != null ? q.toleranz : Math.max(Math.abs(q.richtig) * 0.01, 1e-9);
      return Math.abs(v - q.richtig) <= tol + 1e-12;
    }
    if (q.typ === 'reihenfolge') return ans.every((v, i) => v === i);
    return false;
  }
  // Ein Fragenlauf: Liste von Fragen, Rückmeldung nach jeder Antwort, Ergebnis an done()
  function runQuiz({ b, list, kicker, done, timeLimit }) {
    let i = 0; const answers = [];
    let started = Date.now();
    const timerHtml = () => timeLimit ? `<span class="timer" id="timer"></span>` : '';
    function header() {
      return `${topbar(`<button class="iconbtn" data-act="quizClose" aria-label="Abbrechen">${ICON.x}</button>`, esc(kicker), timeLimit ? `<button class="btn ghost" data-act="quizSkip">Überspringen</button>` : '')}
        <div class="qhead"><div class="bar"><i style="width:${Math.round(i / list.length * 100)}%"></i></div><span class="cnt">${i + 1} / ${list.length}</span>${timerHtml()}</div>`;
    }
    function render() {
      document.body.dataset.q = list[i] ? list[i].id : "";
      const q = list[i];
      const th = (b.themen || []).find(t => t.id === q.thema);
      let input = '';
      if (q.typ === 'auswahl') input = `<div class="opts" id="opts">${shuffle(q.optionen.map((o, k) => k)).map((k, pos) => `<button class="opt" data-a="${k}"><span class="l">${'ABCDEF'[pos]}</span><span>${fmt(q.optionen[k])}</span></button>`).join('')}</div>`;
      else if (q.typ === 'wahrfalsch') input = `<div class="opts" id="opts"><button class="opt" data-a="1"><span class="l">W</span><span>Wahr</span></button><button class="opt" data-a="0"><span class="l">F</span><span>Falsch</span></button></div>`;
      else if (q.typ === 'zahl') input = `<form class="numin" id="numf"><input id="num" inputmode="decimal" autocomplete="off" placeholder="Zahl" aria-label="Antwort">${q.einheit ? `<span class="unit">${fmt(q.einheit)}</span>` : ''}</form><button class="btn wide" id="numok">Prüfen</button>`;
      else if (q.typ === 'reihenfolge') {
        const mix = shuffle(q.schritte.map((s, k) => k));
        input = `<p class="note">Tippe die Schritte in der richtigen Reihenfolge an.</p><div class="picked" id="picked"></div><div class="order" id="order">${mix.map(k => `<button class="opt" data-k="${k}"><span class="l">·</span><span>${fmt(q.schritte[k])}</span></button>`).join('')}</div><div class="row2"><button class="btn soft" id="ordreset">Zurücksetzen</button><button class="btn" id="ordok" disabled>Prüfen</button></div>`;
      }
      showOverlay(`<div class="screen"><div class="inner">${header()}
        <div class="qcard fade-in">${th ? `<div class="thema">${fmt(th.titel)}</div>` : ''}<div class="frage">${fmt(q.frage)}</div>${q.bild ? `<img src="${esc(q.bild)}" alt="" style="max-width:100%;margin-top:10px;background:#fff;border-radius:12px">` : ''}</div>
        ${input}<div id="fb"></div></div></div>`);
      wire(q);
      tick();
    }
    function wire(q) {
      const opts = $('#opts');
      if (opts) opts.addEventListener('click', e => {
        const o = e.target.closest('.opt'); if (!o) return;
        const a = q.typ === 'wahrfalsch' ? o.dataset.a === '1' : +o.dataset.a;
        opts.classList.add('locked');
        const ok = checkAnswer(q, a);
        o.classList.add(ok ? 'right' : 'wrong');
        if (!ok) {
          const r = q.typ === 'wahrfalsch' ? opts.querySelector(`[data-a="${q.richtig ? 1 : 0}"]`) : opts.querySelector(`[data-a="${q.richtig}"]`);
          r && r.classList.add('right');
        }
        feedback(q, ok);
      });
      const nf = $('#numf');
      if (nf) {
        const submit = e => {
          e && e.preventDefault();
          const v = $('#num').value; if (isNaN(parseNum(v))) { toast('Bitte eine Zahl eingeben'); return; }
          $('#num').disabled = true; $('#numok').remove();
          feedback(q, checkAnswer(q, v), `Lösung: ${fmtNum(q.richtig)}${q.einheit ? ' ' + plain(q.einheit) : ''}`);
        };
        nf.addEventListener('submit', submit); $('#numok').addEventListener('click', submit);
        setTimeout(() => $('#num') && $('#num').focus(), 100);
      }
      const order = $('#order');
      if (order) {
        const picked = [];
        const draw = () => {
          $('#picked').innerHTML = picked.map((k, n) => `<div class="p"><b>${n + 1}.</b><span>${fmt(q.schritte[k])}</span></div>`).join('');
          order.querySelectorAll('.opt').forEach(o => o.classList.toggle('placed', picked.includes(+o.dataset.k)));
          $('#ordok').disabled = picked.length !== q.schritte.length;
          fitMath($('#picked'));
        };
        order.addEventListener('click', e => { const o = e.target.closest('.opt'); if (!o || o.classList.contains('placed')) return; picked.push(+o.dataset.k); draw(); });
        $('#ordreset').addEventListener('click', () => { picked.length = 0; draw(); });
        $('#ordok').addEventListener('click', () => {
          const ok = checkAnswer(q, picked);
          $('#picked').innerHTML = picked.map((k, n) => `<div class="p ${k === n ? 'right' : 'wrong'}"><b>${n + 1}.</b><span>${fmt(q.schritte[k])}</span></div>`).join('');
          order.remove(); $('#ordreset').parentElement.remove();
          feedback(q, ok, ok ? '' : 'Richtig wäre: ' + q.schritte.map((s, n) => `${n + 1}. ${s}`).join('  ·  '));
          fitMath($('#picked'));
        });
      }
    }
    function feedback(q, ok, extra) {
      answers.push({ id: q.id, thema: q.thema, ok });
      $('#fb').innerHTML = `<div class="feedback ${ok ? 'ok' : 'no'}"><div class="h">${ok ? 'Richtig' : 'Nicht ganz'}</div>${extra ? `<p>${fmt(extra)}</p>` : ''}<div class="rich">${rich(q.erklaerung)}</div></div>
        <button class="btn wide" data-act="quizNext">${i + 1 < list.length ? 'Weiter' : 'Fertig'}</button>`;
      fitMath(overlay);
      const fb = $('#fb'); fb.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'nearest' });
    }
    function tick() {
      clearInterval(timerId);
      if (!timeLimit) return;
      const upd = () => {
        const left = Math.max(0, timeLimit - (Date.now() - started) / 1000);
        const el = $('#timer'); if (el) el.textContent = `${Math.floor(left / 60)}:${String(Math.floor(left % 60)).padStart(2, '0')}`;
        if (left <= 0) { clearInterval(timerId); toast('Die 5 Minuten sind um.'); }
      };
      upd(); timerId = setInterval(upd, 1000);
    }
    actions.quizNext = () => { i++; if (i < list.length) render(); else { clearInterval(timerId); done(answers, false); } };
    actions.quizSkip = () => { clearInterval(timerId); done(answers, true); };
    actions.quizClose = () => { clearInterval(timerId); go('#b/' + b.id); };
    render();
  }
  const fmtNum = v => String(Math.round(v * 1e6) / 1e6).replace('.', ',');

  // Abfrage vor dem Block: erst 3 Fragen aus dem Block des letzten Lerntags (falsche zuerst),
  // dann 3 Einstiegsfragen zum heutigen Block. Die Einstiegsfragen sind der Vorher-Wert für die Einschätzung.
  function openVorab(b) {
    const src = vorabSource(b), s = bs(b.id);
    const after = () => { if ((b.folien || []).length && !s.seen) go(`#b/${b.id}/folien`); else go('#b/' + b.id); };
    const res = { n: 0, richtig: 0, skipped: 0, at: Date.now(), von: src ? src.id : null };
    const teil2 = () => {
      const vl = pickVortest(b);
      if (!vl.length) { s.vorab = res; save(); return after(); }
      runQuiz({
        b, list: vl, kicker: 'Einstieg · ' + plain(b.titel), timeLimit: 180,
        done(ans, skipped) {
          if (!(skipped && ans.length < vl.length)) res.vortest = { n: ans.length, richtig: ans.filter(a => a.ok).length, answers: ans, at: Date.now() };
          else res.skipped = 1;
          s.vorab = res; save(); after();
        },
      });
      actions.quizClose = () => { clearInterval(timerId); s.vorab = res; save(); go('#b/' + b.id); };
    };
    if (!src) return teil2();
    const last = bs(src.id).quiz;
    const wrongIds = last ? last.answers.filter(a => !a.ok).map(a => a.id) : [];
    const first = shuffle(src.fragen.filter(q => wrongIds.includes(q.id)));
    const rest = shuffle(src.fragen.filter(q => !wrongIds.includes(q.id)));
    const list = first.concat(rest).slice(0, 3);
    runQuiz({
      b: src, list, kicker: 'Wiederholung · ' + plain(src.titel), timeLimit: 180,
      done(ans, skipped) {
        res.n = ans.length; res.richtig = ans.filter(a => a.ok).length;
        if (skipped && ans.length < list.length) res.skipped = 1;
        teil2();
      },
    });
    // Abbrechen soll zum aktuellen, nicht zum alten Block führen
    actions.quizClose = () => { clearInterval(timerId); go('#b/' + b.id); };
  }

  // Abschlussabfrage: 8 Fragen, jedes Thema möglichst vertreten, nicht dieselben wie beim letzten Mal zuerst
  function pickQuiz(b) {
    const pool = b.fragen || [], last = bs(b.id).quiz, v = bs(b.id).vorab;
    const lastIds = (last ? last.answers.map(a => a.id) : []).concat(v && v.vortest ? v.vortest.answers.map(a => a.id) : []);
    const byTheme = {};
    for (const q of shuffle(pool)) (byTheme[q.thema] = byTheme[q.thema] || []).push(q);
    for (const k in byTheme) byTheme[k].sort((x, y) => lastIds.includes(x.id) - lastIds.includes(y.id));
    const themes = shuffle(Object.keys(byTheme)), out = [];
    while (out.length < Math.min(8, pool.length)) {
      for (const t of themes) { if (out.length >= 8) break; const q = byTheme[t].shift(); if (q) out.push(q); }
      if (themes.every(t => !byTheme[t].length)) break;
    }
    return shuffle(out);
  }
  function openQuiz(b) {
    if (!(b.fragen || []).length) return go('#b/' + b.id);
    const list = pickQuiz(b);
    runQuiz({
      b, list, kicker: 'Abschlussabfrage',
      done(ans) { askFeeling(b, ans); },
    });
  }
  function askFeeling(b, ans) {
    showOverlay(`<div class="screen"><div class="inner">${topbar('<span style="width:46px"></span>', 'Abschlussabfrage')}
      <div class="qcard fade-in" style="text-align:center"><img class="buddy" src="icons/buddy.svg" alt="" style="width:80px;height:80px;display:block;margin:0 auto 8px"><div class="frage">Wie sicher fühlst du dich?</div></div>
      <div class="feel"><button class="opt" data-feel="unsicher"><span class="l">1</span><span>Unsicher</span></button><button class="opt" data-feel="mittel"><span class="l">2</span><span>Einigermaßen sicher</span></button><button class="opt" data-feel="sicher"><span class="l">3</span><span>Sicher</span></button></div></div></div>`);
    overlay.querySelector('.feel').addEventListener('click', e => {
      const o = e.target.closest('[data-feel]'); if (!o) return;
      finishQuiz(b, ans, o.dataset.feel);
    });
  }
  function themeScores(b, ans) {
    const sc = {};
    for (const a of ans) { const s = sc[a.thema] = sc[a.thema] || { ok: 0, n: 0 }; s.n++; if (a.ok) s.ok++; }
    return Object.entries(sc).map(([id, s]) => ({ id, ok: s.ok, n: s.n, r: s.ok / s.n, t: (b.themen || []).find(t => t.id === id) })).filter(x => x.t);
  }
  function finishQuiz(b, ans, feel) {
    const ok = ans.filter(a => a.ok).length, pct = Math.round(ok / ans.length * 100);
    const stufe = pct >= 85 ? 'sitzt' : pct >= 60 ? 'fast' : 'nochmal';
    const s = bs(b.id), wasDone = isDone(b);
    s.hist = (s.hist || []).concat(s.quiz ? [s.quiz] : []).slice(-5);
    s.quiz = { pct, richtig: ok, n: ans.length, stufe, gefuehl: feel, answers: ans, at: Date.now() };
    save();
    renderResult(b, !wasDone);
  }
  function renderResult(b, newStone) {
    const q = bs(b.id).quiz;
    const ts = themeScores(b, q.answers).sort((x, y) => y.r - x.r || y.n - x.n);
    const best = ts[0], worst = ts.slice().sort((x, y) => x.r - y.r || y.n - x.n)[0];
    const weakest2 = ts.slice().sort((x, y) => x.r - y.r || y.n - x.n).slice(0, 2);
    let advice = '';
    if (q.stufe === 'sitzt') advice = `<p>Das sitzt. Am nächsten Lerntag kommt dazu nur die kurze Abfrage.</p>`;
    else if (q.stufe === 'fast') advice = `<p>Schau dir diese zwei Themen noch einmal an:</p>${weakest2.map(x => `<p>${themeLink(b, x.t)} <span class="tag">${x.ok} von ${x.n}</span></p>`).join('')}`;
    else {
      const task = kern(b).find(a => worst && (a.themen || []).includes(worst.id)) || kern(b)[0];
      advice = `<p>Lies die Zusammenfassung zu ${worst ? themeLink(b, worst.t) : 'den Themen'} und rechne dann diese Kern-Aufgabe noch einmal:</p>${task ? `<p><b>${fmt(task.text)}</b>${task.pdfSeite ? ` <span class="tag">PDF S. ${esc(task.pdfSeite)}</span>` : ''}</p>` : ''}`;
    }
    const honest = q.gefuehl === 'sicher' && q.pct < 60 ? `<div class="box" style="background:#FFF1C9"><p><b>Ehrlich gesagt:</b> Du fühlst dich sicher, aber ${q.richtig} von ${q.n} richtig reicht noch nicht. Das ist kein Drama, nur ein Zeichen, dass sich die Wiederholung lohnt.</p></div>` : '';
    showOverlay(`<div class="screen"><div class="inner">${topbar('<span style="width:46px"></span>', 'Einschätzung')}
      <div class="result fade-in"><img class="buddy" src="icons/buddy.svg" alt=""><div class="pct">${q.pct} %</div><div class="stufe ${STUFE[q.stufe].cls}">${STUFE[q.stufe].name}</div>
      <p class="note" style="text-align:center">${q.richtig} von ${q.n} richtig · Gefühl: ${{ unsicher: 'unsicher', mittel: 'einigermaßen sicher', sicher: 'sicher' }[q.gefuehl]}</p></div>
      ${honest}
      ${vergleich(b, q)}
      ${best ? `<div class="box"><div class="k">Stärkstes Thema</div><p>${fmt(best.t.titel)} <span class="tag">${best.ok} von ${best.n}</span></p>${worst && worst.id !== best.id ? `<div class="k" style="margin-top:8px">Schwächstes Thema</div><p>${fmt(worst.t.titel)} <span class="tag">${worst.ok} von ${worst.n}</span></p>` : ''}</div>` : ''}
      <div class="box"><div class="k">Vorschlag</div>${advice}</div>
      ${newStone ? `<p class="note" style="text-align:center">Ein neuer ${esc(fach(b.fach).name)}-Stein liegt auf deinem Turm.</p>` : ''}
      <div class="grow"></div><button class="btn wide" data-go="#b/${esc(b.id)}">Zurück zum Block</button></div></div>`);
  }
  function vergleich(b, q) {
    const v = bs(b.id).vorab, vt = v && v.vortest;
    if (!vt || !vt.n) return '<div class="box"><div class="k">Vorher und nachher</div><p>Kein Vorher-Wert: Die Einstiegsfragen in der „Abfrage vorher“ wurden für diesen Block nicht gemacht.</p></div>';
    const vp = Math.round(vt.richtig / vt.n * 100), d = q.pct - vp;
    const rows = themeScores(b, vt.answers).map(x => {
      const nach = themeScores(b, q.answers).find(y => y.id === x.id);
      return `<p>${fmt(x.t.titel)} <span class="tag">vorher ${x.ok} von ${x.n}</span>${nach ? ` <span class="tag">nachher ${nach.ok} von ${nach.n}</span>` : ''}</p>`;
    }).join('');
    const satz = d > 0 ? `Du hast dich um ${d} Prozentpunkte verbessert.` : d === 0 ? 'Gleich wie vorher. Die Themen unten zeigen, wo es hakt.' : `${-d} Prozentpunkte weniger als vorher. Die Einstiegsfragen waren nur 3, das schwankt; schau dir die Themen unten an.`;
    return `<div class="box"><div class="k">Vorher und nachher</div>
      <div class="vn"><div><b>${vp} %</b><span>vorher<br>${vt.richtig} von ${vt.n}</span></div><div class="arr">→</div><div><b>${q.pct} %</b><span>nachher<br>${q.richtig} von ${q.n}</span></div></div>
      <p>${satz}</p>${rows}</div>`;
  }
  const themeLink = (b, t) => t.zusammenfassung ? `<a href="#kz/${esc(b.id)}/${esc(t.id)}">${fmt(t.titel)}</a>` : `<b>${fmt(t.titel)}</b>`;

  /* ---------- Zusammenfassungen ---------- */
  /* ---------- Prognose ---------- */
  let prog = null;
  function loadProg() {
    if (prog) return Promise.resolve(prog);
    return fetch('data/prognose.json').then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }).then(d => (prog = d));
  }
  function progLink(b) {
    if (!prog) { loadProg().then(() => { if (location.hash.startsWith('#b/' + b.id)) { const el = $('#proglink'); if (el) el.outerHTML = progLink(b); } }).catch(() => {}); return '<div id="proglink"></div>'; }
    const hits = [];
    for (const f of prog.faecher) for (const a of f.aufgaben) if ((a.block || []).includes(b.id)) hits.push({ f, a });
    if (!hits.length) return '';
    return `<button class="next" data-go="#prog" style="display:block;width:100%;text-align:left;margin-top:14px"><div class="k">Prognose</div>${hits.map(({ f, a }) => `<div style="margin-top:6px"><b>${fmt(a.titel)}</b>: im Schnitt ${String(a.schnitt).replace('.', ',')} Punkte, ${a.anteil} % der Klausur. Sicherster Aufgabentyp: ${fmt(a.typen[0].text)} (${a.typen[0].k} von ${f.n}).</div>`).join('')}</button>`;
  }
  function renderPrognose() {
    app.innerHTML = topbar(backBtn('#menu'), 'Prognose', menuBtn) + '<p class="note" style="text-align:center;margin-top:30px">Lädt …</p>';
    loadProg().then(d => {
      if (!location.hash.startsWith('#prog')) return;
      const bar = p => `<span class="pbar"><i style="width:${p}%"></i></span>`;
      let html = topbar(backBtn('#menu'), 'Prognose', menuBtn);
      if (d.faecher.length > 1) html += `<div class="pnav">${d.faecher.map(f => `<button style="${fc(f.fach)}" onclick="document.getElementById('pf-${esc(f.fach)}').scrollIntoView({behavior:'smooth'})">${sym(f.fach)}${esc(fach(f.fach).name)}</button>`).join('')}</div>`;
      for (const f of d.faecher) {
        const uncovered = f.aufgaben.filter(a => !a.block && !a.gemischt);
        const blink = a => (a.block || []).filter(id => blocks[id]).map(id => `<a href="#b/${esc(id)}">Block ${esc(shortDate(blocks[id].datum))}</a>`).join(', ');
        html += `<div class="hero fade-in" id="pf-${esc(f.fach)}" style="${fc(f.fach)}"><div class="k">${sym(f.fach)}${esc(fach(f.fach).name)}</div><h1>Was kommt dran?</h1><p>Ausgewertet: ${esc(f.quelle)}. Gesamtpunkte: ${f.gesamt.join(', ')}.</p></div>`;
        if (uncovered.length) html += `<div class="box" style="background:#FFF1C9;margin-top:12px"><p><b>Lücke im Plan:</b> ${uncovered.map(a => `${fmt(a.titel)} (${a.anteil} %)`).join(', ')} ${uncovered.length === 1 ? 'hat' : 'haben'} keinen eigenen Block. Zusammen sind das ${uncovered.reduce((x, a) => x + a.anteil, 0)} % der Punkte.</p></div>`;
        html += `<div class="sec">Punkte pro Aufgabe</div><div class="list prog">${f.aufgaben.map(a => `<div class="prow"><div class="pt"><b>${fmt(a.titel)}</b><span>${String(a.schnitt).replace('.', ',')} P · ${a.anteil} %</span></div>${bar(Math.min(100, a.anteil * 3))}<div class="pk">${a.punkte.map((x, i) => `<span title="${esc(f.klausuren[i])}">${x || '–'}</span>`).join('')}</div></div>`).join('')}</div>`;
        for (const a of f.aufgaben) {
          const bl = blink(a);
          html += `<div class="sec">${fmt(a.titel)}${bl ? ' · ' + bl : ''}</div><div class="list prog">${a.typen.map(t => `<div class="prow"><div class="pt"><span>${fmt(t.text)}</span><b>${t.p} %</b></div>${bar(t.p)}<div class="pin">${f.klausuren.map((k, i) => `<span class="${t.in.includes(i + 1) ? 'on' : ''}">${esc(k)}</span>`).join('')}${t.pkt ? `<em>${esc(t.pkt)} P</em>` : ''}</div><div class="pc">${t.k} von ${f.n}${t.kf != null ? ` · ${esc(f.fenster)}: ${t.kf} von ${t.nf}` : ''}</div></div>`).join('')}</div>`;
        }
        if (f.langzeit) {
          const L = f.langzeit;
          html += `<div class="sec">Langzeit: alle ${L.n} Klausuren</div><div class="list prog">${L.themen.map(t => `<div class="prow"><div class="pt"><span>${fmt(t.text)}</span><b>${t.k} von ${L.n}</b></div>${bar(Math.round(t.k / L.n * 100))}<div class="pc">letzte ${t.nn}: ${t.kn} von ${t.nn}</div></div>`).join('')}<div class="prow"><p class="note" style="margin:0">${fmt(L.text)}</p></div></div>`;
        }
        html += `<p class="note">${fmt(f.hinweis)}</p>`;
      }
      html += `<div class="sec">So ist gerechnet</div><div class="list" style="padding:16px"><div class="rich">${rich(d.methode)}</div></div>`;
      html += `<div class="sec">Noch keine Prognose</div><div class="list">${d.fehlt.map(x => `<div class="prow"><div class="pt"><b>${esc(fach(x.fach).name)}</b></div><p style="margin:4px 0 0">${fmt(x.text)}${x.brauche ? ` Für eine Prognose brauche ich ${esc(x.brauche)}.` : ''}</p></div>`).join('')}</div>`;
      app.innerHTML = html; refit();
    }).catch(() => { app.innerHTML = topbar(backBtn('#menu'), 'Prognose', menuBtn) + '<div class="calm"><h2>Nicht geladen</h2><p>Öffne STUDDY einmal mit Internet.</p></div>'; });
  }

  function renderZfList() {
    const order = Object.keys(plan.faecher);
    let html = topbar(backBtn('#menu'), 'Zusammenfassungen', menuBtn);
    for (const f of order) {
      const short = Object.values(blocks).filter(b => b.fach === f && (b.themen || []).some(t => t.zusammenfassung)).sort((a, b) => a.datum < b.datum ? -1 : 1);
      const docs = plan.zusammenfassungen.filter(z => z.fach === f);
      const pdfs = Object.values(blocks).filter(b => b.fach === f && (b.themen || []).some(t => t.pdf)).sort((a, b) => a.datum < b.datum ? -1 : 1);
      if (!short.length && !docs.length && !pdfs.length) continue;
      html += `<div class="sec">${esc(fach(f).name)}</div>`;
      html += pdfs.map(b => `<div class="zfdoc" style="${fc(f)};display:block"><div style="display:flex;gap:12px;align-items:center"><span class="sym">${sym(f)}</span><span><div class="t">${fmt(b.titel)}</div><div class="s">PDF je Thema · ${esc(shortDate(b.datum))}</div></span></div><div style="padding:6px 0 0 48px">${b.themen.filter(t => t.pdf).map(t => `<a class="zflink" href="${esc(t.pdf)}" target="_blank" rel="noopener">${fmt(t.titel)} ${ICON.go}</a>`).join('<br>')}</div></div>`).join('');
      html += short.map(b => `<button class="zfdoc" data-go="#kz/${esc(b.id)}" style="${fc(f)}"><span class="sym">${sym(f)}</span><span><div class="t">${fmt(b.titel)}</div><div class="s">Kurz-Zusammenfassung · ${esc(shortDate(b.datum))}</div></span></button>`).join('');
      html += docs.map(z => `<button class="zfdoc" data-go="#zf/${esc(z.id)}/1" style="${fc(f)}"><span class="sym">${sym(f)}</span><span><div class="t">${esc(z.titel)}</div><div class="s">${z.seiten} Seiten</div></span></button>`).join('');
    }
    app.innerHTML = html;
  }
  function renderShort(b) {
    const only = location.hash.split('/')[2];
    const th = (b.themen || []).filter(t => t.zusammenfassung);
    app.innerHTML = topbar(backBtn('#b/' + b.id), 'Kurz-Zusammenfassung', menuBtn) +
      `<div class="hero" style="${fc(b.fach)}"><div class="k">${sym(b.fach)}${esc(fach(b.fach).name)}</div><h1>${fmt(b.titel)}</h1></div>` +
      th.map(t => `<div class="thsum" id="t-${esc(t.id)}"><h3>${fmt(t.titel)}</h3><div class="rich">${rich(t.zusammenfassung)}</div>${(t.bilder || []).map(src => `<img class="fig" src="${esc(src)}" alt="" style="display:block;max-width:100%;margin:8px auto">`).join('')}${(t.zfLinks || []).map(zfLink).join('<br>')}</div>`).join('') +
      ((b.zfLinks || []).length ? `<div class="sec">Ausführlich</div><div class="list" style="padding:8px 16px">${b.zfLinks.map(zfLink).join('<br>')}</div>` : '');
    if (only) setTimeout(() => { const el = document.getElementById('t-' + only); el && el.scrollIntoView(); }, 50);
  }
  function renderPages(id, page) {
    const z = plan.zusammenfassungen.find(x => x.id === id);
    if (!z) return renderZfList();
    const pages = Array.from({ length: z.seiten }, (_, i) => i + 1);
    app.innerHTML = topbar(`<button class="iconbtn" onclick="history.length>1?history.back():location.hash='#zf'" aria-label="Zurück">${ICON.back}</button>`, esc(z.titel), menuBtn) +
      `<div class="pages">${pages.map(n => `<img id="s${n}" src="${z.dir}s${String(n).padStart(2, '0')}.webp" width="${z.breite}" height="${z.hoehe}" alt="Seite ${n}" loading="${Math.abs(n - page) < 2 ? 'eager' : 'lazy'}">`).join('')}</div>`;
    if (page > 1) setTimeout(() => { const el = document.getElementById('s' + page); el && el.scrollIntoView(); }, 30);
    // Seiten im Hintergrund für offline speichern
    if (navigator.serviceWorker && navigator.serviceWorker.controller) navigator.serviceWorker.controller.postMessage({ type: 'cache', urls: pages.map(n => `${z.dir}s${String(n).padStart(2, '0')}.webp`) });
  }

  /* ---------- Einstellungen, Erinnerungen, Daten ---------- */
  function renderSettings() {
    app.innerHTML = topbar(backBtn('#menu'), 'Einstellungen', menuBtn) + `
      <div class="sec">Uhrzeiten der Blöcke</div>
      <div class="list"><label class="field"><span>Block 1</span><input type="time" data-set="t1" value="${esc(state.set.t1)}"></label><label class="field"><span>Block 2</span><input type="time" data-set="t2" value="${esc(state.set.t2)}"></label></div>
      <div class="sec">Erinnerungen</div>
      <div class="list" style="padding:16px"><p style="margin:0 0 12px">Erzeugt eine Kalenderdatei mit einem Termin und einer Erinnerung pro Lernblock ab heute, dazu Klausuren und Probeklausuren. Ruhetage bekommen keinen Alarm.</p>
        <button class="btn wide" data-act="ics">Erinnerungen einrichten</button>
        <p class="note"><b>Android:</b> Die Datei öffnet sich mit der Kalender-App, die .ics-Dateien annimmt (z. B. Samsung Kalender). Google Kalender importiert sie nur über die Webseite: calendar.google.com → Einstellungen → Importieren. Ein erneuter Import mit denselben Blöcken aktualisiert die Termine, statt sie zu verdoppeln (gleiche UID pro Block).</p></div>
      <div class="sec" id="daten">Daten sichern</div>
      <div class="list" style="padding:16px"><p style="margin:0 0 8px">Dein Fortschritt wird automatisch auf diesem Handy gespeichert, nach jedem Haken und jeder Abfrage. Es gibt keinen Server.</p>
        <p class="note" style="margin:0 0 12px">${persisted === true ? 'Der Browser hat dauerhaften Speicher zugesagt: Er löscht die Daten nicht von selbst.' : persisted === false ? 'Dauerhafter Speicher ist noch nicht zugesagt. Installiere STUDDY über das Chrome-Menü („App installieren“), dann klappt es meist.' : ''} Weg sind die Daten nur, wenn du die Websitedaten von Chrome löschst oder die App deinstallierst. Dagegen hilft eine Sicherungsdatei${state.lastExport ? `, die letzte ist vom ${esc(shortDate(state.lastExport))}` : ''}.</p>
        <div class="row2"><button class="btn" data-act="export">Exportieren</button><button class="btn soft" data-act="import">Importieren</button></div>
        <input type="file" id="importfile" accept="application/json,.json" hidden></div>
      <div class="sec">Über</div>
      <div class="list" style="padding:16px"><p style="margin:0">STUDDY · Plan ${esc(shortDate(plan.start))} bis ${esc(shortDate(plan.ende))}. Formeln mit KaTeX (MIT-Lizenz).</p></div>`;
    if (location.hash.endsWith('/daten')) setTimeout(() => $('#daten').scrollIntoView(), 30);
    app.querySelectorAll('[data-set]').forEach(inp => inp.addEventListener('change', () => { if (/^\d{2}:\d{2}$/.test(inp.value)) { state.set[inp.dataset.set] = inp.value; save(); toast('Gespeichert'); } }));
    $('#importfile').addEventListener('change', importFile);
  }
  function download(name, text, type) {
    const blob = new Blob([text], { type });
    const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name;
    document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
  }
  actions.export = async () => {
    state.lastExport = today(); save();
    const name = `studdy-stand-${today()}.json`, text = JSON.stringify({ app: 'studdy', v: 1, exportiert: new Date().toISOString(), state }, null, 1);
    // Android: Teilen-Dialog, damit die Datei z. B. in Google Drive oder „Dateien“ landet. Sonst normaler Download.
    try {
      const file = new File([text], name, { type: 'application/json' });
      if (navigator.canShare && navigator.canShare({ files: [file] })) { await navigator.share({ files: [file], title: 'STUDDY-Sicherung' }); toast('Sicherung erstellt'); renderSettings(); return; }
    } catch (e) { if (e && e.name === 'AbortError') return; }
    download(name, text, 'application/json'); toast('Sicherung gespeichert'); renderSettings();
  };
  actions.import = () => $('#importfile').click();
  function importFile(e) {
    const f = e.target.files[0]; if (!f) return;
    f.text().then(t => {
      const d = JSON.parse(t);
      if (d.app !== 'studdy' || !d.state || typeof d.state.bl !== 'object') throw new Error('keine STUDDY-Datei');
      if (!confirm('Den Stand aus der Datei übernehmen? Der aktuelle Stand auf diesem Gerät wird ersetzt.')) return;
      localStorage.setItem(KEY, JSON.stringify(d.state)); loadState(); toast('Stand importiert'); renderSettings();
    }).catch(err => toast('Import fehlgeschlagen: ' + err.message));
  }
  actions.ics = () => download('studdy-erinnerungen.ics', buildIcs(), 'text/calendar');

  function buildIcs() {
    const t0 = today();
    const stamp = new Date().toISOString().replace(/[-:]/g, '').replace(/\.\d+/, '');
    const escI = s => String(s).replace(/\\/g, '\\\\').replace(/\n/g, '\\n').replace(/([,;])/g, '\\$1');
    const fold = l => { const out = []; let s = l; while (new TextEncoder().encode(s).length > 73) { let n = 73; while (new TextEncoder().encode(s.slice(0, n)).length > 73) n--; out.push(s.slice(0, n)); s = ' ' + s.slice(n); } out.push(s); return out.join('\r\n'); };
    const L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//STUDDY//Lernplan//DE', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH', 'X-WR-CALNAME:STUDDY', 'X-WR-TIMEZONE:Europe/Berlin',
      'BEGIN:VTIMEZONE', 'TZID:Europe/Berlin', 'BEGIN:DAYLIGHT', 'TZOFFSETFROM:+0100', 'TZOFFSETTO:+0200', 'TZNAME:CEST', 'DTSTART:19700329T020000', 'RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=-1SU', 'END:DAYLIGHT',
      'BEGIN:STANDARD', 'TZOFFSETFROM:+0200', 'TZOFFSETTO:+0100', 'TZNAME:CET', 'DTSTART:19701025T030000', 'RRULE:FREQ=YEARLY;BYMONTH=10;BYDAY=-1SU', 'END:STANDARD', 'END:VTIMEZONE'];
    const dt = (d, hm, addMin = 0) => { const [h, m] = hm.split(':').map(Number); const tot = h * 60 + m + addMin; return d.replace(/-/g, '') + 'T' + String(Math.floor(tot / 60)).padStart(2, '0') + String(tot % 60).padStart(2, '0') + '00'; };
    for (const t of plan.tage) {
      if (t.datum < t0) continue;
      for (const b of dayBlocks(t)) {
        const hm = b.block === 1 ? state.set.t1 : state.set.t2, dur = b.dauerMin || 120;
        const title = `STUDDY: ${plain(b.titel)}, ${Math.round(dur / 60)} h`;
        L.push('BEGIN:VEVENT', `UID:${b.id}@studdy.superpuff027.github.io`, `DTSTAMP:${stamp}`, `SEQUENCE:${Math.floor(Date.now() / 60000) % 100000}`,
          `DTSTART;TZID=Europe/Berlin:${dt(t.datum, hm)}`, `DTEND;TZID=Europe/Berlin:${dt(t.datum, hm, dur)}`,
          fold('SUMMARY:' + escI(title)), fold('DESCRIPTION:' + escI(`${fach(b.fach).name}, Block ${b.block}. ${plain(b.beschreibung)}\n${APP_URL}#b/${b.id}`)), fold('URL:' + APP_URL + '#b/' + b.id),
          'BEGIN:VALARM', 'ACTION:DISPLAY', fold('DESCRIPTION:' + escI(title)), 'TRIGGER:-PT0M', 'END:VALARM', 'END:VEVENT');
      }
      if (t.art === 'klausur' || t.art === 'probe') {
        const next = addDays(t.datum, 1).replace(/-/g, '');
        L.push('BEGIN:VEVENT', `UID:${t.art}-${t.datum}@studdy.superpuff027.github.io`, `DTSTAMP:${stamp}`, `DTSTART;VALUE=DATE:${t.datum.replace(/-/g, '')}`, `DTEND;VALUE=DATE:${next}`,
          fold('SUMMARY:' + escI((t.art === 'klausur' ? 'Klausur: ' : 'STUDDY Probeklausur: ') + plain(t.titel))), 'TRANSP:TRANSPARENT', 'END:VEVENT');
      }
    }
    L.push('END:VCALENDAR');
    return L.join('\r\n') + '\r\n';
  }

  /* ---------- Start ---------- */
  async function boot() {
    loadState();
    await restoreIfLost();
    askPersist();
    try { await loadData(); }
    catch (e) { app.innerHTML = `<div class="calm" style="margin-top:40px"><h2>Keine Verbindung</h2><p>Die Daten konnten nicht geladen werden. Öffne STUDDY einmal mit Internet, danach geht es auch offline.</p></div>`; return; }
    if (!window.katex) await new Promise(r => { const s = document.querySelector('script[src*="katex"]'); s.addEventListener('load', r); setTimeout(r, 1500); });
    route();
  }
  if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register('sw.js', { scope: './' }).then(reg => {
      // Fremde Apps auf derselben Adresse können unseren Cache löschen → beim Start prüfen und neu füllen
      const warm = () => reg.active && reg.active.postMessage({ type: 'warm' });
      if (reg.active) warm(); else navigator.serviceWorker.ready.then(warm);
    }).catch(() => {});
  }
  boot();
  window.STUDDY = { buildIcs: () => buildIcs(), get state() { return state; }, blocks: () => blocks };
})();
