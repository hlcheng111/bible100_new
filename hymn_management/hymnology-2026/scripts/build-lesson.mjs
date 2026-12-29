import fs from 'node:fs';
import path from 'node:path';
import { escapeHtml, renderGlobalSidebar } from './sidebar-helper.mjs';

const ROOT = process.cwd();
const LESSON_ARG = process.argv[2] || 'lesson-01';

function readOptionalJson(relPath) {
  const fullPath = path.join(ROOT, relPath);
  if (!fs.existsSync(fullPath)) return null;
  return JSON.parse(fs.readFileSync(fullPath, 'utf8'));
}

function encodeRelHref(relPath) {
  return relPath
    .split('/')
    .map((seg) => (seg === '.' || seg === '..' ? seg : encodeURIComponent(seg)))
    .join('/');
}

function formatRichText(str) {
  let out = escapeHtml(str);
  out = out
    .replace(/&lt;small&gt;([\s\S]*?)&lt;\/small&gt;/g, '<small class="en-inline">$1</small>')
    .replace(/&lt;strong&gt;([\s\S]*?)&lt;\/strong&gt;/g, '<strong>$1</strong>')
    .replace(/&lt;em&gt;([\s\S]*?)&lt;\/em&gt;/g, '<em>$1</em>')
    .replace(
      /\[\^(\d+)\]/g,
      '<sup class="fn-ref"><a href="#fn-$1" id="fnref-$1">[$1]</a></sup>'
    )
    .replace(
      /\[\[(appendix-(?:yi|wu|ji)\.html)\|([^\]]+)\]\]/g,
      '<a class="glossary-ref" href="../$1">$2</a>'
    )
    .replace(
      /\[\[([a-z0-9-]+)\|([^\]]+)\]\]/g,
      '<a class="glossary-ref" href="#glossary-$1">$2</a>'
    );
  return out;
}

function getSemanticTagClass(label) {
  const s = String(label || '');
  if (/神學|教義|尼西亞|三一/.test(s)) return 'tag-doctrine';
  if (/牧養|宣教|禮儀|哀歌|安慰|華人|心靈/.test(s)) return 'tag-pastoral';
  if (/格律|曲式|和聲|聲樂|器樂|合唱|編創|適唱/.test(s)) return 'tag-meter';
  if (/AI|賽道|轉譯|歌姬|倫理|黑盒|審校/.test(s)) return 'tag-ai';
  return 'tag-doctrine';
}

function extractStanzaLines(lesson, score) {
  if (Array.isArray(lesson.firstStanzaLines) && lesson.firstStanzaLines.length > 0) {
    return lesson.firstStanzaLines;
  }
  const measures = Array.isArray(score.measures) ? score.measures : [];
  if (measures.length === 0) return [];
  const lines = [];
  let curPhrase = null;
  let curChars = [];
  for (const m of measures) {
    const p = m.phrase || '';
    const chars = (m.lyrics || []).filter((c) => c && c !== '—' && c !== '（休）' && c !== '（換氣）');
    if (curPhrase === null) {
      curPhrase = p;
      curChars = [...chars];
    } else if (p && p === curPhrase) {
      curChars.push(...chars);
    } else {
      if (curChars.length > 0) lines.push(curChars.join(''));
      curPhrase = p;
      curChars = [...chars];
    }
  }
  if (curChars.length > 0) lines.push(curChars.join(''));
  return lines.slice(0, 8);
}

