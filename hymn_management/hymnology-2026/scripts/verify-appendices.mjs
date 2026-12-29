import fs from 'node:fs';
import path from 'node:path';

const ROOT = process.cwd();
const files = ['appendix-yi.html', 'appendix-wu.html', 'appendix-ji.html'];

let allOk = true;

for (const file of files) {
  const fullPath = path.join(ROOT, file);
  const distPath = path.join(ROOT, 'dist', file);
  const html = fs.readFileSync(fullPath, 'utf8');
  const distHtml = fs.existsSync(distPath) ? fs.readFileSync(distPath, 'utf8') : '';

  const hrefMatches = [...html.matchAll(/href="([^"]+)"/g)].map((m) => m[1]);
  const brokenLinks = [];
  for (const href of hrefMatches) {
    if (href.startsWith('http') || href.startsWith('#')) continue;
    const [relFile, hash] = href.split('#');
    const targetPath = path.resolve(ROOT, relFile);
    if (!fs.existsSync(targetPath)) {
      brokenLinks.push(`Missing file: ${href}`);
      continue;
    }
    if (hash) {
      const targetHtml = fs.readFileSync(targetPath, 'utf8');
      const idRe = new RegExp(`id=["']${hash.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}["']`);
      if (!idRe.test(targetHtml)) {
        brokenLinks.push(`Missing anchor #${hash} in ${relFile}`);
      }
    }
  }

  const checks = {
    file,
    fileSizeKB: Math.round(Buffer.byteLength(html, 'utf8') / 1024),
    rootAndDistSynced: html === distHtml,
    hasViewport: html.includes('name="viewport"'),
    hasResponsiveTableCss: html.includes('@media (max-width: 760px)') && html.includes('attr(data-label)'),
    hasDraftBadge: html.includes('初稿，待確認'),
    hasManifestoQuestion: html.includes('這首詩如何讓真實的會眾，在真實的空間與時代裡，誠實地向神回應並彼此建造？'),
    hasNoTodoOrPlaceholder: !/(TODO|待填|空白佔位)/.test(html),
    hasNoEngineeringLeak: !/(appendix-[a-z]+\.json|build-appendices\.mjs|JSON)/i.test(html),
    hasEnGlosses: (html.match(/class="en-inline"/g) || []).length >= 6,
    hasOverviewLink: html.includes('href="./index.html"'),
    hasPeerLinks: files.every((peer) => html.includes(`href="./${peer}"`)),
    noBrokenLinks: brokenLinks.length === 0,
    brokenLinks,
  };

  console.log(JSON.stringify(checks, null, 2));
  const failed = Object.entries(checks).filter(([, v]) => typeof v === 'boolean' && !v);
  if (failed.length > 0) allOk = false;
}

const indexHtml = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
const overviewChecks = {
  indexHasThreeAppendices: files.every((f) => indexHtml.includes(`./${f}`)),
  indexHasPlainSectionTitle: indexHtml.includes('有需要再打開：三份全課共用附頁'),
};
console.log(JSON.stringify(overviewChecks, null, 2));
if (!overviewChecks.indexHasThreeAppendices || !overviewChecks.indexHasPlainSectionTitle) allOk = false;

if (!allOk) {
  console.error('APPENDICES_VERIFY_FAILED');
  process.exit(1);
}
console.log('ALL_APPENDICES_VERIFIED');
