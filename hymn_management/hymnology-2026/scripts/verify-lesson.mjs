import fs from 'node:fs';
import path from 'node:path';

const slug = process.argv[2] || 'lesson-01';
const weekNum = parseInt(slug.replace('lesson-', ''), 10);
const htmlPath = path.join(process.cwd(), 'lessons', `${slug}.html`);
const distHtmlPath = path.join(process.cwd(), 'dist', 'lessons', `${slug}.html`);
const html = fs.readFileSync(htmlPath, 'utf8');
const distHtml = fs.readFileSync(distHtmlPath, 'utf8');

const expectedBadge =
  slug === 'lesson-01'
    ? '校對狀態：已依原譜轉錄旋律'
    : slug === 'lesson-04'
      ? '校對狀態：已核對主旋律音程（待終校）'
      : '校對狀態：尚未匯入完整譜檔，僅提供參考音高';

function tokenBeats(tok) {
  const clean = tok.replace(/[()]/g, '');
  const parts = clean.match(/[\^_=]?[A-Ga-gz]\d*\.?\/?\d*/g) || [];
  let sum = 0;
  for (const p of parts) {
    const m = p.match(/^[\^_=]?[A-Ga-gz](\d*\.?\/?\d*)?/);
    const dur = (m && m[1]) || '';
    if (dur === '/' || dur === '/2') sum += 0.5;
    else if (dur === '2') sum += 2;
    else if (dur === '2.') sum += 3;
    else if (dur === '3') sum += 3;
    else if (dur === '4') sum += 4;
    else sum += 1;
  }
  return sum;
}

function checkAbcNoteLyricCounts(abcStr) {
  const rawLines = abcStr.split(/\r?\n/);
  const phraseSyllables = [];
  const barBeats = [];
  let carryBeats = 0;
  let pickupBeats = 0;
  let isFirstPhrase = true;

  for (let i = 0; i < rawLines.length; i++) {
    const line = rawLines[i].trim();
    if (!line || /^[A-Za-z]:/.test(line) || line.startsWith('%')) continue;
    const nextLine = (rawLines[i + 1] || '').trim();
    if (!nextLine.startsWith('w:')) return { ok: false, reason: `Missing w: for ${line}` };
    i++;

    const lyricTokens = nextLine.slice(2).trim().split(/\s+/).filter(Boolean);
    const endsWithBar = /(?:\||\|\]|\|\||\|:)\s*$/.test(line);
    const bars = line.replace(/\|\]|\|\||\|:/g, '|').split('|').map((b) => b.trim()).filter(Boolean);

    let sungNotes = 0;
    bars.forEach((bar, bIdx) => {
      let bSum = 0;
      for (const tok of bar.split(/\s+/)) {
        bSum += tokenBeats(tok);
        const clean = tok.replace(/[()]/g, '');
        const subNotes = clean.match(/[\^_=]?[A-Ga-gz]\d*\.?\/?\d*/g) || [];
        for (const sn of subNotes) {
          if (!sn.startsWith('z')) sungNotes++;
        }
      }
      if (isFirstPhrase && bIdx === 0) {
        pickupBeats = bSum;
      } else if (carryBeats > 0 && bIdx === 0) {
        barBeats.push(carryBeats + bSum);
        carryBeats = 0;
      } else if (!endsWithBar && bIdx === bars.length - 1) {
        carryBeats = bSum;
      } else if (i >= rawLines.length - 1 && bIdx === bars.length - 1) {
        barBeats.push(bSum + pickupBeats);
      } else {
        barBeats.push(bSum);
      }
    });
    isFirstPhrase = false;

    if (sungNotes !== lyricTokens.length) {
      return { ok: false, reason: `Note/lyric mismatch (${sungNotes} vs ${lyricTokens.length}) on ${line}` };
    }
    const charCount = lyricTokens.filter((t) => t !== '*').length;
    phraseSyllables.push(charCount);
  }
  const allBarsFour = barBeats.length > 0 && barBeats.every((b) => Math.abs(b - 4) < 0.001);
  return {
    ok: phraseSyllables.length === 9 && allBarsFour,
    phraseSyllables,
    allBarsFour,
  };
}

