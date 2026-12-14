// Render square channel-avatar designs from web/avatar/avatar.html to PNG.
// Usage: node render/avatar.mjs out/avatar design1,design2 [--size 1600]
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import { createServer } from 'node:http';
import { readFile, mkdir, writeFile } from 'node:fs/promises';
import { extname, join, resolve } from 'node:path';

const [outDir, list = 'lineup', ...rest] = process.argv.slice(2);
const opt = (k, d) => { const i = rest.indexOf(k); return i >= 0 ? rest[i + 1] : d; };
const size = parseInt(opt('--size', '1600'));
const root = resolve(new URL('..', import.meta.url).pathname);
const types = { '.hdr': 'application/octet-stream', '.jpg': 'image/jpeg', '.ttf': 'font/ttf', '.html': 'text/html', '.js': 'text/javascript', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const server = createServer(async (req, res) => {
  try { const p = join(root, decodeURIComponent(req.url.split('?')[0])); if (!p.startsWith(root)) throw 0;
    const b = await readFile(p); res.writeHead(200, { 'Content-Type': types[extname(p)] || 'application/octet-stream' }); res.end(b); }
  catch { res.writeHead(404); res.end(); }
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
await mkdir(outDir, { recursive: true });
for (const spec of list.split(',')) {
  const [d, extra = ''] = spec.split('?'); const tag = extra ? d + '_' + extra.replace(/[&=]/g, '-') : d;
  const page = await browser.newPage({ viewport: { width: size, height: size } });
  page.on('console', m => console.log(`[${d}]`, m.text()));
  page.on('pageerror', e => console.log(`[${d} error]`, e.message));
  await page.goto(`http://127.0.0.1:${server.address().port}/web/avatar/avatar.html?design=${d}&size=${size}${extra ? '&' + extra : ''}`);
  await page.waitForFunction(() => window.READY === true, null, { timeout: 180000 });
  const data = await page.evaluate(() => window.captureFrame());
  await writeFile(join(outDir, `${tag}.png`), Buffer.from(data.split(',')[1], 'base64'));
  console.log('wrote', tag); await page.close();
}
await browser.close(); server.close();
