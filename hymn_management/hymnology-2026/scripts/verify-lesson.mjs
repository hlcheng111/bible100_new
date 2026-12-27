import fs from 'node:fs';
import path from 'node:path';

const slug = process.argv[2] || 'lesson-01';
const weekNum = parseInt(slug.replace('lesson-', ''), 10);
const htmlPath = path.join(process.cwd(), 'lessons', `${slug}.html`);
const distHtmlPath = path.join(process.cwd(), 'dist', 'lessons', `${slug}.html`);
const html = fs.readFileSync(htmlPath, 'utf8');
const distHtml = fs.readFileSync(distHtmlPath, 'utf8');

const isVerifiedMelody = slug === 'lesson-04';
const expectedBadge =
  slug === 'lesson-01'
    ? '校對狀態：待核對詩本（暫採 4/4 齊整版旋律與傳統中譯）'
    : isVerifiedMelody
      ? '校對狀態：已核對主旋律音程（待終校）'
      : '校對狀態：尚未匯入完整譜檔，僅提供參考音高';

function checkAbcNoteLyricCounts(abcStr) {
  const rawLines = abcStr.split(/\r?\n/);
  const phraseCounts = [];
  for (let i = 0; i < rawLines.length; i++) {
    const line = rawLines[i].trim();
    if (!line || /^[A-Za-z]:/.test(line) || line.startsWith('%')) continue;
    const nextLine = (rawLines[i + 1] || '').trim();
    if (!nextLine.startsWith('w:')) return { ok: false, reason: `Missing w: for ${line}` };
    i++;
    const lyricTokens = nextLine.slice(2).trim().split(/\s+/).filter(Boolean);
    const bars = line.replace(/\|\]|\|\||\|:/g, '|').split('|').map((b) => b.trim()).filter(Boolean);
    let sungNotes = 0;
    for (const bar of bars) {
      for (const tok of bar.split(/\s+/)) {
        const m = tok.match(/^([\^_=]?[A-Ga-gz])/);
        if (m && m[1] !== 'z') sungNotes++;
      }
    }
    if (sungNotes !== lyricTokens.length) {
      return { ok: false, reason: `Phrase note/lyric mismatch (${sungNotes} vs ${lyricTokens.length}) on ${line}` };
    }
    phraseCounts.push(sungNotes);
  }
  return { ok: phraseCounts.length === 8, phraseCounts };
}

let lessonSpecificOk = true;
if (slug === 'lesson-01') {
  const efb = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'scores', 'ein-feste-burg.json'), 'utf8'));
  const m18 = efb.measures[17];
  const abcCheck = checkAbcNoteLyricCounts(efb.abc);
  lessonSpecificOk =
    efb.measures.length === 21 &&
    m18.lyrics.join('') === '匹敵—實' &&
    efb.abc.includes('G2 z') &&
    abcCheck.ok &&
    html.includes('待核對詩本') &&
    html.includes('實在令人驚懼戰慄') &&
    !html.includes('聖靈運行歌') &&
    html.includes('趙紫宸《清晨歌》') &&
    html.includes('看詩本原譜') &&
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
      html.includes('id="topbarAppBtn"') &&
      html.includes('id="appendix-lesson-plan"') &&
      html.includes('附錄四：教案') &&
      !html.includes('id="intro-card"') &&
      !html.includes('本週門') &&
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
