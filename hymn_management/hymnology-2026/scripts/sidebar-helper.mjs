import fs from 'node:fs';
import path from 'node:path';

export function escapeHtml(str) {
  return String(str ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

const WEEK_SHORT_META = {
  1: { title: '實用聖詩學導論', hymn: '《堅固保障》' },
  2: { title: '經文如何變成詩', hymn: '《太初父神生聖子》' },
  3: { title: '格律與換曲', hymn: '《千古保障》' },
  4: { title: '曲調與適唱度', hymn: '《聖哉三一》' },
  5: { title: 'AI 先審後用', hymn: '《耶穌恩友》' },
  6: { title: '四維期中報告', hymn: '《奇異恩典》' },
  7: { title: '詩班領航會眾', hymn: '《讚美上主》' },
  8: { title: '樂器託人聲', hymn: '《萬福源頭》' },
  9: { title: '詩班與樂團協同', hymn: '《你真偉大》' },
  10: { title: '母語與倒字', hymn: '《清晨歌》' },
  11: { title: '哀歌與真安慰', hymn: '《我心靈得安寧》' },
  12: { title: '展演與差遣', hymn: '《三一頌》' },
};

const STAGE_GROUPS = [
  { id: 'stage-1', label: '先懂信仰', weeks: [1, 2, 3] },
  { id: 'stage-2', label: '拆開詞曲', weeks: [4, 5, 6] },
  { id: 'stage-3', label: '用在現場', weeks: [7, 8, 9] },
  { id: 'stage-4', label: '華人與展演', weeks: [10, 11, 12] },
];

export function renderGlobalSidebar({ rootDir, activeSlug, isOverview = false, useRound2Layout = false }) {
  const syllabus = JSON.parse(
    fs.readFileSync(path.join(rootDir, 'content', 'syllabus.json'), 'utf8')
  );

  const overviewHref = isOverview ? './index.html' : '../index.html';
  const lessonPrefix = isOverview ? './lessons/' : './';
  const rootPrefix = isOverview ? './' : '../';
  const weekMap = new Map(syllabus.weeks.map((w) => [w.week, w]));

  const overviewSubnavHtml = isOverview
    ? `
      <div class="sidebar-subnav" aria-label="總覽段落">
        <a href="#whatIsHeading">聖詩學是什麼</a>
        <a href="#howPracticalHeading">如何實用</a>
        <a href="#how12WeeksHeading">12 課怎樣走</a>
      </div>`
    : '';

  const groupsHtml = STAGE_GROUPS.map((grp) => {
    const itemsHtml = grp.weeks
      .map((weekNum) => {
        const w = weekMap.get(weekNum);
        if (!w) return '';
        const slug = `lesson-${String(w.week).padStart(2, '0')}`;
        const isActive = !isOverview && slug === activeSlug;
        const wNum = `W${String(w.week).padStart(2, '0')}`;
        const meta = WEEK_SHORT_META[w.week] || { title: w.title, hymn: w.coreHymn };
        const href = `${lessonPrefix}${slug}.html`;

        const activeSubnavHtml = isActive
          ? useRound2Layout
            ? `
            <div class="sidebar-subnav is-lesson-subnav" aria-label="本課段落">
              <a href="#study-body">課文</a>
              <a href="#sing-first">詩歌</a>
              <a href="#score-section">唱譜</a>
              <a href="#four-dimensions">深析</a>
              <a href="#appendix-comparison">附錄</a>
              <a href="#extensions-homework">實踐</a>
              <a href="#lesson-wrapup">回訪</a>
              <a href="#glossary">詞彙</a>
            </div>`
            : `
            <div class="sidebar-subnav is-lesson-subnav" aria-label="本課段落">
              <a href="#sing-first">先唱</a>
              <a href="#intro-card">本週門</a>
              <a href="#score-section">唱譜</a>
              <a href="#study-body">正文</a>
              <a href="#extensions-homework">實踐</a>
              <a href="#lesson-wrapup">回訪</a>
            </div>`
          : '';

        return `
          <li data-week="${w.week}" class="${isActive ? 'is-active-week' : ''}">
            <a class="week-short-link${isActive ? ' is-active' : ''}" href="${href}">
              <span class="week-code">${wNum}</span>
              <span class="week-short-text">
                <span class="week-short-title">${escapeHtml(meta.title)}</span>
                <span class="week-short-hymn">${escapeHtml(meta.hymn)}</span>
              </span>
            </a>
            ${activeSubnavHtml}
          </li>`;
      })
      .join('');

    return `
      <div class="sidebar-stage-group">
        <div class="sidebar-stage-title">${escapeHtml(grp.label)}</div>
        <ul class="sidebar-week-list">
          ${itemsHtml}
        </ul>
      </div>`;
  }).join('');

  return `
  <aside id="globalSidebar" class="global-sidebar" aria-label="課程導覽">
    <div class="sidebar-brand">
      <a class="sidebar-brand-title" href="${overviewHref}">《實用聖詩學》2026</a>
      <button type="button" id="sidebarCollapseBtn" class="sidebar-collapse-btn" title="收合側欄">◀ 收合</button>
    </div>
    <div class="sidebar-scroll">
      <a class="sidebar-overview-btn${isOverview ? ' is-active' : ''}" href="${overviewHref}">
        <span>課程總覽</span>
        <span>⌂</span>
      </a>
      ${overviewSubnavHtml}
      <div class="sidebar-section-label">12 週課題</div>
      ${groupsHtml}
      <div class="sidebar-section-label">共用附頁</div>
      <div class="sidebar-shared-appendices">
        <a class="shared-appendix-link" href="${rootPrefix}appendix-yi.html">
          <span>這堂聚會怎樣選詩、怎樣陪人唱</span>
          <small>附錄乙</small>
        </a>
        <a class="shared-appendix-link" href="${rootPrefix}appendix-wu.html">
          <span>三種詩歌各做什麼，沒有樂團也能唱穩</span>
          <small>附錄戊</small>
        </a>
        <a class="shared-appendix-link" href="${rootPrefix}appendix-ji.html">
          <span>AI 可以幫忙起草，信仰告白要人負責</span>
          <small>附錄己</small>
        </a>
      </div>
    </div>
  </aside>`;
}
