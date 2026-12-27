import fs from 'node:fs';
import path from 'node:path';

const ROOT = process.cwd();
const rootIndexPath = path.join(ROOT, 'index.html');
const distIndexPath = path.join(ROOT, 'dist', 'index.html');
const indexHtml = fs.readFileSync(rootIndexPath, 'utf8');
const distIndexHtml = fs.readFileSync(distIndexPath, 'utf8');
const abcjsExists = fs.existsSync(path.join(ROOT, 'assets', 'abcjs-basic-min.js'));

const SHORT_TITLES = [
  '實用聖詩學導論', '經文如何變成詩', '格律與換曲', '曲調與適唱度',
  'AI 先審後用', '四維期中報告', '詩班領航會眾', '樂器託人聲',
  '詩班與樂團協同', '母語與倒字', '哀歌與真安慰', '展演與差遣',
];

const checks = {
  fileSizeKB: Math.round(Buffer.byteLength(indexHtml, 'utf8') / 1024),
  rootAndDistSynced: indexHtml === distIndexHtml,
  abcjsOfflineAssetPresent: abcjsExists,
  noExternalCssJsDeps: !/https?:\/\/[^\s"']+\.(css|js)/i.test(indexHtml),
  noForbiddenWords: !/(空白佔位|不會假造)/.test(indexHtml),
  hasShortCourseSidebar:
    indexHtml.includes('12 週課題') &&
    (indexHtml.match(/class="week-short-link/g) || []).length === 12 &&
    !indexHtml.includes('week-tree-children') &&
    SHORT_TITLES.every((t) => indexHtml.includes(t)) &&
    indexHtml.includes('href="#whatIsHeading"') &&
    indexHtml.includes('href="#howPracticalHeading"') &&
    indexHtml.includes('href="#how12WeeksHeading"'),
  hasPathMapSection: indexHtml.includes('id="path-map"'),
  hasStage4ChineseShowcaseLabel: indexHtml.includes('華人與展演'),
  hasHeroInstClass: indexHtml.includes('class="hero-inst"'),
  has12PathStops: (indexHtml.match(/class="path-stop"/g) || []).length === 12,
  noRoadmapCardWall:
    !indexHtml.includes('roadmap-week-card') &&
    !indexHtml.includes('stage-lane-grid') &&
    !indexHtml.includes('answer-card'),
  hasDeepened3Headings:
    indexHtml.includes('聖詩學是什麼') &&
    indexHtml.includes('如何實用') &&
    indexHtml.includes('12 課怎樣走'),
  hasHonestCompletionStatuses:
    indexHtml.includes('已依原譜轉錄旋律') &&
    indexHtml.includes('課文已成稿／譜待終校') &&
    indexHtml.includes('課文已成稿／僅參考音高') &&
    !indexHtml.includes('● 已完成'),
  hasOffsiteNetworkNotice: indexHtml.includes('離站外連，需連網'),
  hasAll12LessonLinks: Array.from({ length: 12 }, (_, i) =>
    indexHtml.includes(`./lessons/lesson-${String(i + 1).padStart(2, '0')}.html`)
  ).every(Boolean),
};

console.log(JSON.stringify(checks, null, 2));
const failed = Object.entries(checks).filter(([, v]) => typeof v === 'boolean' && !v);
if (failed.length > 0) {
  console.error('FAILED:', failed.map(([k]) => k).join(', '));
  process.exit(1);
}
console.log('VISUAL_PATH_LANDING_VERIFIED');