let lessonSpecificOk = true;
if (slug === 'lesson-01') {
  const efb = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'scores', 'ein-feste-burg.json'), 'utf8'));
  const abcCheck = checkAbcNoteLyricCounts(efb.abc);
  const expectedMeter = [8, 7, 8, 7, 6, 6, 6, 6, 7];
  const meterMatch = JSON.stringify(abcCheck.phraseSyllables) === JSON.stringify(expectedMeter);
  lessonSpecificOk =
    efb.measures.length === 24 &&
    abcCheck.ok &&
    meterMatch &&
    html.includes('8.7.8.7.6.6.6.6.7') &&
    !html.includes('8.7.8.7.6.6.6.7') &&
    html.includes('上主是我堅固保障') &&
    html.includes('莊嚴雄峻永堅強') &&
    html.includes('陰險絕世惡無雙') &&
    !html.includes('永屹立') &&
    html.includes('看第 2–4 節') &&
    html.includes('A₁ 起句') &&
    html.includes('A₂ 重複') &&
    html.includes('B 展開') &&
    !html.includes('上帝是我堅固保障') &&
    !html.includes('世上無可匹敵') &&
    !html.includes('實在令人驚懼戰慄') &&
    !html.includes('聖靈運行歌') &&
    html.includes('趙紫宸《清晨歌》') &&
    html.includes('四維深析：《堅固保障》') &&
    html.includes('Four-Dimensional Analysis: A Mighty Fortress') &&
    html.includes('一、教義維度：經文—教義對照與神學把關') &&
    html.includes('二、牧養維度：真安慰 vs. 廉價安慰與牧養處境') &&
    html.includes('三、格律維度：音節結構與中譯音韻校準') &&
    html.includes('四、音樂結構維度：巴爾形式與會眾適唱度') &&
    html.includes('./lesson-06.html') &&
    !html.includes('class="report-banner"') &&
    !html.includes('class="dim-weight-tag"') &&
    html.includes('看詩本原譜') &&
    html.includes('本課詩歌：') &&
    !html.includes('這首詩先唱：') &&
    html.includes('本課導言') &&
    html.includes('使用說明') &&
    html.includes('進階視唱提示') &&
    html.includes('href="#sec-1"') &&
    html.includes('href="#sec-3"') &&
    html.includes('href="#sec-4"') &&
    html.includes('href="#sec-5"') &&
    html.includes('href="#score-section">去唱譜 →</a>') &&
    html.includes('href="#four-dimensions">去深析 →</a>') &&
    html.includes('href="#appendix-ai-checklist">看 AI 審校清單 →</a>') &&
    html.includes('https://bible100.lovestoblog.com/hymn_management/practical_hymnology/disciplines/0-1-what-is-practical-hymnology.html') &&
    html.includes('https://bible100.lovestoblog.com/hymn_management/practical_hymnology/disciplines/0-2-learning-map-15-lenses.html') &&
    html.includes('https://bible100.lovestoblog.com/hymn_management/practical_hymnology/disciplines/F01-one-song-many-disciplines-workshop.html') &&
    html.indexOf('id="study-body"') < html.indexOf('id="takeaway-three"') &&
    html.indexOf('id="takeaway-three"') < html.indexOf('id="sing-first"') &&
    html.indexOf('id="sing-first"') < html.indexOf('id="score-section"') &&
    html.indexOf('id="score-section"') < html.indexOf('id="four-dimensions"') &&
    html.includes('../../hymn/image_hymn/5711c33d8362dc9e618b4583.png') &&
    html.includes('../../hymn/image_hymn/5711c33d8362dc9e618b4584.png') &&
    distHtml.includes('../../../hymn/image_hymn/5711c33d8362dc9e618b4583.png') &&
    distHtml.includes('../../../hymn/image_hymn/5711c33d8362dc9e618b4584.png') &&
    html.includes('© 1976 Paragon Associates，僅供本機教學試用。') &&
    html.includes('data-hymn-keyboard') &&
    html.includes('HymnKeyboard') &&
    html.includes('"useOfflineSynth":true') &&
    html.includes('"hideProgramSelect":true');
} else if (slug === 'lesson-10') {
  const qcg = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'scores', 'qing-chen-ge.json'), 'utf8'));
  const twoPlusThreeOk =
    qcg.measures.length === 16 &&
    qcg.measures.every((m, idx) => {
      const charCount = (m.lyrics || []).filter((c) => c && c !== '—').length;
      return idx % 2 === 0 ? charCount === 2 : charCount === 3;
    });
  lessonSpecificOk =
    twoPlusThreeOk &&
    !/(聖靈運行|七言|4\+3|創世記 1:2|約翰福音 3|約翰福音第 3 章|位格聖靈|雄雞高聲叫|催我拜上蒼|拜上蒼)/.test(html) &&
    html.includes('《清晨歌》') &&
    html.includes('雄壯像勇士') &&
    html.includes('美好像新郎') &&
    html.includes('天父有恩光') &&
    html.includes('樂平調') &&
    html.includes('第 425 首') &&
    html.includes('胡德愛') &&
    html.includes('范天祥') &&
    html.includes('5.5.5.5.D');
}

