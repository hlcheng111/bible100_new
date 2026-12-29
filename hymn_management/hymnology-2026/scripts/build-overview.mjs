import fs from 'node:fs';
import path from 'node:path';
import { escapeHtml, renderGlobalSidebar } from './sidebar-helper.mjs';

const ROOT = process.cwd();

const STAGE_DOT_COLORS = {
  'stage-1': '#c9892d',
  'stage-2': '#2f7d4f',
  'stage-3': '#2a6f97',
  'stage-4': '#b85c38',
};

const PORTAL_GROUPS = [
  {
    groupTitle: '一、Bible100 既有學科與核心聖詩典藏（學科講義與核心詩庫）',
    items: [
      { title: '0.1 甚麼是實用聖詩學', purpose: '學科定義與學習定位講義', url: 'https://bible100.lovestoblog.com/hymn_management/practical_hymnology/disciplines/0-1-what-is-practical-hymnology.html' },
      { title: '0.2 一歌多學：學習地圖與十五稜鏡', purpose: '多維度分析視角總覽', url: 'https://bible100.lovestoblog.com/hymn_management/practical_hymnology/disciplines/0-2-learning-map-15-lenses.html' },
      { title: 'F01 一詩多學工作坊', purpose: '工作坊實作範例與檢核', url: 'https://bible100.lovestoblog.com/hymn_management/practical_hymnology/disciplines/F01-one-song-many-disciplines-workshop.html' },
      { title: 'Bible100 樂以載道總地圖 & 二十六首核心聖詩', purpose: '站內既有詩庫與總目錄入口', url: 'https://bible100.lovestoblog.com/hymn_management/practical_hymnology/landing.html' },
    ],
  },
  {
    groupTitle: '二、國際學術索引與聖詩學期刊（史料考據與研究）',
    items: [
      { title: 'Hymnary.org — DNAH 歷史詩集資料庫', purpose: '查譜、北美詩集版本與歷史文本考據', url: 'https://hymnary.org/dnah' },
      { title: 'The Hymn Society — Journal of Congregational Song', purpose: '國際聖詩學會期刊與會眾歌唱研究', url: 'https://thehymnsociety.org/' },
    ],
  },
  {
    groupTitle: '三、華人聖詩脈絡與教材參考（中文譯詞、曲調與選詩）',
    items: [
      { title: '香港聖詩會（Hong Kong Hymn Society）聖詩學專欄', purpose: '華人聖詩學研究文章與詩歌史料', url: 'https://www.hkhymnsoc.org/category/hymnology/' },
      { title: '香港浸信會神學院《實用聖詩學（二）：詞曲賞析選擇編排》', purpose: '華人教會崇拜選詩與編排教材脈絡', url: 'https://www.hkbts.edu.hk/waec/%E5%AF%A6%E7%94%A8%E8%81%96%E8%A9%A9%E5%AD%B8%E4%BA%8C%E8%A9%9E%E6%9B%B2%E8%B3%9E%E6%9E%90%E9%81%B8%E6%93%87%E7%B7%A8%E6%8E%92/' },
      { title: '林皙陽《認識聖詩》（書目參考）', purpose: '曲調命名規則、格律與詩本索引概念（實體書目參考，無外連）', url: null },
    ],
  },
  {
    groupTitle: '四、分部練唱與實務對照工具',
    items: [
      { title: '學聖詩（xueshengshi.com）', purpose: '四部／分部練唱與詩歌實務對照', url: 'https://www.xueshengshi.com/' },
      { title: 'Bible100 二十六首核心聖詩典藏', purpose: '核心聖詩練習與背景對照', url: 'https://bible100.lovestoblog.com/hymn_management/practical_hymnology/core_hymns.html' },
    ],
  },
];