function buildLesson(slug) {
  const lessonPath = path.join(ROOT, 'content', `${slug}.json`);
  const syllabusPath = path.join(ROOT, 'content', 'syllabus.json');
  const templatePath = path.join(ROOT, 'templates', 'lesson.html');
  const tokensCssPath = path.join(ROOT, 'assets', 'tokens.css');
  const lessonCssPath = path.join(ROOT, 'assets', 'lesson.css');
  const shellJsPath = path.join(ROOT, 'assets', 'shell.js');
  const playerJsPath = path.join(ROOT, 'assets', 'hymn-score-player.js');

  const lesson = JSON.parse(fs.readFileSync(lessonPath, 'utf8'));
  const syllabus = JSON.parse(fs.readFileSync(syllabusPath, 'utf8'));
  const scorePath = path.join(ROOT, lesson.scoreRef.scorePath);
  const score = JSON.parse(fs.readFileSync(scorePath, 'utf8'));
  const template = fs.readFileSync(templatePath, 'utf8');
  const tokensCss = fs.readFileSync(tokensCssPath, 'utf8');
  const lessonCss = fs.readFileSync(lessonCssPath, 'utf8');
  const shellJs = fs.readFileSync(shellJsPath, 'utf8');
  const playerJs = fs.readFileSync(playerJsPath, 'utf8');
  const playerConfig = lesson.scorePlayerConfig || {};
  const useRound2Layout = !!playerConfig.useRound2Layout;
  const keyboardJs = playerConfig.enableColorKeyboard
    ? fs.readFileSync(path.join(ROOT, 'assets', 'hymn-keyboard.js'), 'utf8')
    : '';

  function buildOriginalScoreHtml(isDist) {
    const orig = lesson.hymnalOriginalScore;
    if (!orig || !Array.isArray(orig.pages) || orig.pages.length === 0) return '';
    const imgsHtml = orig.pages
      .map((p) => {
        const src = isDist ? p.srcFromDistLesson : p.srcFromRootLesson;
        return `<a class="original-score-link" href="${escapeHtml(src)}" target="_blank" rel="noopener noreferrer"><img src="${escapeHtml(src)}" alt="${escapeHtml(p.alt)}" loading="lazy" /></a>`;
      })
      .join('\n');
    return `
        <section id="original-score" class="original-score-section" aria-labelledby="origScoreHeading">
          <h2 id="origScoreHeading" class="section-h2">詩本原譜 <small class="en-sub">Original Hymnal Score</small></h2>
          <div class="original-score-grid">
            ${imgsHtml}
          </div>
          <p class="original-score-caption">${escapeHtml(orig.caption || '')}</p>
        </section>`;
  }

  const inPageTocItems = [
    '<li><a href="#sing-first">這首詩先唱</a></li>',
    '<li><a href="#takeaway-three">本課帶走三句</a></li>',
    '<li><a href="#intro-card">專題介紹</a></li>',
    '<li><a href="#score-section">互動樂譜與簡譜</a></li>',
    ...lesson.studyBody.map(
      (sec) => `<li><a href="#${escapeHtml(sec.id)}">${escapeHtml(sec.heading)}</a></li>`
    ),
    '<li><a href="#four-dimensions">四維深析</a></li>',
    '<li><a href="#appendix-comparison">三大固定附錄</a></li>',
    '<li><a href="#extensions-homework">延伸教材與課業</a></li>',
    '<li><a href="#lesson-wrapup">課末複習與預告</a></li>',
    '<li><a href="#glossary">詞彙附錄（同頁）</a></li>',
  ].join('\n        ');

  const globalSidebarHtml = renderGlobalSidebar({
    rootDir: ROOT,
    activeSlug: slug,
    inPageTocHtml: inPageTocItems,
    isOverview: false,
    useRound2Layout,
  });

  const n = Number(lesson.lessonNumber || 1);
  const weekEntry = (syllabus.weeks || []).find((w) => w.week === n) || {};
  const stageEntry = (syllabus.stages || []).find((s) => s.id === weekEntry.stageId) || {};
  const nextWeekEntry = (syllabus.weeks || []).find((w) => w.week === n + 1) || null;
  const stationNames = {
    'stage-1': '第一站｜先懂信仰',
    'stage-2': '第二站｜拆開詞曲',
    'stage-3': '第三站｜用在現場',
    'stage-4': '第四站｜華人與展演',
  };
  const weekStationBadge = `W${String(n).padStart(2, '0')} · ${stationNames[weekEntry.stageId] || '課程單元'}`;
  const mustLearnLine = weekEntry.takeaway || lesson.introCard.summary;

  const stanzaLines = extractStanzaLines(lesson, score);
  const hymnStanzaHtml =
    stanzaLines.length > 0
      ? stanzaLines.map((line) => `<div class="stanza-line">${escapeHtml(line)}</div>`).join('\n              ')
      : `<div class="stanza-line">${escapeHtml(lesson.introCard.coreHymn.title)}（請見下方唱譜與歌詞對照）</div>`;

  const topicConnectionHtml = [
    `<strong>所屬階段：</strong>${escapeHtml(stageEntry.label || lesson.stageLabel)}`,
    nextWeekEntry
      ? `<strong>課程銜接：</strong>本課完成後，下一課（第 ${nextWeekEntry.week} 週）將進入「${escapeHtml(nextWeekEntry.title)}」`
      : '<strong>課程銜接：</strong>本課為第 12 週總結展演，整合全學期「一詩多學・一詩多用」成果。',
  ].join('<br />');

  const nextWeekPreviewHtml = nextWeekEntry
    ? `<strong>下週預告（第 ${nextWeekEntry.week} 週）：</strong><a href="./lesson-${String(nextWeekEntry.week).padStart(2, '0')}.html">${escapeHtml(nextWeekEntry.title)}</a> — 定錨詩：${escapeHtml(nextWeekEntry.coreHymn)}`
    : '<strong>學期總結：</strong>全學期 12 週課程至此收尾，請依本課展演流程完成 40% 作品集呈現與半年事奉行動計畫。';

  const prevBtn =
    n > 1
      ? `<a class="topbar-btn" href="./lesson-${String(n - 1).padStart(2, '0')}.html">← 第 ${n - 1} 課</a>`
      : '';
  const nextBtn =
    n < 12
      ? `<a class="topbar-btn primary" href="./lesson-${String(n + 1).padStart(2, '0')}.html">第 ${n + 1} 課 →</a>`
      : '';
  const prevNextNavHtml = `${prevBtn} ${nextBtn}`.trim();

  const pillarTagsHtml = lesson.pillarTags
    .map((tag) =>
      useRound2Layout && tag.href
        ? `<a class="pillar-tag ${getSemanticTagClass(tag.label)}" href="${escapeHtml(tag.href)}">${escapeHtml(tag.label)} <small class="en-inline">${escapeHtml(tag.labelEn)}</small></a>`
        : `<span class="pillar-tag ${getSemanticTagClass(tag.label)}">${escapeHtml(tag.label)} <small class="en-inline">${escapeHtml(tag.labelEn)}</small></span>`
    )
    .join('\n          ');

  const linkedCoursesHtml = (lesson.linkedCourses || [])
    .map(
      (c) => `<a href="${escapeHtml(c.url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(c.label)} ↗</a>`
    )
    .join('\n          ');

  const objectivesHtml = lesson.introCard.objectives
    .map((obj) => {
      const destLink =
        useRound2Layout && obj.href
          ? ` <a class="takeaway-dest-link" href="${escapeHtml(obj.href)}">${escapeHtml(obj.linkLabel || '前往 →')}</a>`
          : '';
      return `<li>${escapeHtml(obj.text)}${destLink}<small class="en-sub">${escapeHtml(obj.textEn)}</small></li>`;
    })
    .join('\n          ');

  function renderAiToolsPanel(targetPlacement) {
    if (!useRound2Layout) return '';
    const cfg = lesson.aiToolsConfig || { placement: 'sec-5', trackIds: [1, 2, 3, 4] };
    if ((cfg.placement || 'sec-5') !== targetPlacement) return '';
    const aiToolsData = readOptionalJson('content/ai-tools.json');
    if (!aiToolsData) return '';
    const allowedIds = Array.isArray(cfg.trackIds) ? cfg.trackIds : [1, 2, 3, 4];
    const tracks = (aiToolsData.tracks || []).filter((tr) => allowedIds.includes(tr.trackId));
    if (tracks.length === 0) return '';
    return `
        <div class="ai-tools-panel">
          <div class="ai-tools-header">可試用工具 <small class="en-inline">Tryable Tools by Track</small></div>
          <p class="ai-tools-note">${escapeHtml(aiToolsData.note)}</p>
          <div class="ai-tools-grid">
            ${tracks
              .map(
                (tr) => `
              <div class="ai-tool-track">
                <div class="ai-tool-track-title">${escapeHtml(tr.trackTitle)}</div>
                <ul>
                  ${(tr.tools || [])
                    .map(
                      (tool) => `
                    <li>
                      <a href="${escapeHtml(tool.url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(tool.name)} ↗</a>
                      <span class="ai-tool-purpose">${escapeHtml(tool.purpose)}</span>
                      <span class="ai-tool-pricing">收費：${escapeHtml(tool.pricing)}</span>
                    </li>`
                    )
                    .join('')}
                </ul>
              </div>`
              )
              .join('')}
          </div>
        </div>`;
  }

  const lessonPlanSectionId = lesson.lessonPlanSectionId || 'sec-6';

  function renderStudySection(sec) {
    const isLessonPlan = sec.id === lessonPlanSectionId || String(sec.heading || '').includes('教案');
    const paras = sec.paragraphs
      .map((p) => {
        studyCharCount += p.length;
        if (isLessonPlan && /90 分鐘(課堂)?流程/.test(p) && p.includes('；')) {
          const parts = p.replace(/^<strong>90 分鐘(?:課堂)?流程<\/strong>[：:]\s*/, '').split('；').filter(Boolean);
          return `<div class="callout-title" style="margin-top:0.4rem;">90 分鐘時間軸</div><ol class="lesson-timeline">${parts
            .map((step) => `<li>${formatRichText(step)}</li>`)
            .join('')}</ol>`;
        }
        let htmlP = formatRichText(p);
        if (useRound2Layout && String(p).trim().startsWith('<strong>')) {
          htmlP = htmlP.replace(/^<strong>/, '<strong class="lead-strong">');
        }
        return `<p>${htmlP}</p>`;
      })
      .join('\n        ');

    const bulletsHtml =
      Array.isArray(sec.bullets) && sec.bullets.length > 0
        ? `<ul class="study-bullets">\n          ${sec.bullets
            .map((b) => {
              studyCharCount += b.length;
              return `<li>${formatRichText(b)}</li>`;
            })
            .join('\n          ')}\n        </ul>`
        : '';

    const tableHtml =
      sec.table && Array.isArray(sec.table.headers) && Array.isArray(sec.table.rows)
        ? `
          <div class="study-table-wrap">
            ${sec.table.title ? `<h3 class="section-h3">${escapeHtml(sec.table.title)}${sec.table.titleEn ? `<small class="en-sub">${escapeHtml(sec.table.titleEn)}</small>` : ''}</h3>` : ''}
            <table class="comparison-table">
              <thead>
                <tr>${sec.table.headers.map((h) => `<th>${escapeHtml(h)}</th>`).join('')}</tr>
              </thead>
              <tbody>
                ${sec.table.rows
                  .map(
                    (row) => `<tr>${row.map((cell, idx) => `<td data-label="${escapeHtml(sec.table.headers[idx] || '')}">${formatRichText(cell)}</td>`).join('')}</tr>`
                  )
                  .join('')}
              </tbody>
            </table>
          </div>`
        : '';

    const subs = (sec.subsections || [])
      .map((sub) => {
        const subParas = sub.paragraphs
          .map((p) => {
            studyCharCount += p.length;
            return `<p>${formatRichText(p)}</p>`;
          })
          .join('\n          ');
        if (sub.isAdvanced) {
          return `
          <details id="${escapeHtml(sub.id)}" class="advanced-details">
            <summary><span class="tier-badge">進階</span> ${escapeHtml(sub.subheading)} <small class="en-inline">${escapeHtml(sub.subheadingEn)}</small></summary>
            <div class="advanced-details-body">
              ${subParas}
            </div>
          </details>`;
        }
        return `
          <div id="${escapeHtml(sub.id)}">
            <h3 class="section-h3">${escapeHtml(sub.subheading)}<small class="en-sub">${escapeHtml(sub.subheadingEn)}</small></h3>
            ${subParas}
          </div>`;
      })
      .join('\n');

    const callout = sec.callout
      ? `
        <div class="callout-box">
          <div class="callout-title">${escapeHtml(sec.callout.title)} <small class="en-inline">${escapeHtml(sec.callout.titleEn)}</small></div>
          <p style="margin:0;">${formatRichText(sec.callout.body)}</p>
        </div>`
      : '';

    const teachingNoteHtml = sec.teachingNote
      ? `
        <aside class="teaching-note-box">
          <div class="teaching-note-title">${escapeHtml(sec.teachingNote.title)}${sec.teachingNote.titleEn ? ` <small class="en-inline">${escapeHtml(sec.teachingNote.titleEn)}</small>` : ''}</div>
          <p class="teaching-note-body">${formatRichText(sec.teachingNote.body)}</p>
          ${sec.teachingNote.href ? `<a class="teaching-note-link" href="${escapeHtml(sec.teachingNote.href)}">${escapeHtml(sec.teachingNote.linkLabel || '前往相關段落 →')}</a>` : ''}
        </aside>`
      : '';

    const aiToolsHtml = sec.id === 'sec-5' ? renderAiToolsPanel('sec-5') : '';

    const colorStyle = useRound2Layout && sec.themeColor ? ` style="--sec-color:${escapeHtml(sec.themeColor)};"` : '';
    return {
      paras,
      bulletsHtml,
      tableHtml,
      subs,
      callout,
      teachingNoteHtml,
      html: `
      <article id="${escapeHtml(sec.id)}" class="study-article-block"${colorStyle}>
        <h2 class="section-h2">${escapeHtml(sec.heading)}<small class="en-sub">${escapeHtml(sec.headingEn)}</small></h2>
        ${paras}
        ${bulletsHtml}
        ${tableHtml}
        ${subs}
        ${callout}
        ${teachingNoteHtml}
        ${aiToolsHtml}
      </article>`,
    };
  }

  let studyCharCount = 0;
  let appendixLessonPlanHtml = '';
  const bodySections = [];
  for (const sec of lesson.studyBody) {
    const rendered = renderStudySection(sec);
    if (useRound2Layout && sec.id === lessonPlanSectionId) {
      const pptHtml =
        lesson.ppt && lesson.ppt.href
          ? `<div class="ppt-slot"><a href="${escapeHtml(lesson.ppt.href)}" target="_blank" rel="noopener noreferrer">${escapeHtml(lesson.ppt.title || '課堂簡報')} ↗</a>${lesson.ppt.description ? `<span>${escapeHtml(lesson.ppt.description)}</span>` : ''}</div>`
          : '';
      appendixLessonPlanHtml = `
        <section id="appendix-lesson-plan" class="appendix-card" aria-labelledby="app4Heading">
          <h2 id="app4Heading" class="section-h2">
            附錄四：教案
            <small class="en-sub">Appendix 4: Lesson Plan</small>
          </h2>
          ${rendered.paras}
          ${rendered.bulletsHtml}
          ${rendered.tableHtml}
          ${rendered.subs}
          ${rendered.callout}
          ${rendered.teachingNoteHtml}
          ${pptHtml}
        </section>`;
    } else {
      bodySections.push(rendered.html);
    }
  }
  const studyBodyHtml = bodySections.join('\n');

  const footnotesHtml =
    lesson.footnotes && lesson.footnotes.length > 0
      ? `<div id="footnotes" class="footnotes-block" aria-label="研讀註腳">
          <h3>註腳 <small class="en-inline">Footnotes</small></h3>
          <ol class="footnotes-list">
            ${lesson.footnotes
              .map(
                (fn) =>
                  `<li id="fn-${escapeHtml(fn.id)}">${formatRichText(fn.text)} <a class="fn-back" href="#fnref-${escapeHtml(fn.id)}" aria-label="返回正文註腳 ${escapeHtml(fn.id)}">↩</a></li>`
              )
              .join('\n            ')}
          </ol>
        </div>`
      : '';

  const fourDimCardsHtml = lesson.fourDimensions.cards
    .map((card) => {
      const qItems = card.keyQuestions.map((q) => `<li>${formatRichText(q)}</li>`).join('');
      const aItems = card.analysisPoints.map((a) => `<li>${formatRichText(a)}</li>`).join('');
      const dimStyle = useRound2Layout && card.themeColor ? ` style="--dim-color:${escapeHtml(card.themeColor)};"` : '';
      const weightTagHtml =
        !useRound2Layout && card.reportWeightNote
          ? `<span class="dim-weight-tag">${escapeHtml(card.reportWeightNote)}</span>`
          : '';
      return `
      <article class="dim-card"${dimStyle}>
        <div class="dim-card-header">
          <h3>${escapeHtml(card.dimension)}<small class="en-sub">${escapeHtml(card.dimensionEn)}</small></h3>
          ${weightTagHtml}
        </div>
        <div class="dim-sublabel">核心提問 <small class="en-inline">Key Questions</small></div>
        <ul>${qItems}</ul>
        <div class="dim-sublabel">深析要點 <small class="en-inline">Analytical Points</small></div>
        <ul>${aItems}</ul>
      </article>`;
    })
    .join('\n');

  const app1 = lesson.appendices.textTuneComparison;
  const app1RowsHtml = app1.rows
    .map(
      (r) => `
      <tr>
        <td data-label="詩行與音節">${formatRichText(r.stanzaOrLine)}</td>
        <td data-label="神學焦點">${formatRichText(r.theologicalFocus)}</td>
        <td data-label="曲調與節奏手法">${formatRichText(r.musicalGesture)}</td>
        <td data-label="會眾聽覺效應">${formatRichText(r.congregationalEffect)}</td>
      </tr>`
    )
    .join('\n');

  const app1VersionEvolutionHtml =
    app1.versionEvolution
      ? `
          <details class="advanced-details">
            <summary><span class="tier-badge">進階</span> ${escapeHtml(app1.versionEvolution.title)} <small class="en-inline">${escapeHtml(app1.versionEvolution.titleEn)}</small></summary>
            <div class="advanced-details-body">
              <p><strong>曲調演變：</strong>${formatRichText(app1.versionEvolution.tuneEvolution)}</p>
              <p style="margin-bottom:0.35rem;"><strong>中譯版本對照：</strong></p>
              <ul class="version-list">
                ${(app1.versionEvolution.translations || [])
                  .map(
                    (tr) => `
                  <li>
                    <strong>${escapeHtml(tr.label)}</strong>：${formatRichText(tr.detail)}
                    ${tr.url ? ` <a href="${escapeHtml(tr.url)}" target="_blank" rel="noopener noreferrer">Hymnary.org ↗</a>` : ''}
                  </li>`
                  )
                  .join('')}
              </ul>
            </div>
          </details>`
      : '';

  const app2 = lesson.appendices.multiUseDemo;
  const app2ScenariosHtml = app2.scenarios
    .map(
      (s) => `
      <div class="scenario-item">
        <h3>${escapeHtml(s.context)}<small class="en-sub">${escapeHtml(s.contextEn)}</small></h3>
        <p style="margin:0.25rem 0;"><strong>編排配置：</strong>${formatRichText(s.arrangement)}</p>
        <p style="margin:0.25rem 0 0;"><strong>禮儀角色：</strong>${formatRichText(s.liturgicalRole)}</p>
      </div>`
    )
    .join('\n');

  const app3 = lesson.appendices.aiFourTrackChecklist;
  const app3ReviewExamplesHtml =
    Array.isArray(app3.reviewExamples) && app3.reviewExamples.length > 0
      ? `
          <div class="review-examples-wrap">
            <h3 class="section-h3">人工審校範例（教學示例）<small class="en-sub">Human Review Examples (Pedagogical Samples)</small></h3>
            <table class="comparison-table review-examples-table">
              <thead>
                <tr>
                  <th>類別 <small class="en-sub">Category</small></th>
                  <th>AI 初稿問題 <small class="en-sub">AI Draft Issue</small></th>
                  <th>人工修正 <small class="en-sub">Human Correction</small></th>
                  <th>修正理由 <small class="en-sub">Rationale</small></th>
                </tr>
              </thead>
              <tbody>
                ${app3.reviewExamples
                  .map(
                    (ex) => `
                  <tr>
                    <td data-label="類別">${escapeHtml(ex.category)}</td>
                    <td data-label="AI 初稿問題">${formatRichText(ex.aiIssue)}</td>
                    <td data-label="人工修正">${formatRichText(ex.humanFix)}</td>
                    <td data-label="修正理由">${formatRichText(ex.reason)}</td>
                  </tr>`
                  )
                  .join('')}
              </tbody>
            </table>
            ${app3.reviewExamplesNote ? `<p class="review-examples-note">${formatRichText(app3.reviewExamplesNote)}</p>` : ''}
          </div>`
      : '';
  const app3TracksHtml = app3.tracks
    .map((t, tIdx) => {
      const checks = t.checkItems
        .map(
          (item, cIdx) => `
          <li>
            <input type="checkbox" id="chk-${tIdx}-${cIdx}" />
            <label for="chk-${tIdx}-${cIdx}">${formatRichText(item)}</label>
          </li>`
        )
        .join('');
      return `
      <div class="track-item">
        <h3>${escapeHtml(t.trackName)}<small class="en-sub">${escapeHtml(t.trackNameEn)}</small></h3>
        <ul class="checklist-items">${checks}</ul>
      </div>`;
    })
    .join('\n');

  const extensionsHtml = lesson.extensionsAndHomework.extensions
    .map((ext) => {
      const titleHtml =
        useRound2Layout && ext.url
          ? `<a href="${escapeHtml(ext.url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(ext.title)} ↗</a>`
          : escapeHtml(ext.title);
      return `
      <div class="scenario-item">
        <h3>${titleHtml}<small class="en-sub">${escapeHtml(ext.titleEn)}</small></h3>
        <p style="margin:0.3rem 0 0;">${formatRichText(ext.description)}</p>
      </div>`;
    })
    .join('\n');

  const homeworkHtml = lesson.extensionsAndHomework.homework
    .map((hw) => {
      const hwTableHtml = hw.table
        ? `<div class="study-table-wrap" style="margin-top:0.75rem;">
            ${hw.table.title ? `<div class="study-table-title">${escapeHtml(hw.table.title)}${hw.table.titleEn ? ` <small class="en-inline">${escapeHtml(hw.table.titleEn)}</small>` : ''}</div>` : ''}
            <table class="study-table">
              <thead><tr>${(hw.table.headers || []).map((h) => `<th>${formatRichText(h)}</th>`).join('')}</tr></thead>
              <tbody>${(hw.table.rows || []).map((r) => `<tr>${r.map((c) => `<td>${formatRichText(c)}</td>`).join('')}</tr>`).join('')}</tbody>
            </table>
          </div>`
        : '';
      return `
      <div class="hw-item">
        <h3>${escapeHtml(hw.taskTitle)}<small class="en-sub">${escapeHtml(hw.taskTitleEn)}</small></h3>
        <p style="margin:0.3rem 0;">${formatRichText(hw.instructions)}</p>
        <p style="margin:0;font-size:0.92rem;"><strong>繳交成果：</strong>${formatRichText(hw.deliverable)}</p>
        ${hwTableHtml}
      </div>`;
    })
    .join('\n');

  const glossaryHtml = lesson.glossary
    .map(
      (g) => `
      <div id="glossary-${escapeHtml(g.id)}" class="glossary-item">
        <div class="glossary-term">${escapeHtml(g.term)}<small class="en-sub">${escapeHtml(g.termEn)}</small></div>
        <p class="glossary-def">${escapeHtml(g.definition)}</p>
        ${g.definitionEn ? `<p class="glossary-def-en">${escapeHtml(g.definitionEn)}</p>` : ''}
      </div>`
    )
    .join('\n');

  const topbarJumpRowHtml = useRound2Layout
    ? `
        <nav class="topbar-jump-row" aria-label="本課段落跳轉">
          <a class="jump-link" href="#study-body">課文</a>
          <a class="jump-link" href="#original-score">原譜</a>
          <a class="jump-link" href="#sing-first">詩歌</a>
          <a class="jump-link" href="#score-section">唱譜</a>
          <a class="jump-link" href="#four-dimensions">深析</a>
          <button type="button" id="topbarAppBtn" class="jump-app-btn" aria-expanded="false" aria-controls="topbarAppMenu">附錄 ▾</button>
          <a class="jump-link" href="#extensions-homework">實踐</a>
          <a class="jump-link" href="#lesson-wrapup">回訪</a>
          <a class="jump-link" href="#glossary">詞彙</a>
        </nav>
        <div id="topbarAppMenu" class="topbar-app-menu" hidden>
          <a href="#appendix-comparison">附錄一：文本與曲調對照</a>
          <a href="#appendix-multiuse">附錄二：一曲多用微縮示範</a>
          <a href="#appendix-ai-checklist">附錄三：AI 審校清單</a>
          <a href="#appendix-lesson-plan">附錄四：教案</a>
        </div>`
    : '';

  const stageSubHtml = useRound2Layout
    ? ''
    : `<span class="stage-sub">${escapeHtml(lesson.stageLabel)}<small class="en-inline">${escapeHtml(lesson.stageLabelEn)}</small></span>`;

  const headerLinkedModulesHtml = useRound2Layout
    ? ''
    : `<div class="linked-courses">
            <strong>聯結科目 <small class="en-inline">Linked Modules</small>：</strong>
            ${linkedCoursesHtml}
          </div>`;

  const legacyJumpBarHtml = useRound2Layout
    ? ''
    : `
        <!-- 本課頁內跳轉列 -->
        <nav class="lesson-jump-bar" aria-label="本課段落跳轉">
          <span class="jump-bar-label">本課跳轉</span>
          <a class="jump-pill" href="#original-score">原譜</a>
          <a class="jump-pill" href="#sing-first">先唱</a>
          <a class="jump-pill" href="#score-section">唱譜</a>
          <a class="jump-pill" href="#intro-card">本週門</a>
          <a class="jump-pill" href="#study-body">正文</a>
          <a class="jump-pill" href="#extensions-homework">實踐</a>
          <a class="jump-pill" href="#lesson-wrapup">回訪</a>
          <a class="jump-pill" href="#glossary">詞彙</a>
        </nav>`;

  function buildStanzas2to4Html() {
    const stanzas = Array.isArray(lesson.stanzas2to4) ? lesson.stanzas2to4 : [];
    if (stanzas.length === 0 && !lesson.stanzas2to4Note) return '';
    const lastStanzaNum = stanzas.length > 0 ? stanzas.length + 1 : 4;
    const rangeZh = lastStanzaNum > 2 ? `第 2–${lastStanzaNum} 節` : '第 2 節';
    const rangeEn = lastStanzaNum > 2 ? `Stanzas 2–${lastStanzaNum}` : 'Stanza 2';
    const stanzasHtml = stanzas.length > 0
      ? `<div class="stanzas-2-4-grid" style="--stanza-cols:${Math.min(3, stanzas.length)};">${stanzas
          .map((lines, idx) => {
            const stanzaNum = idx + 2;
            const linesHtml = (lines || [])
              .map((line) => `<div class="stanza-line">${escapeHtml(line)}</div>`)
              .join('');
            return `
              <div class="hymn-stanza-box">
                <div class="hymn-stanza-label">第 ${stanzaNum} 節 <small class="en-inline">Stanza ${stanzaNum}</small></div>
                <div class="hymn-stanza-lines">${linesHtml}</div>
              </div>`;
          })
          .join('')}</div>`
      : '';
    const noteHtml = lesson.stanzas2to4Note
      ? `<p class="stanzas-2-4-note">${escapeHtml(lesson.stanzas2to4Note)}</p>`
      : '';
    return `
          <details class="stanzas-2-4-details">
            <summary>看${rangeZh} <small class="en-inline">${rangeEn}</small></summary>
            ${stanzasHtml}
            ${noteHtml}
          </details>`;
  }

  function buildExtendedRefHymnsHtml(isDist) {
    if (!useRound2Layout) return '';
    const refData = readOptionalJson('content/reference-hymns.json');
    if (!refData || !Array.isArray(refData.lessons)) return '';
    const weekNum = Number(lesson.lessonNumber);
    const weekEntry = refData.lessons.find((l) => Number(l.week) === weekNum);
    if (!weekEntry || !Array.isArray(weekEntry.hymns)) return '';
    const primaryHymns = weekEntry.hymns.filter((h) => !h.isBackup);
    if (primaryHymns.length === 0) return '';
    const libPrefix = isDist ? '../../../' : '../../';
    const refOverviewHref = (isDist ? '../../reference-hymns.html' : '../reference-hymns.html') + `#week-${weekEntry.week}`;

    const itemsHtml = primaryHymns
      .map((h) => {
        const libHref = h.libraryPath ? encodeRelHref(libPrefix + h.libraryPath.replace(/^\.\.\//, '')) : '';
        return `
              <div class="ext-ref-item">
                <div class="ext-ref-head">
                  <strong>${escapeHtml(h.titleZh)}</strong>${h.titleEn ? ` <small class="en-inline">${escapeHtml(h.titleEn)}</small>` : ''}
                </div>
                <div class="ext-ref-meta">
                  <span><strong>年代：</strong>${escapeHtml(h.year)}</span> ·
                  <span><strong>神學傳統：</strong>${escapeHtml(h.tradition)}</span> ·
                  <span><strong>風格：</strong>${escapeHtml(h.style)}</span>
                </div>
                <div class="ext-ref-reason"><strong>選用理由：</strong>${escapeHtml(h.reason)}</div>
                <div class="ext-ref-links">
                  ${libHref ? `<a href="${escapeHtml(libHref)}" target="_blank" rel="noopener noreferrer">詩庫原頁 ↗</a>` : ''}
                  ${h.externalUrl ? `<a href="${escapeHtml(h.externalUrl)}" target="_blank" rel="noopener noreferrer">外部連結 ↗</a>` : ''}
                </div>
              </div>`;
      })
      .join('');

    return `
          <div class="ext-ref-box">
            <div class="ext-ref-title">延伸參考聖詩 <small class="en-inline">Extended Reference Hymns</small></div>
            <div class="ext-ref-list">${itemsHtml}</div>
            <div class="ext-ref-footer">
              <a href="${escapeHtml(refOverviewHref)}" target="_blank" rel="noopener noreferrer">看 12 課參考聖詩總表 →</a>
            </div>
          </div>`;
  }

  function buildPreDeepContentHtml(isDist) {
    const singHeadingPrefix = useRound2Layout ? '本課詩歌：' : '這首詩先唱：';
    const singFirstBlock = `
        <section id="sing-first" class="sing-first-card" aria-labelledby="singFirstHeading">
          <div class="sing-first-head">
            <div>
              <h2 id="singFirstHeading" class="sing-first-title">${singHeadingPrefix}${escapeHtml(lesson.introCard.coreHymn.title)} <small class="en-inline">${escapeHtml(lesson.introCard.coreHymn.titleEn)} · ${escapeHtml(lesson.introCard.coreHymn.tuneName)}</small></h2>
              <div class="sing-first-meta">
                <span><strong>經文：</strong>${escapeHtml(lesson.introCard.scripture.ref)} <small class="en-inline">${escapeHtml(lesson.introCard.scripture.refEn)}</small></span>
                <span><strong>格律：</strong>${escapeHtml(lesson.introCard.meter)}</span>
                <span><strong>調／拍：</strong>${escapeHtml(score.keySignature)} · ${escapeHtml(score.timeSignature)}</span>
              </div>
            </div>
            <div class="sing-first-actions">
              <a class="sing-cta-btn" href="#score-section">看譜／試唱 ↓</a>
              <a class="sing-sec-btn" href="#four-dimensions">四維深析 ↓</a>
            </div>
          </div>
          <div class="hymn-stanza-box">
            <div class="hymn-stanza-label">第一節歌詞詩行 <small class="en-inline">Stanza 1 (Sing-Along Lines)</small> · <span class="stanza-status">${escapeHtml(score.proofingStatus)}</span></div>
            ${lesson.firstStanzaNote ? `<p class="first-stanza-note">${formatRichText(lesson.firstStanzaNote)}</p>` : ''}
            <div class="hymn-stanza-lines">
              ${hymnStanzaHtml}
            </div>
          </div>
          ${buildStanzas2to4Html()}
        </section>`;

    const originalScoreBlock = buildOriginalScoreHtml(isDist);
    const extRefInner = buildExtendedRefHymnsHtml(isDist);
    const extendedRefBlock = extRefInner
      ? `
        <section id="extended-ref-hymns" class="ext-ref-section" aria-label="延伸參考聖詩">
          ${extRefInner}
        </section>`
      : '';

    const takeawayBlock = `
        <section id="takeaway-three" class="takeaway-strip" aria-labelledby="takeawayHeading">
          <h2 id="takeawayHeading" class="takeaway-title">本課帶走三句 <small class="en-inline">3 Key Takeaways (20s Scan)</small></h2>
          <ol class="takeaway-list">
            ${objectivesHtml}
          </ol>
        </section>`;

    const legacyIntroCard = `
        <section id="intro-card" class="topic-focus-card" aria-labelledby="introHeading">
          <h2 id="introHeading" class="section-h2">專題介紹 <small class="en-sub">Topic Scope &amp; Course Connection</small></h2>
          <p class="topic-summary">${escapeHtml(lesson.introCard.summary)}</p>
          <p><small class="en-sub">${escapeHtml(lesson.introCard.summaryEn)}</small></p>
          <div class="topic-scope-line">
            ${topicConnectionHtml}
          </div>
        </section>`;

    const scoreBlock = useRound2Layout
      ? `
        <section id="score-section" class="score-section" aria-labelledby="scoreHeading">
          <div class="score-header-bar">
            <div>
              <h2 id="scoreHeading" class="section-h2" style="margin-bottom:0.25rem;">
                ${escapeHtml(lesson.scoreRef.sectionTitle)}
                <small class="en-sub">${escapeHtml(lesson.scoreRef.sectionTitleEn)}</small>
              </h2>
            </div>
            <details class="proofing-badge-details">
              <summary class="proofing-badge" role="status">
                <span>校對狀態：${escapeHtml(score.proofingStatus)}</span>
                <small class="en-sub" style="color:inherit;">${escapeHtml(score.proofingStatusEn)}</small>
              </summary>
              <div class="proofing-detail-body">
                <strong>核校說明 <small class="en-inline">Proofing Note</small>：</strong>${escapeHtml(score.proofingNote)}
              </div>
            </details>
          </div>

          <div class="score-meta-strip">
            <div><strong>曲調名稱 <small class="en-inline">Tune</small></strong><span>${escapeHtml(score.tuneName)}</span></div>
            <div><strong>調性 <small class="en-inline">Key</small></strong><span>${escapeHtml(score.keySignature)}</span></div>
            <div><strong>拍號 <small class="en-inline">Time</small></strong><span>${escapeHtml(score.timeSignature)}</span></div>
            <div><strong>曲式 <small class="en-inline">Form</small></strong><span>${escapeHtml(score.formStructure)}</span></div>
          </div>

          <div class="score-usage-guide">
            <div class="score-usage-title">使用說明 <small class="en-inline">How to Use</small></div>
            <ol>
              <li>按「播放」，跟著游標和亮起的琴鍵唱。</li>
              <li>按住琴鍵可以自己試音；開啟「和弦」會同時響三個音。</li>
              <li>不熟五線譜，可展開下方「看簡譜」。</li>
            </ol>
          </div>

          <details class="singing-tips-details">
            <summary>進階視唱提示 <small class="en-inline">Advanced Singing Tips</small></summary>
            <p>${escapeHtml(lesson.scoreRef.singingNotes)}</p>
          </details>

          <div id="hymnScorePlayer"></div>
        </section>`
      : `
        <section id="score-section" class="score-section" aria-labelledby="scoreHeading">
          <div class="score-header-bar">
            <div>
              <h2 id="scoreHeading" class="section-h2" style="margin-bottom:0.25rem;">
                ${escapeHtml(lesson.scoreRef.sectionTitle)}
                <small class="en-sub">${escapeHtml(lesson.scoreRef.sectionTitleEn)}</small>
              </h2>
            </div>
            <div class="proofing-badge" role="status">
              <span>校對狀態：${escapeHtml(score.proofingStatus)}</span>
              <small class="en-sub" style="color:inherit;">${escapeHtml(score.proofingStatusEn)}</small>
            </div>
          </div>

          <div class="score-meta-strip">
            <div><strong>曲調名稱 <small class="en-inline">Tune</small></strong><span>${escapeHtml(score.tuneName)}</span></div>
            <div><strong>調性 <small class="en-inline">Key</small></strong><span>${escapeHtml(score.keySignature)}</span></div>
            <div><strong>拍號 <small class="en-inline">Time</small></strong><span>${escapeHtml(score.timeSignature)}</span></div>
            <div><strong>曲式 <small class="en-inline">Form</small></strong><span>${escapeHtml(score.formStructure)}</span></div>
          </div>

          <div class="proofing-note">
            <strong>核校說明 <small class="en-inline">Proofing Note</small>：</strong>${escapeHtml(score.proofingNote)}
            <br />
            <strong>視唱提示 <small class="en-inline">Singing Tip</small>：</strong>${escapeHtml(lesson.scoreRef.singingNotes)}
          </div>

          <div id="hymnScorePlayer"></div>
        </section>`;

    const beginnerTipHtml =
      useRound2Layout && lesson.introCard.beginnerTip
        ? `<p class="beginner-tip"><strong>初學提示：</strong>${escapeHtml(lesson.introCard.beginnerTip)}</p>`
        : '';

    const infographicHtml =
      useRound2Layout && lesson.infographic && lesson.infographic.src
        ? `<figure class="lesson-infographic"><img src="${escapeHtml(lesson.infographic.src)}" alt="${escapeHtml(lesson.infographic.alt || '')}" />${lesson.infographic.caption ? `<figcaption>${escapeHtml(lesson.infographic.caption)}</figcaption>` : ''}</figure>`
        : '';

    const studyLeadHtml = useRound2Layout
      ? `<div class="lesson-intro-lead">
            <h2 class="section-h2" style="color:#0f6b4c;">本課導言 <small class="en-sub">Lesson Introduction</small></h2>
            <p style="margin:0;">${escapeHtml(lesson.introCard.summary)}<small class="en-sub">${escapeHtml(lesson.introCard.summaryEn)}</small></p>
            ${beginnerTipHtml}
          </div>
          ${infographicHtml}`
      : '';

    const studyBlock = `
        <section id="study-body" class="study-section" aria-label="研讀正文">
          ${studyLeadHtml}
          ${studyBodyHtml}
          ${footnotesHtml}
        </section>`;

    if (useRound2Layout) {
      return [studyBlock, takeawayBlock, originalScoreBlock, singFirstBlock, scoreBlock, extendedRefBlock]
        .filter(Boolean)
        .join('\n');
    }
    return [originalScoreBlock, singFirstBlock, scoreBlock, extendedRefBlock, takeawayBlock, legacyIntroCard, studyBlock]
      .filter(Boolean)
      .join('\n');
  }

  const wrapupInnerHtml = useRound2Layout
    ? `
          <h2 id="wrapupHeading" class="wrapup-title">下週預告 <small class="en-inline">Next Week Preview</small></h2>
          <p class="wrapup-stage-line"><strong>所屬階段：</strong>${escapeHtml(stageEntry.label || lesson.stageLabel)} <small class="en-inline">${escapeHtml(stageEntry.labelEn || lesson.stageLabelEn || '')}</small></p>
          <div class="next-week-box">
            ${nextWeekPreviewHtml}
          </div>`
    : `
          <h2 id="wrapupHeading" class="wrapup-title">課末複習與下週預告 <small class="en-inline">Lesson Review &amp; Next Week</small></h2>
          <ol class="wrapup-review-list">
            ${objectivesHtml}
          </ol>
          <div class="next-week-box">
            ${nextWeekPreviewHtml}
          </div>`;

  const mobileBottomBarHtml = useRound2Layout
    ? ''
    : `
  <!-- 手機版底部捷徑列 -->
  <nav class="mobile-bottom-bar" aria-label="手機版快速捷徑">
    <a href="#sing-first" class="mobile-shortcut-btn primary">先唱</a>
    <a href="#score-section" class="mobile-shortcut-btn">唱譜</a>
    <a href="#extensions-homework" class="mobile-shortcut-btn">實踐</a>
  </nav>`;

  const fourDimReportBannerHtml = useRound2Layout
    ? ''
    : `<div class="report-banner">${escapeHtml(lesson.fourDimensions.reportBadge || '')}</div>`;

  const fourDimFooterNoteHtml = useRound2Layout
    ? `<p class="four-dim-footer-note">這四個角度也是<a href="./lesson-06.html">第 6 課</a>期中分析報告（佔 25%）的架構。</p>`
    : '';

  const replacements = {
    '{{ROUND2_FLAG}}': useRound2Layout ? '1' : '0',
    '{{FOUR_DIM_REPORT_BANNER_HTML}}': fourDimReportBannerHtml,
    '{{FOUR_DIM_FOOTER_NOTE_HTML}}': fourDimFooterNoteHtml,
    '{{TOPBAR_JUMP_ROW_HTML}}': topbarJumpRowHtml,
    '{{STAGE_SUB_HTML}}': stageSubHtml,
    '{{HEADER_LINKED_MODULES_HTML}}': headerLinkedModulesHtml,
    '{{LEGACY_JUMP_BAR_HTML}}': legacyJumpBarHtml,
    '{{APPENDIX_LESSON_PLAN_HTML}}': appendixLessonPlanHtml,
    '{{WRAPUP_INNER_HTML}}': wrapupInnerHtml,
    '{{MOBILE_BOTTOM_BAR_HTML}}': mobileBottomBarHtml,
    '{{INLINE_TOKENS_CSS}}': tokensCss,
    '{{INLINE_LESSON_CSS}}': lessonCss,
    '{{INLINE_SHELL_JS}}': shellJs,
    '{{INLINE_KEYBOARD_JS}}': keyboardJs,
    '{{INLINE_PLAYER_JS}}': playerJs,
    '{{PLAYER_CONFIG_JSON}}': JSON.stringify(playerConfig),
    '{{GLOBAL_SIDEBAR_HTML}}': globalSidebarHtml,
    '{{PREV_NEXT_NAV_HTML}}': prevNextNavHtml,
    '{{SLUG}}': escapeHtml(slug),
    '{{INSTITUTION}}': formatRichText(lesson.institution || ''),
    '{{LINKED_COURSES_HTML}}': linkedCoursesHtml,
    '{{FOOTNOTES_HTML}}': footnotesHtml,
    '{{TITLE}}': escapeHtml(lesson.title),
    '{{TITLE_EN}}': escapeHtml(lesson.titleEn),
    '{{WEEK_STATION_BADGE}}': escapeHtml(weekStationBadge),
    '{{MUST_LEARN_LINE}}': escapeHtml(mustLearnLine),
    '{{HYMN_STANZA_HTML}}': hymnStanzaHtml,
    '{{TOPIC_CONNECTION_HTML}}': topicConnectionHtml,
    '{{NEXT_WEEK_PREVIEW_HTML}}': nextWeekPreviewHtml,
    '{{STAGE_LABEL}}': escapeHtml(lesson.stageLabel),
    '{{STAGE_LABEL_EN}}': escapeHtml(lesson.stageLabelEn),
    '{{PILLAR_TAGS_HTML}}': pillarTagsHtml,
    '{{INTRO_SUMMARY}}': escapeHtml(lesson.introCard.summary),
    '{{INTRO_SUMMARY_EN}}': escapeHtml(lesson.introCard.summaryEn),
    '{{CORE_HYMN_TITLE}}': escapeHtml(lesson.introCard.coreHymn.title),
    '{{CORE_HYMN_EN}}': escapeHtml(lesson.introCard.coreHymn.titleEn),
    '{{CORE_HYMN_TUNE}}': escapeHtml(lesson.introCard.coreHymn.tuneName),
    '{{SCRIPTURE_REF}}': escapeHtml(lesson.introCard.scripture.ref),
    '{{SCRIPTURE_REF_EN}}': escapeHtml(lesson.introCard.scripture.refEn),
    '{{METER}}': escapeHtml(lesson.introCard.meter),
    '{{OBJECTIVES_HTML}}': objectivesHtml,
    '{{STUDY_BODY_HTML}}': studyBodyHtml,
    '{{SCORE_SECTION_TITLE}}': escapeHtml(lesson.scoreRef.sectionTitle),
    '{{SCORE_SECTION_TITLE_EN}}': escapeHtml(lesson.scoreRef.sectionTitleEn),
    '{{PROOFING_STATUS}}': escapeHtml(score.proofingStatus),
    '{{PROOFING_STATUS_EN}}': escapeHtml(score.proofingStatusEn),
    '{{SCORE_TUNE_NAME}}': escapeHtml(score.tuneName),
    '{{SCORE_KEY}}': escapeHtml(score.keySignature),
    '{{SCORE_TIME}}': escapeHtml(score.timeSignature),
    '{{SCORE_FORM}}': escapeHtml(score.formStructure),
    '{{PROOFING_NOTE}}': escapeHtml(score.proofingNote),
    '{{SINGING_NOTES}}': escapeHtml(lesson.scoreRef.singingNotes),
    '{{SCORE_JSON}}': JSON.stringify(score),
    '{{FOUR_DIM_TITLE}}': escapeHtml(lesson.fourDimensions.sectionTitle),
    '{{FOUR_DIM_TITLE_EN}}': escapeHtml(lesson.fourDimensions.sectionTitleEn),
    '{{FOUR_DIM_CARDS_HTML}}': fourDimCardsHtml,
    '{{APP1_TITLE}}': escapeHtml(app1.title),
    '{{APP1_TITLE_EN}}': escapeHtml(app1.titleEn),
    '{{APP1_SUMMARY}}': formatRichText(app1.summary || ''),
    '{{APP1_ROWS_HTML}}': app1RowsHtml,
    '{{APP1_VERSION_EVOLUTION_HTML}}': app1VersionEvolutionHtml,
    '{{APP2_TITLE}}': escapeHtml(app2.title),
    '{{APP2_TITLE_EN}}': escapeHtml(app2.titleEn),
    '{{APP2_SUMMARY}}': formatRichText(app2.summary || ''),
    '{{APP2_SCENARIOS_HTML}}': app2ScenariosHtml,
    '{{APP3_TITLE}}': escapeHtml(app3.title),
    '{{APP3_TITLE_EN}}': escapeHtml(app3.titleEn),
    '{{APP3_SUMMARY}}': formatRichText(app3.summary || ''),
    '{{APP3_REVIEW_EXAMPLES_HTML}}': app3ReviewExamplesHtml,
    '{{APP3_TOOLS_HTML}}': renderAiToolsPanel('appendix-3'),
    '{{APP3_TRACKS_HTML}}': app3TracksHtml,
    '{{HW_SECTION_TITLE}}': escapeHtml(lesson.extensionsAndHomework.sectionTitle),
    '{{HW_SECTION_TITLE_EN}}': escapeHtml(lesson.extensionsAndHomework.sectionTitleEn),
    '{{EXTENSIONS_HTML}}': extensionsHtml,
    '{{HOMEWORK_HTML}}': homeworkHtml,
    '{{GLOSSARY_HTML}}': glossaryHtml,
  };

  let output = template;
  for (const [token, value] of Object.entries(replacements)) {
    output = output.split(token).join(value);
  }

  const forbidden = ['空白佔位', '不會假造'];
  for (const word of forbidden) {
    if (output.includes(word)) {
      throw new Error(`Forbidden disclaimer text detected: ${word}`);
    }
  }

  const targets = [
    { outPath: path.join(ROOT, 'lessons', `${slug}.html`), isDist: false },
    { outPath: path.join(ROOT, 'dist', 'lessons', `${slug}.html`), isDist: true },
  ];
  for (const t of targets) {
    const finalHtml = output.split('{{PRE_DEEP_CONTENT_HTML}}').join(buildPreDeepContentHtml(t.isDist));
    fs.mkdirSync(path.dirname(t.outPath), { recursive: true });
    fs.writeFileSync(t.outPath, finalHtml, 'utf8');
    console.log(`Built ${t.outPath} (study=${studyCharCount} chars)`);
  }
}

buildLesson(LESSON_ARG);
