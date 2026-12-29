import fs from 'node:fs';
import path from 'node:path';

const ROOT = process.cwd();
const DIST_ROOT = path.join(ROOT, 'dist');
const tokensCss = fs.readFileSync(path.join(ROOT, 'assets', 'tokens.css'), 'utf8');

const APPENDICES = [
  { json: 'content/appendix-yi.json', out: 'appendix-yi.html' },
  { json: 'content/appendix-wu.json', out: 'appendix-wu.html' },
  { json: 'content/appendix-ji.json', out: 'appendix-ji.html' },
];

function escapeHtml(str) {
  return String(str ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function formatRichText(str) {
  return escapeHtml(str)
    .replace(/&lt;small&gt;([\s\S]*?)&lt;\/small&gt;/g, '<small class="en-inline">$1</small>')
    .replace(/&lt;strong&gt;([\s\S]*?)&lt;\/strong&gt;/g, '<strong>$1</strong>');
}

function renderTable(table) {
  if (!table || !Array.isArray(table.headers) || !Array.isArray(table.rows)) return '';
  const ths = table.headers.map((h) => `<th>${escapeHtml(h)}</th>`).join('');
  const trs = table.rows
    .map(
      (row) =>
        `<tr>${row
          .map((cell, idx) => `<td data-label="${escapeHtml(table.headers[idx] || '')}">${formatRichText(cell)}</td>`)
          .join('')}</tr>`
    )
    .join('\n          ');
  return `
      <div class="app-table-wrap">
        <table class="app-table">
          <thead><tr>${ths}</tr></thead>
          <tbody>
          ${trs}
          </tbody>
        </table>
      </div>`;
}

function renderFillableTable(ft) {
  if (!ft || !Array.isArray(ft.headers)) return '';
  const ths = ft.headers.map((h) => `<th>${escapeHtml(h)}</th>`).join('');
  const renderStaticRow = (row, badgeText) =>
    `<tr class="is-example-row">${row
      .map(
        (cell, idx) =>
          `<td data-label="${escapeHtml(ft.headers[idx] || '')}">${idx === 0 && badgeText ? `<span class="row-badge">${escapeHtml(badgeText)}</span>` : ''}${formatRichText(cell)}</td>`
      )
      .join('')}</tr>`;

  const examplesHtml = [
    ft.exampleRow ? renderStaticRow(ft.exampleRow, '示範') : '',
    ft.secondExampleRow ? renderStaticRow(ft.secondExampleRow, '示範二') : '',
  ]
    .filter(Boolean)
    .join('\n          ');

  const blanks = Number(ft.blankRows || 1);
  const blanksHtml = Array.from({ length: blanks }, (_, rIdx) => {
    const tds = ft.headers
      .map((h, cIdx) => {
        const ph = (ft.placeholders && ft.placeholders[cIdx]) || '點擊填寫…';
        return `<td data-label="${escapeHtml(h)}"><textarea class="fillable-input" rows="2" aria-label="${escapeHtml(h)}（第 ${rIdx + 1} 列）" placeholder="${escapeHtml(ph)}"></textarea></td>`;
      })
      .join('');
    return `<tr class="is-blank-row">${tds}</tr>`;
  }).join('\n          ');

  return `
      <div class="app-table-wrap">
        <table class="app-table is-fillable">
          <thead><tr>${ths}</tr></thead>
          <tbody>
          ${examplesHtml}
          ${blanksHtml}
          </tbody>
        </table>
      </div>`;
}

const APPENDIX_CSS = `
  body {
    margin: 0;
    background: var(--bg-page, #faf8f4);
    color: var(--text-main, #1a1d21);
    font-family: "Noto Serif TC", "PMingLiU", "Source Han Serif TC", Georgia, serif;
    font-size: 16.5px;
    line-height: 1.82;
  }
  .app-topbar {
    position: sticky;
    top: 0;
    z-index: 30;
    background: rgba(255, 255, 255, 0.96);
    border-bottom: 1px solid var(--border-subtle, #e2e8f0);
    backdrop-filter: blur(6px);
  }
  .app-topbar-inner {
    max-width: 980px;
    margin: 0 auto;
    padding: 0.65rem 1.2rem;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.6rem;
  }
  .app-nav-group {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.45rem;
  }
  .app-nav-link {
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;
    padding: 0.34rem 0.72rem;
    border-radius: 6px;
    border: 1px solid #cbd5e1;
    background: #fff;
    color: #0f6b4c;
    font-size: 0.88rem;
    font-weight: 600;
    text-decoration: none;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang TC", "Microsoft JhengHei", sans-serif;
  }
  .app-nav-link:hover {
    background: #effaf4;
    border-color: #0f6b4c;
  }
  .app-nav-link.is-current {
    background: #0f6b4c;
    border-color: #0f6b4c;
    color: #fff;
  }
  .app-wrap {
    max-width: 980px;
    margin: 0 auto;
    padding: 1.5rem 1.2rem 3.5rem;
  }
  .app-hero {
    background: linear-gradient(135deg, #0f6b4c 0%, #1d7e5c 100%);
    color: #fff;
    border-radius: 12px;
    padding: 1.65rem 1.75rem;
    box-shadow: 0 4px 16px rgba(15, 107, 76, 0.14);
  }
  .app-meta-row {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.55rem;
    margin-bottom: 0.5rem;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft JhengHei", sans-serif;
    font-size: 0.84rem;
  }
  .app-code-pill {
    background: rgba(255, 255, 255, 0.18);
    padding: 0.15rem 0.6rem;
    border-radius: 999px;
    font-weight: 700;
    letter-spacing: 0.04em;
  }
  .app-draft-badge {
    background: #fef3c7;
    color: #92400e;
    padding: 0.15rem 0.6rem;
    border-radius: 999px;
    font-weight: 700;
  }
  .app-hero h1 {
    margin: 0.25rem 0 0.35rem;
    font-family: "DFKai-SB", "BiauKai", "Kaiti TC", "Noto Serif TC", serif;
    font-size: 2rem;
    line-height: 1.3;
    letter-spacing: 0.02em;
  }
  .app-hero .en-sub {
    display: block;
    font-size: 0.92rem;
    font-weight: 400;
    opacity: 0.9;
    margin-top: 0.25rem;
    font-family: Georgia, serif;
  }
  .manifesto-box {
    margin-top: 1.25rem;
    background: #fff;
    border: 1px solid #d5e6dd;
    border-left: 5px solid #0f6b4c;
    border-radius: 10px;
    padding: 1.15rem 1.35rem;
  }
  .manifesto-title {
    font-weight: 700;
    color: #0f6b4c;
    font-size: 0.96rem;
    margin-bottom: 0.35rem;
  }
  .manifesto-question {
    margin: 0.25rem 0 0.55rem;
    font-size: 1.08rem;
    font-weight: 700;
    color: #133c2e;
  }
  .manifesto-body {
    margin: 0;
    color: #334155;
    font-size: 0.96rem;
  }
  .quick-answers-card {
    margin-top: 1.1rem;
    background: #f3faf6;
    border: 1px solid #c9e4d5;
    border-radius: 10px;
    padding: 1.1rem 1.35rem;
  }
  .quick-answers-card h2 {
    margin: 0 0 0.6rem;
    font-size: 1.05rem;
    color: #0f6b4c;
  }
  .quick-answers-list {
    margin: 0;
    padding-left: 1.25rem;
  }
  .quick-answers-list li {
    margin: 0.35rem 0;
  }
  .intro-prose {
    margin-top: 1.1rem;
    background: #fff;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    padding: 1.15rem 1.35rem;
  }
  .intro-prose p {
    margin: 0.45rem 0;
  }
  .app-jump-bar {
    margin-top: 1.15rem;
    display: flex;
    flex-wrap: wrap;
    gap: 0.45rem;
    padding: 0.75rem 1rem;
    background: #fff;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
  }
  .app-jump-chip {
    display: inline-block;
    padding: 0.26rem 0.65rem;
    border-radius: 999px;
    background: #f1f5f9;
    color: #1e293b;
    font-size: 0.85rem;
    text-decoration: none;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft JhengHei", sans-serif;
  }
  .app-jump-chip:hover {
    background: #e1f3ea;
    color: #0f6b4c;
  }
  .app-section {
    margin-top: 1.35rem;
    background: #fff;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 1.35rem 1.5rem;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
  }
  .app-section h2 {
    margin: 0 0 0.75rem;
    font-family: "DFKai-SB", "BiauKai", "Kaiti TC", "Noto Serif TC", serif;
    font-size: 1.42rem;
    color: #0f6b4c;
    border-bottom: 2px solid #e6f2ec;
    padding-bottom: 0.4rem;
  }
  .en-inline {
    font-size: 0.84em;
    color: #475569;
    font-weight: 400;
    margin-left: 0.25rem;
    font-family: Georgia, serif;
  }
  .app-section p {
    margin: 0.65rem 0;
  }
  .app-advanced-box {
    margin: 0.85rem 0;
    padding: 0.85rem 1rem;
    background: #fffbeb;
    border: 1px solid #fde68a;
    border-left: 4px solid #d97706;
    border-radius: 8px;
    font-size: 0.95rem;
  }
  .app-advanced-title {
    font-weight: 700;
    color: #92400e;
    margin-bottom: 0.25rem;
  }
  .app-table-wrap {
    margin: 0.95rem 0;
    overflow-x: auto;
  }
  .app-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.93rem;
    line-height: 1.6;
  }
  .app-table th {
    background: #f1f7f4;
    color: #0f4e38;
    text-align: left;
    padding: 0.6rem 0.7rem;
    border: 1px solid #d5e3dc;
    font-weight: 700;
  }
  .app-table td {
    padding: 0.6rem 0.7rem;
    border: 1px solid #e2e8f0;
    vertical-align: top;
  }
  .app-table tr.is-example-row td {
    background: #fafdfb;
  }
  .row-badge {
    display: inline-block;
    margin-right: 0.4rem;
    padding: 0.08rem 0.45rem;
    border-radius: 4px;
    background: #0f6b4c;
    color: #fff;
    font-size: 0.76rem;
    font-weight: 700;
    font-family: sans-serif;
  }
  .fillable-input {
    width: 100%;
    box-sizing: border-box;
    padding: 0.4rem 0.5rem;
    border: 1px dashed #94a3b8;
    border-radius: 6px;
    font-family: inherit;
    font-size: 0.9rem;
    background: #fff;
    color: #1a1d21;
    resize: vertical;
  }
  .fillable-input:focus {
    outline: 2px solid #0f6b4c;
    border-style: solid;
  }
  .app-links-row {
    margin-top: 0.9rem;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.45rem;
  }
  .app-links-label {
    font-size: 0.86rem;
    font-weight: 700;
    color: #475569;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft JhengHei", sans-serif;
  }
  .app-lesson-link {
    display: inline-block;
    padding: 0.25rem 0.65rem;
    border-radius: 6px;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    color: #1e40af;
    font-size: 0.86rem;
    text-decoration: none;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft JhengHei", sans-serif;
  }
  .app-lesson-link:hover {
    background: #dbeafe;
  }
  .app-glossary {
    margin-top: 1.6rem;
    background: #fff;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 1.35rem 1.5rem;
  }
  .app-glossary h2 {
    margin: 0 0 0.85rem;
    font-family: "DFKai-SB", "BiauKai", "Kaiti TC", "Noto Serif TC", serif;
    font-size: 1.35rem;
    color: #0f6b4c;
  }
  .glossary-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 0.75rem;
  }
  .glossary-item {
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 0.75rem 0.9rem;
    background: #fafcfb;
  }
  .glossary-term {
    font-weight: 700;
    color: #0f4e38;
    margin-bottom: 0.25rem;
  }
  .glossary-def {
    margin: 0;
    font-size: 0.92rem;
    color: #334155;
  }
  @media (max-width: 760px) {
    .app-wrap {
      padding: 1rem 0.85rem 2.5rem;
    }
    .app-hero {
      padding: 1.2rem 1.1rem;
    }
    .app-hero h1 {
      font-size: 1.52rem;
    }
    .app-section, .app-glossary {
      padding: 1rem 0.95rem;
    }
    .app-table, .app-table thead, .app-table tbody, .app-table th, .app-table td, .app-table tr {
      display: block;
      width: 100%;
      box-sizing: border-box;
    }
    .app-table thead {
      display: none;
    }
    .app-table tr {
      margin-bottom: 0.85rem;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      overflow: hidden;
      background: #fff;
    }
    .app-table td {
      border: none;
      border-bottom: 1px solid #e2e8f0;
      padding: 0.5rem 0.7rem;
    }
    .app-table td:last-child {
      border-bottom: none;
    }
    .app-table td::before {
      content: attr(data-label);
      display: block;
      font-weight: 700;
      font-size: 0.82rem;
      color: #0f6b4c;
      margin-bottom: 0.2rem;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft JhengHei", sans-serif;
    }
  }
  @media print {
    .app-topbar, .app-jump-bar { display: none; }
    body { background: #fff; }
    .app-section, .app-glossary { break-inside: avoid; box-shadow: none; }
  }
`;

function buildAppendixHtml(data, allMeta) {
  const peerLinksHtml = allMeta
    .map((m) => {
      const isCurr = m.slug === data.slug;
      return `<a class="app-nav-link${isCurr ? ' is-current' : ''}" href="./${m.out}">${escapeHtml(m.title)}</a>`;
    })
    .join('\n          ');

  const jumpChipsHtml = data.sections
    .map((s) => `<a class="app-jump-chip" href="#${escapeHtml(s.id)}">${escapeHtml(s.title)}</a>`)
    .join('\n        ') + `\n        <a class="app-jump-chip" href="#glossary">本頁詞彙</a>`;

  const quickAnswersHtml = data.quickAnswers
    .map((item) => `<li><strong>${escapeHtml(item.q)}</strong> ${formatRichText(item.a)}</li>`)
    .join('\n          ');

  const introHtml = data.introParagraphs
    .map((p) => `<p>${formatRichText(p)}</p>`)
    .join('\n        ');

  const sectionsHtml = data.sections
    .map((sec) => {
      const parasHtml = sec.paragraphs.map((p) => `<p>${formatRichText(p)}</p>`).join('\n      ');
      const tableHtml = sec.table ? renderTable(sec.table) : '';
      const fillableHtml = sec.fillableTable ? renderFillableTable(sec.fillableTable) : '';
      const advHtml = sec.advancedNote
        ? `<div class="app-advanced-box"><div class="app-advanced-title">${escapeHtml(sec.advancedNote.title)}</div><div>${formatRichText(sec.advancedNote.body)}</div></div>`
        : '';
      const linksHtml =
        Array.isArray(sec.links) && sec.links.length > 0
          ? `<div class="app-links-row"><span class="app-links-label">回到相關課節：</span>${sec.links
              .map((l) => `<a class="app-lesson-link" href="${escapeHtml(l.href)}">${escapeHtml(l.label)}</a>`)
              .join('')}</div>`
          : '';
      return `
    <section id="${escapeHtml(sec.id)}" class="app-section" aria-labelledby="${escapeHtml(sec.id)}-h2">
      <h2 id="${escapeHtml(sec.id)}-h2">${escapeHtml(sec.title)} <small class="en-inline">${escapeHtml(sec.titleEn)}</small></h2>
      ${parasHtml}
      ${tableHtml}
      ${fillableHtml}
      ${advHtml}
      ${linksHtml}
    </section>`;
    })
    .join('\n');

  const glossaryHtml = data.glossary
    .map(
      (g) => `
        <div class="glossary-item">
          <div class="glossary-term">${escapeHtml(g.term)} <small class="en-inline">${escapeHtml(g.termEn)}</small></div>
          <p class="glossary-def">${formatRichText(g.definition)}</p>
        </div>`
    )
    .join('');

  return `<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>${escapeHtml(data.title)}｜《實用聖詩學》2026</title>
  <style>
${tokensCss}
${APPENDIX_CSS}
  </style>
</head>
<body>
  <header class="app-topbar">
    <div class="app-topbar-inner">
      <nav class="app-nav-group" aria-label="總覽與共用附頁導覽">
        <a class="app-nav-link" href="./index.html">← 回課程總覽</a>
        ${peerLinksHtml}
      </nav>
    </div>
  </header>

  <main class="app-wrap">
    <section class="app-hero" aria-labelledby="appHeroTitle">
      <div class="app-meta-row">
        <span class="app-code-pill">${escapeHtml(data.internalCode)}｜全課共用附頁</span>
        <span class="app-draft-badge">${escapeHtml(data.statusBadge)}</span>
      </div>
      <h1 id="appHeroTitle">${escapeHtml(data.title)}<small class="en-sub">${escapeHtml(data.titleEn)}</small></h1>
    </section>

    <aside class="manifesto-box" aria-label="課程宣言">
      <div class="manifesto-title">${escapeHtml(data.manifesto.heading)} <small class="en-inline">${escapeHtml(data.manifesto.headingEn)}</small></div>
      <p class="manifesto-question">「${escapeHtml(data.manifesto.question)}」</p>
      <p class="manifesto-body">${formatRichText(data.manifesto.body)}</p>
    </aside>

    <section class="quick-answers-card" aria-label="${escapeHtml(data.quickAnswersTitle)}">
      <h2>${escapeHtml(data.quickAnswersTitle)}</h2>
      <ul class="quick-answers-list">
        ${quickAnswersHtml}
      </ul>
    </section>

    <section class="intro-prose" aria-label="使用說明">
      ${introHtml}
    </section>

    <nav class="app-jump-bar" aria-label="本頁各節跳轉">
      ${jumpChipsHtml}
    </nav>

    ${sectionsHtml}

    <section id="glossary" class="app-glossary" aria-labelledby="glossaryHeading">
      <h2 id="glossaryHeading">本頁詞彙 <small class="en-inline">Glossary</small></h2>
      <div class="glossary-grid">
        ${glossaryHtml}
      </div>
    </section>
  </main>
</body>
</html>`;
}

const loaded = APPENDICES.map((entry) => ({
  ...entry,
  data: JSON.parse(fs.readFileSync(path.join(ROOT, entry.json), 'utf8')),
}));

const allMeta = loaded.map((x) => ({
  slug: x.data.slug,
  out: x.out,
  title: x.data.title,
}));

for (const item of loaded) {
  const html = buildAppendixHtml(item.data, allMeta);
  const rootOut = path.join(ROOT, item.out);
  const distOut = path.join(DIST_ROOT, item.out);
  fs.writeFileSync(rootOut, html, 'utf8');
  if (fs.existsSync(DIST_ROOT)) {
    fs.writeFileSync(distOut, html, 'utf8');
  }
  const kb = Math.round(Buffer.byteLength(html, 'utf8') / 1024);
  console.log(`Built ${rootOut} (${kb} KB)`);
}