function buildOverview() {
  const syllabus = JSON.parse(
    fs.readFileSync(path.join(ROOT, 'content', 'syllabus.json'), 'utf8')
  );
  const template = fs.readFileSync(
    path.join(ROOT, 'templates', 'overview.html'),
    'utf8'
  );
  const tokensCss = fs.readFileSync(
    path.join(ROOT, 'assets', 'tokens.css'),
    'utf8'
  );
  const overviewCss = fs.readFileSync(
    path.join(ROOT, 'assets', 'overview.css'),
    'utf8'
  );
  const shellJs = fs.readFileSync(
    path.join(ROOT, 'assets', 'shell.js'),
    'utf8'
  );

  const globalSidebarHtml = renderGlobalSidebar({
    rootDir: ROOT,
    activeSlug: 'overview',
    isOverview: true,
  });

  const stagesProseHtml = syllabus.stages
    .map((stage, sIdx) => {
      const stageWeeks = syllabus.weeks.filter((w) => w.stageId === stage.id);
      const dotColor = STAGE_DOT_COLORS[stage.id] || '#c9892d';
      const itemsHtml = stageWeeks
        .map((w) => {
          const slug = `lesson-${String(w.week).padStart(2, '0')}`;
          const href = w.href || `./lessons/${slug}.html`;
          const isVerified = w.week === 1 || w.week === 2 || w.week === 4;
          return `
          <li class="week-prose-item" style="border-left-color:${dotColor};">
            <div class="week-prose-top">
              <a class="week-prose-title" href="${escapeHtml(href)}">第 ${w.week} 週｜${escapeHtml(w.title)} <small class="en-inline">${escapeHtml(w.titleEn)}</small></a>
              <span class="week-prose-status${isVerified ? ' is-verified' : ''}">${escapeHtml(w.status)}</span>
            </div>
            <div class="week-prose-hymn">定錨詩：${escapeHtml(w.coreHymn)}</div>
            <p class="week-prose-takeaway">${escapeHtml(w.takeaway || '')}</p>
          </li>`;
        })
        .join('\n');

      return `
      <section id="${escapeHtml(stage.id)}" class="stage-prose-sec">
        <div class="stage-prose-head">
          <span class="stage-dot" style="background:${dotColor};">${sIdx + 1}</span>
          <h3>${escapeHtml(stage.label)} <small class="en-inline">${escapeHtml(stage.labelEn)}</small></h3>
        </div>
        <p class="stage-prose-summary">${escapeHtml(stage.summary)}</p>
        <ul class="week-prose-list">
          ${itemsHtml}
        </ul>
      </section>`;
    })
    .join('\n');

  const assessSegmentsHtml = syllabus.assessments
    .map(
      (a) =>
        `<div class="assess-segment" style="width:${a.weight}%;background:${escapeHtml(a.color)};">${a.weight}%</div>`
    )
    .join('\n        ');

  const assessListHtml = syllabus.assessments
    .map(
      (a) =>
        `<li><strong>${a.weight}%｜${escapeHtml(a.title)}</strong><small class="en-inline">${escapeHtml(a.titleEn)}</small>：${escapeHtml(a.description)}</li>`
    )
    .join('\n        ');

  const portalListsHtml = PORTAL_GROUPS.map((grp) => {
    const lis = grp.items
      .map((item) => {
        if (!item.url) {
          return `<li><strong>${escapeHtml(item.title)}</strong> — ${escapeHtml(item.purpose)}</li>`;
        }
        return `<li><a href="${escapeHtml(item.url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(item.title)}</a><span class="ext-badge-inline">（離站外連，需連網 ↗）</span> — ${escapeHtml(item.purpose)}</li>`;
      })
      .join('\n');

    return `
      <div class="portal-group">
        <h3 class="portal-group-title">${escapeHtml(grp.groupTitle)}</h3>
        <ul class="portal-link-list">${lis}</ul>
      </div>`;
  }).join('\n');

  const replacements = {
    '{{INLINE_TOKENS_CSS}}': tokensCss,
    '{{INLINE_OVERVIEW_CSS}}': overviewCss,
    '{{INLINE_SHELL_JS}}': shellJs,
    '{{GLOBAL_SIDEBAR_HTML}}': globalSidebarHtml,
    '{{COURSE_TITLE}}': escapeHtml(syllabus.courseTitle),
    '{{INSTITUTION}}': escapeHtml(syllabus.institution),
    '{{STAGES_PROSE_HTML}}': stagesProseHtml,
    '{{ASSESS_SEGMENTS_HTML}}': assessSegmentsHtml,
    '{{ASSESS_LIST_HTML}}': assessListHtml,
    '{{PORTAL_LISTS_HTML}}': portalListsHtml,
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

  const outPaths = [
    path.join(ROOT, 'index.html'),
    path.join(ROOT, 'dist', 'index.html'),
  ];
  for (const outPath of outPaths) {
    fs.mkdirSync(path.dirname(outPath), { recursive: true });
    fs.writeFileSync(outPath, output, 'utf8');
    console.log(`Built ${outPath}`);
  }
}

buildOverview();
