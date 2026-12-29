import fs from 'fs';
import path from 'path';

const rootDir = process.cwd();
const dataPath = path.join(rootDir, 'content', 'reference-hymns.json');
const tokensPath = path.join(rootDir, 'assets', 'tokens.css');
const outHtmlPath = path.join(rootDir, 'reference-hymns.html');
const outMdPath = path.join(rootDir, '_spec', 'reference-hymns-12w.md');

const data = JSON.parse(fs.readFileSync(dataPath, 'utf8'));
const tokensCss = fs.readFileSync(tokensPath, 'utf8');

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
    .replace(/&lt;small&gt;([\s\S]*?)&lt;\/small&gt;/g, '<small class="en-inline">$1</small>');
}

function stripSmallTags(str) {
  return String(str ?? '').replace(/<small>([\s\S]*?)<\/small>/g, '（$1）');
}

function escapeMdCell(str) {
  return stripSmallTags(str).replace(/\|/g, '\\|').replace(/\r?\n/g, ' ');
}

function encodeRelativeHref(relPath) {
  return relPath
    .split('/')
    .map((seg) => (seg === '.' || seg === '..' ? seg : encodeURIComponent(seg)))
    .join('/');
}

const stageColors = [
  '#c9892d', '#c9892d', '#c9892d',
  '#2f7d4f', '#2f7d4f', '#2f7d4f',
  '#2a6f97', '#2a6f97', '#2a6f97',
  '#b85c38', '#b85c38', '#b85c38'
];

const quickJumpHtml = data.lessons
  .map((l) => `<a class="week-jump-chip" href="#week-${l.week}">第 ${l.week} 課</a>`)
  .join('');

const sectionsHtml = data.lessons
  .map((lesson) => {
    const accent = stageColors[lesson.week - 1] || '#1b2a4a';
    const cardsHtml = lesson.hymns
      .map((h) => {
        const titleBlock = h.altTitleZh
          ? `${escapeHtml(h.titleZh)} <span class="lib-alt-name">又名：${escapeHtml(h.altTitleZh)}</span>`
          : escapeHtml(h.titleZh);
        const subLine = [
          h.titleEn ? `<div class="ref-title-en">${escapeHtml(h.titleEn)}</div>` : '',
          h.authorOrGroup ? `<div class="ref-title-author">${escapeHtml(h.authorOrGroup)}</div>` : ''
        ]
          .filter(Boolean)
          .join('');
        const backupTag = h.isBackup ? `<span class="badge badge-backup">備選</span>` : '';
        const coreTag = h.coreHymnId
          ? `<a class="badge badge-core" href="../practical_hymnology/core_hymns.html" target="_blank" rel="noopener noreferrer">二十六首核心聖詩 #${escapeHtml(h.coreHymnId)}</a>`
          : '';
        const pendingTag =
          h.verificationStatus === '待核對'
            ? `<span class="badge badge-warn">待核對</span>`
            : '';
        const badgesHtml = [backupTag, coreTag, pendingTag].filter(Boolean).join('\n');

        const libLink = h.libraryPath
          ? `<a class="action-link primary" href="${escapeHtml(encodeRelativeHref(h.libraryPath))}" target="_blank" rel="noopener noreferrer">看詩庫原頁 ↗</a>`
          : '';
        const extLabel = h.libraryPath ? '外部查證連結 ↗' : '外部資料連結 ↗';
        const extLink = h.externalUrl
          ? `<a class="action-link secondary" href="${escapeHtml(h.externalUrl)}" target="_blank" rel="noopener noreferrer">${extLabel}</a>`
          : '';

        return `
          <article class="ref-hymn-card${h.isBackup ? ' is-backup' : ''}">
            <div class="ref-card-head">
              <div class="ref-titles">
                <h3 class="ref-title-zh">${titleBlock}</h3>
                ${subLine}
              </div>
              ${badgesHtml ? `<div class="ref-badges">${badgesHtml}</div>` : ''}
            </div>
            <dl class="ref-meta-list">
              <div><dt>年代</dt><dd>${escapeHtml(h.year)}</dd></div>
              <div><dt>神學傳統與風格</dt><dd>${formatRichText(h.tradition)}｜${formatRichText(h.style)}</dd></div>
              <div><dt>選用理由</dt><dd>${escapeHtml(h.reason)}</dd></div>
            </dl>
            <p class="ref-note">${escapeHtml(h.yearNote)}</p>
            <div class="ref-actions">
              ${libLink}
              ${extLink}
            </div>
          </article>`;
      })
      .join('\n');

    return `
      <section id="week-${lesson.week}" class="week-section" style="--week-accent: ${accent}">
        <header class="week-header">
          <div class="week-header-main">
            <span class="week-pill">第 ${lesson.week} 課</span>
            <h2>${escapeHtml(lesson.lessonTitle)}</h2>
            <p class="pillar-line"><strong>主柱聖詩：</strong>${escapeHtml(lesson.pillarHymn)}</p>
          </div>
          <a class="goto-lesson-btn" href="${escapeHtml(lesson.lessonHref)}">前往第 ${lesson.week} 課 →</a>
        </header>
        <div class="ref-grid">
          ${cardsHtml}
        </div>
      </section>`;
  })
  .join('\n');

