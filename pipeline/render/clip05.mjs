// Render one clip of the Short #5 film page as JPEG frames: node render/clip05.mjs N OUTDIR [--scale 0.4] [--from 0] [--to END] [--every 1] [--frames 0,15,88]
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import { createServer } from 'node:http';
import { readFile, mkdir, writeFile } from 'node:fs/promises';
import { extname, join, resolve } from 'node:path';
const [n, outDir, ...rest] = process.argv.slice(2);
const opt = (k, d) => { const i = rest.indexOf(k); return i >= 0 ? rest[i + 1] : d; };
const scale = parseFloat(opt('--scale', '0.4')), every = parseInt(opt('--every', '1'));
const root = resolve(new URL('..', import.meta.url).pathname);
const types = { '.hdr': 'application/octet-stream', '.jpg': 'image/jpeg', '.ttf': 'font/ttf', '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const server = createServer(async (req, res) => {
  try { const p = join(root, decodeURIComponent(req.url.split('?')[0])); if (!p.startsWith(root)) throw 0;
    const b = await readFile(p); res.writeHead(200, { 'Content-Type': types[extname(p)] || 'application/octet-stream' }); res.end(b); }
  catch { res.writeHead(404); res.end(); }
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: Math.round(1080 * scale), height: Math.round(1920 * scale) } });
page.on('console', m => { const t = m.text(); if (!/THREE\.|GPU stall/.test(t)) console.log('[page]', t); });
page.on('pageerror', e => console.log('[page error]', e.message));
await page.goto(`http://127.0.0.1:${server.address().port}/web/short05.html?headless=1&scale=${scale}&n=${n}`);
await page.waitForFunction(() => window.READY === true, null, { timeout: 300000 });
const total = await page.evaluate(() => window.TOTAL_FRAMES);
const from = parseInt(opt('--from', '0')), to = Math.min(total, parseInt(opt('--to', String(total))));
await mkdir(outDir, { recursive: true });
const t0 = Date.now();
const list = opt('--frames', '') ? opt('--frames').split(',').map(Number) : null;
for (const f of list || Array.from({ length: Math.ceil((to - from) / every) }, (_, i) => from + i * every)) {
  const data = await page.evaluate((f) => window.captureFrame(f, true), f);
  await writeFile(join(outDir, `f_${String(f).padStart(4, '0')}.jpg`), Buffer.from(data.split(',')[1], 'base64'));
}
console.log(`clip ${n}: frames ${from}-${to - 1} of ${total} in ${((Date.now() - t0) / 1000).toFixed(0)}s`);
await browser.close(); server.close();
