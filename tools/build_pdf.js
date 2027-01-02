// Erzeugt aus tools/zf_themen/<block-id>/<thema-id>.md je ein PDF in data/zf/<block-id>/<thema-id>.pdf.
// Formeln: $…$ und $$…$$ (KaTeX), sonst Markdown. Kästen: > **Merke:** … / > **Falle:** … / > **Klausur:** …
// Aufruf: node tools/build_pdf.js [block-id …]   (ohne Argument: alle, nur geänderte werden neu erzeugt)
const fs = require('fs');
const path = require('path');
const katex = require('katex');
const { marked } = require('marked');
const { chromium } = require('playwright');

const ROOT = path.join(__dirname, '..');
const SRC = path.join(__dirname, 'zf_themen');
const OUT = path.join(ROOT, 'data', 'zf');
const KATEX_CSS = fs.readFileSync(require.resolve('katex/dist/katex.min.css'), 'utf8')
  .replace(/url\(fonts\/([^)]+?\.(woff2|woff|ttf))\)/g, (m, f, ext) => {
    const fp = path.join(path.dirname(require.resolve('katex/dist/katex.min.css')), 'fonts', f);
    if (ext !== 'woff2') return 'url(data:,)';
    return 'url(data:font/woff2;base64,' + fs.readFileSync(fp).toString('base64') + ')';
  });