const footerLinksHtml = data.footerReferences
  .map(
    (ref) =>
      `<li><a href="${escapeHtml(ref.href)}" target="_blank" rel="noopener noreferrer">${escapeHtml(ref.label)} ↗</a></li>`
  )
  .join('\n');

const html = `<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>${escapeHtml(data.title)}｜《實用聖詩學》2026</title>
  <style>
${tokensCss}

.ref-page-shell {
  max-width: 1120px;
  margin: 0 auto;
  padding: 1.5rem 1.25rem 3.5rem;
}

.ref-hero {
  background: linear-gradient(135deg, #0f6b4c 0%, #1b4d3e 100%);
  color: #ffffff;
  border-radius: 14px;
  padding: 1.65rem 1.85rem;
  box-shadow: var(--shadow-md);
  margin-bottom: 1.25rem;
}

.ref-hero-top {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 0.75rem;
  margin-bottom: 0.85rem;
}

.back-overview-btn {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  padding: 0.42rem 0.9rem;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.16);
  border: 1px solid rgba(255, 255, 255, 0.38);
  color: #ffffff;
  font-family: var(--font-sans);
  font-size: 0.88rem;
  font-weight: 700;
  text-decoration: none;
}

.back-overview-btn:hover {
  background: rgba(255, 255, 255, 0.26);
}

.draft-badge {
  display: inline-block;
  padding: 0.28rem 0.75rem;
  border-radius: 999px;
  background: var(--badge-warn-bg);
  color: var(--badge-warn-ink);
  border: 1px solid var(--badge-warn-border);
  font-family: var(--font-sans);
  font-size: 0.82rem;
  font-weight: 700;
}

.ref-hero h1 {
  margin: 0 0 0.35rem;
  font-family: var(--font-kai);
  font-size: 1.95rem;
  line-height: 1.25;
}

.ref-hero .hero-en {
  font-family: var(--font-sans);
  font-size: 0.92rem;
  opacity: 0.88;
  margin-bottom: 0.65rem;
}

.ref-hero p {
  margin: 0;
  font-family: var(--font-sans);
  font-size: 0.95rem;
  line-height: 1.6;
  max-width: 72ch;
}

.week-jump-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 0.45rem;
  background: var(--bg-surface);
  border: 1px solid var(--border-color);
  border-radius: 10px;
  padding: 0.75rem 1rem;
  margin-bottom: 1.5rem;
  box-shadow: var(--shadow-sm);
}

.week-jump-chip {
  display: inline-block;
  padding: 0.25rem 0.65rem;
  border-radius: 999px;
  background: var(--bg-tint);
  border: 1px solid var(--border-color);
  color: var(--ink-primary);
  font-family: var(--font-sans);
  font-size: 0.84rem;
  font-weight: 600;
  text-decoration: none;
}

.week-jump-chip:hover {
  background: var(--accent-bronze-soft);
  border-color: var(--accent-bronze);
}

.week-section {
  background: var(--bg-surface);
  border: 1px solid var(--border-color);
  border-left: 5px solid var(--week-accent, #1b2a4a);
  border-radius: 12px;
  padding: 1.35rem 1.45rem;
  margin-bottom: 1.45rem;
  box-shadow: var(--shadow-sm);
}

.week-header {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-start;
  gap: 0.85rem;
  padding-bottom: 0.9rem;
  margin-bottom: 1rem;
  border-bottom: 1px solid var(--border-color);
}

.week-pill {
  display: inline-block;
  padding: 0.16rem 0.6rem;
  border-radius: 6px;
  background: var(--week-accent, #1b2a4a);
  color: #ffffff;
  font-family: var(--font-sans);
  font-size: 0.8rem;
  font-weight: 700;
  margin-bottom: 0.35rem;
}

.week-header h2 {
  margin: 0 0 0.25rem;
  font-family: var(--font-kai);
  font-size: 1.32rem;
  color: var(--ink-primary);
  line-height: 1.35;
}

.pillar-line {
  margin: 0;
  font-family: var(--font-sans);
  font-size: 0.9rem;
  color: var(--ink-muted);
}

.goto-lesson-btn {
  display: inline-flex;
  align-items: center;
  padding: 0.45rem 0.95rem;
  border-radius: 8px;
  background: var(--bg-tint);
  border: 1px solid var(--border-strong);
  color: var(--ink-primary);
  font-family: var(--font-sans);
  font-size: 0.86rem;
  font-weight: 700;
  text-decoration: none;
  white-space: nowrap;
}

.goto-lesson-btn:hover {
  background: var(--ink-primary);
  color: #ffffff;
}

.ref-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 0.95rem;
}

.ref-hymn-card {
  display: flex;
  flex-direction: column;
  background: var(--bg-tint);
  border: 1px solid var(--border-color);
  border-radius: 10px;
  padding: 0.95rem 1rem;
}

.ref-hymn-card.is-backup {
  border-style: dashed;
  background: #faf7ef;
}

.ref-card-head {
  margin-bottom: 0.55rem;
}

.ref-title-zh {
  margin: 0 0 0.15rem;
  font-family: var(--font-kai);
  font-size: 1.12rem;
  color: var(--ink-primary);
  line-height: 1.35;
}

.lib-alt-name {
  display: block;
  font-family: var(--font-sans);
  font-size: 0.78rem;
  font-weight: 400;
  color: var(--ink-muted);
}

.ref-title-en {
  font-family: Georgia, serif;
  font-style: italic;
  font-size: 0.88rem;
  color: var(--ink-muted);
}

.ref-title-author {
  font-family: var(--font-sans);
  font-size: 0.84rem;
  color: var(--ink-muted);
}

.ref-badges {
  display: flex;
  flex-wrap: wrap;
  gap: 0.35rem;
  margin-top: 0.45rem;
}

.badge {
  display: inline-block;
  padding: 0.12rem 0.48rem;
  border-radius: 5px;
  font-family: var(--font-sans);
  font-size: 0.74rem;
  font-weight: 700;
  text-decoration: none;
}

.badge-warn {
  background: var(--badge-warn-bg);
  color: var(--badge-warn-ink);
  border: 1px solid var(--badge-warn-border);
}

.badge-core {
  background: var(--tag-doctrine-bg);
  color: var(--tag-doctrine-ink);
  border: 1px solid var(--tag-doctrine-border);
}

.badge-backup {
  background: var(--tag-meter-bg);
  color: var(--tag-meter-ink);
  border: 1px solid var(--tag-meter-border);
}

.ref-meta-list {
  margin: 0 0 0.55rem;
  font-family: var(--font-sans);
  font-size: 0.85rem;
  line-height: 1.5;
}

.ref-meta-list > div {
  margin-bottom: 0.28rem;
}

.ref-meta-list dt {
  display: inline;
  font-weight: 700;
  color: var(--ink-primary);
}

.ref-meta-list dt::after {
  content: "：";
}

.ref-meta-list dd {
  display: inline;
  margin: 0;
  color: var(--ink-body);
}

.ref-note {
  margin: 0 0 0.75rem;
  font-family: var(--font-sans);
  font-size: 0.8rem;
  line-height: 1.5;
  color: var(--ink-muted);
}

.ref-actions {
  margin-top: auto;
  display: flex;
  flex-wrap: wrap;
  gap: 0.45rem;
}

.action-link {
  display: inline-flex;
  align-items: center;
  padding: 0.34rem 0.72rem;
  border-radius: 6px;
  font-family: var(--font-sans);
  font-size: 0.8rem;
  font-weight: 700;
  text-decoration: none;
}

.action-link.primary {
  background: #0f6b4c;
  color: #ffffff;
}

.action-link.primary:hover {
  background: #0b533b;
}

.action-link.secondary {
  background: #ffffff;
  color: var(--ink-primary);
  border: 1px solid var(--border-strong);
}

.action-link.secondary:hover {
  background: var(--bg-subtle);
}

.ref-footer {
  background: var(--bg-surface);
  border: 1px solid var(--border-color);
  border-radius: 12px;
  padding: 1.35rem 1.5rem;
  box-shadow: var(--shadow-sm);
}

.ref-footer h2 {
  margin: 0 0 0.75rem;
  font-family: var(--font-kai);
  font-size: 1.25rem;
  color: var(--ink-primary);
}

.footer-links-list {
  margin: 0;
  padding-left: 1.25rem;
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0.45rem 1.25rem;
  font-family: var(--font-sans);
  font-size: 0.9rem;
}

.footer-links-list a {
  color: #0f6b4c;
  font-weight: 600;
  text-decoration: underline;
  text-underline-offset: 2px;
}

@media (max-width: 960px) {
  .ref-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 767px) {
  .ref-page-shell {
    padding: 0.95rem 0.85rem 2.5rem;
  }

  .ref-hero {
    padding: 1.2rem 1.1rem;
  }

  .ref-hero h1 {
    font-size: 1.52rem;
  }

  .week-section {
    padding: 1rem 0.95rem;
  }

  .ref-grid,
  .footer-links-list {
    grid-template-columns: 1fr;
  }
}
  </style>
</head>
<body>
  <div class="ref-page-shell">
    <header class="ref-hero">
      <div class="ref-hero-top">
        <a class="back-overview-btn" href="./index.html">← 回課程總覽</a>
        <span class="draft-badge">${escapeHtml(data.statusBadge)}</span>
      </div>
      <h1>${escapeHtml(data.title)}</h1>
      <div class="hero-en">${escapeHtml(data.titleEn)}</div>
      <p>收錄第 1 至第 12 課每課 3 首延伸參考聖詩（共 36 首正選，另含第 10 課 1 首備選），僅提供歷史定位、選用理由、詩庫原頁與外部查證連結，不轉載歌詞或樂譜圖片。</p>
    </header>

    <nav class="week-jump-bar" aria-label="各週快速跳轉">
      ${quickJumpHtml}
    </nav>

    <main>
      ${sectionsHtml}
    </main>

    <footer class="ref-footer">
      <h2>參考資料與外部典藏 <small class="en-inline">References &amp; Archives</small></h2>
      <ul class="footer-links-list">
        ${footerLinksHtml}
      </ul>
    </footer>
  </div>
</body>
</html>
`;

