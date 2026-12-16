// Short #6 thumbnail stills: render film frames with a THUMBHOOK that can move the camera / lights after the shot runs.
// usage: node render/thumb6.mjs OUTDIR SCALE JOBS.json   JOBS = [{name, f, hook: "js body using a (hook args)"}]
import { createRequire } from 'node:module';
const { chromium } = createRequire('/home/user/roblox/pipeline/package.json')('playwright');
import { createServer } from 'node:http';
import { readFile, writeFile, mkdir } from 'node:fs/promises';
import { extname, join } from 'node:path';
const root = '/home/user/roblox/pipeline';
const [outDir, scale, jobsFile] = process.argv.slice(2);
const jobs = JSON.parse(await readFile(jobsFile, 'utf8'));
const types = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.glb': 'model/gltf-binary', '.png': 'image/png', '.json': 'application/json', '.jpg': 'image/jpeg', '.ttf': 'font/ttf', '.hdr': 'application/octet-stream' };
const server = createServer(async (req, res) => { try { const p = join(root, decodeURIComponent(req.url.split('?')[0])); res.writeHead(200, { 'Content-Type': types[extname(p)] || 'application/octet-stream' }); res.end(await readFile(p)); } catch { res.writeHead(404); res.end(); } });
await new Promise(r => server.listen(0, '127.0.0.1', r));
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const s = +scale; const pg = await b.newPage({ viewport: { width: Math.round(1080 * s), height: Math.round(1920 * s) } });
pg.on('pageerror', e => console.log('ERR', e.message)); pg.on('console', m => { const t = m.text(); if (t.startsWith('TH')) console.log(t); });
await pg.goto(`http://127.0.0.1:${server.address().port}/web/short06.html?headless=1&scale=${s}`);
await pg.waitForFunction(() => window.READY === true, null, { timeout: 240000 });
await mkdir(outDir, { recursive: true });
for (const w of [0, 1]) await pg.evaluate(f => window.captureFrame(f), w);
for (const j of jobs) {
  await pg.evaluate(src => { globalThis.THUMBHOOK = src ? new Function('a', src) : null; }, j.hook || '');
  const d = await pg.evaluate(f => window.captureFrame(f), j.f);
  await writeFile(`${outDir}/${j.name}.png`, Buffer.from(d.split(',')[1], 'base64')); console.log('ok', j.name);
}
await b.close(); server.close();