function renderMath(src) {
  const parts = [];
  const hold = html => { parts.push(html); return `@@M${parts.length - 1}@@`; };
  // Codeblöcke und Inline-Code nicht anfassen
  const code = [];
  src = src.replace(/```[\s\S]*?```|`[^`\n]+`/g, m => { code.push(m); return `@@C${code.length - 1}@@`; });
  src = src.replace(/\$\$([\s\S]+?)\$\$/g, (m, t) => hold(katex.renderToString(t.trim(), { displayMode: true, throwOnError: true, strict: false })));
  src = src.replace(/\$([^\$\n]+?)\$/g, (m, t) => hold(katex.renderToString(t, { throwOnError: true, strict: false })));
  src = src.replace(/@@C(\d+)@@/g, (m, i) => code[+i]);
  let html = marked.parse(src);
  html = html.replace(/@@M(\d+)@@/g, (m, i) => parts[+i]);
  html = html.replace(/<blockquote>\s*<p><strong>(Merke|Falle|Klausur|Rezept|Beispiel|Hinweis|Ergebnis):<\/strong>/g,
    (m, k) => `<blockquote class="box ${k.toLowerCase()}"><p><strong>${k}:</strong>`);
  return html;
}

const CSS = `
@page { size: A4; margin: 16mm 15mm 16mm 15mm; }
body { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #1d2433; }
.kopf { border-bottom: 2px solid #3b5bdb; padding-bottom: 6px; margin-bottom: 12px; }
.kopf .fach { font-size: 9pt; color: #3b5bdb; text-transform: uppercase; letter-spacing: .06em; }
.kopf h1 { font-size: 17pt; margin: 2px 0 2px; }
.kopf .q { font-size: 9pt; color: #555; }
h2 { font-size: 13pt; margin: 16px 0 6px; color: #23397a; border-bottom: 1px solid #d5dbef; padding-bottom: 2px; break-after: avoid; }
h3 { font-size: 11pt; margin: 12px 0 4px; break-after: avoid; }
p { margin: 5px 0; }
ul, ol { margin: 4px 0 6px; padding-left: 20px; }
li { margin: 2px 0; }
table { border-collapse: collapse; margin: 8px 0; font-size: 9.5pt; break-inside: avoid; }
th, td { border: 1px solid #c4cbe0; padding: 4px 7px; vertical-align: top; }
th { background: #eef1fa; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 9pt; background: #f1f3f8; padding: 0 3px; border-radius: 3px; }
pre { background: #f1f3f8; padding: 7px 9px; border-radius: 5px; font-size: 8.8pt; break-inside: avoid; white-space: pre-wrap; }
pre code { background: none; padding: 0; }
blockquote.box, blockquote { margin: 8px 0; padding: 6px 10px; border-left: 4px solid #3b5bdb; background: #f0f4ff; border-radius: 0 6px 6px 0; break-inside: avoid; }
blockquote.falle { border-color: #d6336c; background: #fff0f4; }
blockquote.klausur { border-color: #e8890c; background: #fff6e8; }
blockquote.rezept { border-color: #2b8a3e; background: #effaf1; }
blockquote.ergebnis { border-color: #2b8a3e; background: #effaf1; }
blockquote.hinweis { border-color: #868e96; background: #f6f7f9; }
blockquote.beispiel { border-color: #868e96; background: #f6f7f9; }
.katex-display { margin: 6px 0; overflow: visible; }
svg { display: block; margin: 6px auto; max-width: 100%; break-inside: avoid; }
.katex svg { display: block; margin: 0; max-width: none; }
.fuss { margin-top: 18px; font-size: 8pt; color: #777; border-top: 1px solid #ddd; padding-top: 4px; }
`;

async function main() {
  const plan = JSON.parse(fs.readFileSync(path.join(ROOT, 'data', 'plan.json'), 'utf8'));
  const fachName = Object.fromEntries(Object.entries(plan.faecher || {}).map(([k, f]) => [k, f.name]));
  const only = process.argv.slice(2);
  const jobs = [];
  // Lösungen und Hinweise je Aufgabe: tools/loesungen/<block>/<aufgabe>.md bzw. <aufgabe>-hinweise.md -> data/loes/...
  const LSRC = path.join(__dirname, 'loesungen'), LOUT = path.join(ROOT, 'data', 'loes');
  if (fs.existsSync(LSRC)) for (const bid of fs.readdirSync(LSRC).sort()) {
    if (only.length && !only.includes(bid)) continue;
    const bf = path.join(ROOT, 'data', 'bloecke', bid + '.json');
    if (!fs.existsSync(bf)) { console.warn('Block fehlt im Plan:', bid); continue; }
    const block = JSON.parse(fs.readFileSync(bf, 'utf8'));
    for (const f of fs.readdirSync(path.join(LSRC, bid)).filter(f => f.endsWith('.md')).sort()) {
      const name = f.slice(0, -3), hinweis = name.endsWith('-hinweise'), aid = name.replace(/-hinweise$/, '');
      const a = (block.aufgaben || []).find(x => x.id === aid);
      if (!a) { console.warn('Aufgabe fehlt:', bid, aid); continue; }
      const src = path.join(LSRC, bid, f), out = path.join(LOUT, bid, name + '.pdf');
      if (!only.length && fs.existsSync(out) && fs.statSync(out).mtimeMs > fs.statSync(src).mtimeMs) continue;
      jobs.push({ block, t: { titel: a.text }, src, out, fach: fachName[block.fach] || block.fach,
        art: hinweis ? 'Hinweise' : 'Lösung' });
    }
  }
  for (const bid of fs.readdirSync(SRC).sort()) {
    if (only.length && !only.includes(bid)) continue;
    const bf = path.join(ROOT, 'data', 'bloecke', bid + '.json');
    if (!fs.existsSync(bf)) { console.warn('Block fehlt im Plan:', bid); continue; }
    const block = JSON.parse(fs.readFileSync(bf, 'utf8'));
    for (const f of fs.readdirSync(path.join(SRC, bid)).filter(f => f.endsWith('.md')).sort()) {
      const tid = f.slice(0, -3);
      const t = (block.themen || []).find(x => x.id === tid);
      if (!t) { console.warn('Thema fehlt:', bid, tid); continue; }
      const src = path.join(SRC, bid, f), out = path.join(OUT, bid, tid + '.pdf');
      if (!only.length && fs.existsSync(out) && fs.statSync(out).mtimeMs > fs.statSync(src).mtimeMs) continue;
      jobs.push({ block, t, src, out, fach: fachName[block.fach] || block.fach });
    }
  }
  if (!jobs.length) { console.log('Nichts zu tun.'); return; }
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const j of jobs) {
    const body = renderMath(fs.readFileSync(j.src, 'utf8'));
    const plain = s => String(s || '').replace(/`/g, '');
    const html = `<!doctype html><html lang="de"><meta charset="utf-8"><style>${KATEX_CSS}${CSS}</style><body>
<div class="kopf"><div class="fach">${plain(j.fach)} · ${plain(j.block.titel)}</div><h1>${plain(j.t.titel)}</h1>
<div class="q">${j.art ? 'STUDDY · ' + j.art : (j.t.skript ? 'Skript ' + plain(j.t.skript) + ' · ' : '') + 'STUDDY-Zusammenfassung zum Abschreiben'}</div></div>
${body}
<div class="fuss">${j.art ? (j.art === 'Hinweise' ? 'Hinweise ohne fertige Lösung. Die vollständige Lösung steht im zweiten PDF.' : 'Neu gesetzt. Die Quelle steht am Anfang des Dokuments.') : 'Eigene Zusammenfassung nach Skript und Altklausuren. Seitenangaben beziehen sich auf das jeweilige Skript.'}</div>
</body></html>`;
    await page.setContent(html, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    fs.mkdirSync(path.dirname(j.out), { recursive: true });
    await page.pdf({ path: j.out, format: 'A4', printBackground: true, displayHeaderFooter: true,
      headerTemplate: '<span></span>',
      footerTemplate: `<div style="font-size:7pt;width:100%;text-align:center;color:#888">${(j.art ? j.art + ': ' : '') + plain(j.t.titel).replace(/</g, '&lt;')} · Seite <span class="pageNumber"></span> von <span class="totalPages"></span></div>`,
      margin: { top: '14mm', bottom: '16mm', left: '15mm', right: '15mm' } });
    console.log('PDF', path.relative(ROOT, j.out));
  }
  await browser.close();
}
main().catch(e => { console.error(e); process.exit(1); });