const isRound2 = html.includes('data-round2-layout="1"');

const checks = {
  slug,
  fileSizeKB: Math.round(Buffer.byteLength(html, 'utf8') / 1024),
  rootAndDistSynced: html.replace(/\.\.\/\.\.\/\.\.\/hymn\//g, '../../hymn/') === distHtml.replace(/\.\.\/\.\.\/\.\.\/hymn\//g, '../../hymn/'),
  noExternalHttpDeps: !/https?:\/\/[^\s"']+\.(css|js)/i.test(html),
  noForbiddenWords: !/(空白佔位|不會假造)/.test(html),
  lessonSpecificClean: lessonSpecificOk,
  hasTwoLevelCourseSidebar:
    html.includes('--sidebar-width: 260px') &&
    html.includes('12 週課題') &&
    (html.match(/<li data-week="\d+"/g) || []).length === 12 &&
    (html.match(/class="week-short-link/g) || []).length === 12 &&
    html.includes(`data-week="${weekNum}" class="is-active-week"`) &&
    (html.match(/class="week-short-link is-active"/g) || []).length === 1 &&
    (html.match(/class="sidebar-subnav is-lesson-subnav"/g) || []).length === 1 &&
    !html.includes('week-tree-children'),
  hasLayoutNavigation: isRound2
    ? html.includes('class="topbar-jump-row"') &&
      html.includes('href="#study-body">課文</a>') &&
      html.includes('href="#sing-first">詩歌</a>') &&
      html.includes('id="topbarAppBtn"') &&
      html.includes('id="appendix-lesson-plan"') &&
      html.includes('附錄四：教案') &&
      !html.includes('id="intro-card"') &&
      !html.includes('本週門') &&
      !html.includes('class="linked-courses"') &&
      !html.includes('class="mobile-bottom-bar"') &&
      html.includes('setUpAudio') &&
      html.includes('看簡譜（1 = C）')
    : html.includes('class="lesson-jump-bar"') &&
      html.includes('href="#sing-first"') &&
      html.includes('href="#intro-card"') &&
      html.includes('href="#score-section"') &&
      html.includes('href="#study-body"') &&
      html.includes('href="#extensions-homework"') &&
      html.includes('href="#lesson-wrapup"') &&
      html.includes('href="#glossary"') &&
      html.includes('class="mobile-shortcut-btn primary">先唱</a>') &&
      html.includes('href="#score-section" class="mobile-shortcut-btn">唱譜</a>') &&
      html.includes('href="#extensions-homework" class="mobile-shortcut-btn">實踐</a>'),
  noSlicedJianpuCards: !html.includes('class="jp-measure"'),
  hasContinuousPhraseRows:
    html.includes('class="phrase-row"') &&
    html.includes('jp-cell') &&
    html.includes('parseAbcToPhraseRows'),
  hasTrueTranspose:
    html.includes('visualTranspose: state.transpose') &&
    html.includes('midiTranspose: state.transpose'),
  hasExpectedProofingBadge: html.includes(expectedBadge),
  hasSamePageGlossary:
    html.includes('id="glossary"') &&
    /id="glossary-[a-z0-9-]+"/.test(html),
  hasFootnotes: html.includes('id="fn-1"') && html.includes('id="fnref-1"'),
  hasPrintStyles: html.includes('@media print'),
};

const failed = Object.entries(checks).filter(([, v]) => typeof v === 'boolean' && !v);
if (failed.length > 0) {
  console.error(JSON.stringify(checks, null, 2));
  console.error('FAILED CHECKS:', failed.map(([k]) => k).join(', '));
  process.exit(1);
}
console.log(`VERIFIED ${slug} (${checks.fileSizeKB} KB)`);