const mdRows = [];
for (const lesson of data.lessons) {
  for (const h of lesson.hymns) {
    const weekLabel = h.isBackup ? `第 ${lesson.week} 課（備選）` : `第 ${lesson.week} 課`;
    const titleZh = h.altTitleZh ? `${h.titleZh}（又名：${h.altTitleZh}）` : h.titleZh;
    const titleEnOrAuthor = h.titleEn || h.authorOrGroup || '—';
    const coreCol = h.coreHymnId ? `#${h.coreHymnId}` : '—';
    const libCol = h.libraryPath ? `\`${h.libraryPath}\`` : '無（外部連結）';
    const extCol = h.externalUrl || '—';
    mdRows.push(
      `| ${escapeMdCell(weekLabel)} | ${escapeMdCell(titleZh)} | ${escapeMdCell(titleEnOrAuthor)} | ${escapeMdCell(h.year)} | ${escapeMdCell(h.tradition)} | ${escapeMdCell(h.style)} | ${escapeMdCell(h.reason)} | ${escapeMdCell(coreCol)} | ${escapeMdCell(libCol)} | ${escapeMdCell(extCol)} | ${escapeMdCell(h.verificationStatus)} |`
    );
  }
}

const md = `# 12 課參考聖詩總表（${data.statusBadge}）

> 單一真源：\`content/reference-hymns.json\`｜獨立頁面：\`reference-hymns.html\`  
> 由 \`scripts/build-reference-hymns.mjs\` 同步產生。全表共 36 首正選參考聖詩（第 1–12 課每課 3 首）＋ 第 10 課 1 首備選，僅提供簡介、詩庫原頁與外部查證連結，不轉載歌詞或樂譜圖。

| 課次 | 中文詩名 | 英文詩名／作者團體 | 年代 | 神學傳統 | 風格 | 選用理由 | 二十六首核心聖詩 | 詩庫原頁（以 \`../hymn/\` 起算） | 外部查證連結 | 核對狀態 |
|---|---|---|---|---|---|---|---|---|---|---|
${mdRows.join('\n')}
`;

fs.writeFileSync(outHtmlPath, html, 'utf8');
fs.writeFileSync(outMdPath, md, 'utf8');
console.log(`Built ${outHtmlPath} (${Math.round(Buffer.byteLength(html, 'utf8') / 1024)} KB)`);
console.log(`Synced ${outMdPath}`);
