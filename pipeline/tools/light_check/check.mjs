// Compares the light in a finished video with SensBlox, clip by clip.
// node tools/light_check/check.mjs video.mp4 --cuts 0,1.27,... --places light/bubble_boy_places.json [--json out.json] [--skip 65-71] [--at .6]
// --skip leaves out a band of the picture (percent of its height, for burned-in captions); --at = where in each clip to look (0-1)
import { createRequire } from 'node:module';
import { execFile } from 'node:child_process';
import { readFileSync, writeFileSync } from 'node:fs';
const { lightStats } = createRequire(import.meta.url)('./light.cjs');
const [file, ...rest] = process.argv.slice(2), opt = (k) => { const i = rest.indexOf(k); return i < 0 ? null : rest[i + 1]; };
if (!file || !opt('--cuts')) { console.log('usage: node tools/light_check/check.mjs video.mp4 --cuts 0,1.27,... [--places places.json]'); process.exit(1); }
const G = JSON.parse(readFileSync(new URL('../../light/sens_light_targets.json', import.meta.url))), cuts = opt('--cuts').split(',').map(Number), place = {};
if (opt('--places')) for (const [p, r] of Object.entries(JSON.parse(readFileSync(opt('--places'))))) for (const x of r.split(',')) { const [a, b = a] = x.split('-').map(Number); for (let i = a; i <= b; i++) place[i] = p; }
const W = 90, H = 160, [s0, s1] = (opt('--skip') ?? '0-0').split('-').map((v) => Math.round(v / 100 * H)), at = Number(opt('--at') ?? .6);
const cut = (o) => s1 > s0 ? Buffer.concat([o.subarray(0, s0 * W * 4), o.subarray(s1 * W * 4)]) : o;
const grab = (t) => new Promise((ok, no) => execFile('ffmpeg', ['-v', 'error', '-ss', t.toFixed(3), '-i', file, '-frames:v', '1', '-vf', `scale=${W}:${H}:flags=area`, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], { encoding: 'buffer', maxBuffer: 1e7 }, (e, o) => e ? no(e) : ok(lightStats(cut(o), W, H - (s1 - s0)))));
const out = [], q = cuts.slice(0, -1).map((c, i) => [i, c + at * (cuts[i + 1] - c)]);
await Promise.all([0, 1, 2, 3].map(async () => { for (let j; (j = q.shift());) out[j[0]] = { clip: j[0] + 1, place: place[j[0] + 1] ?? 'all', ...await grab(j[1]) }; }));
for (const s of out) { const g = G[s.place] ?? G.all; s.notes = [];
  if (s.white > g.white_max + 1) s.notes.push(`BLOWN OUT: ${s.white}% pure white (his: under ${g.white_max}%)`);
  if (s.p50 > g.p50[1] + 8) s.notes.push('TOO BRIGHT overall'); if (s.p50 < g.p50[0] - 8) s.notes.push('TOO DARK overall');
  if (s.p5 > g.p5[1] + 8) s.notes.push('FLAT: no dark shadows'); if (s.chroma > g.chroma[1] + 10) s.notes.push('COLOURS TOO STRONG'); }
console.log('clip place   dark middle bright white% colour  notes');
for (const s of out) console.log(`${String(s.clip).padStart(4)} ${s.place.padEnd(6)} ${[s.p5, s.p50, s.p95, s.white, s.chroma].map(v => v.toFixed(0).padStart(6)).join('')}  ${s.notes.join('; ')}`);
const med = (k) => { const a = out.map(s => s[k]).sort((x, y) => x - y); return a[a.length >> 1]; }, n = (w) => out.filter(s => s.notes.some(x => x.startsWith(w))).length;
console.log(`\nmiddle values, ours (SensBlox): dark ${med('p5')} (7.6), middle ${med('p50')} (33.2), bright ${med('p95')} (72.4), pure white ${med('white')}% (0.2%), colour strength ${med('chroma')} (15.5)`);
console.log(`of ${out.length} clips: ${n('BLOWN')} blown out, ${n('FLAT')} flat, ${n('COLOURS')} too colourful, ${n('TOO B')} too bright, ${n('TOO D')} too dark, ${out.filter(s => !s.notes.length).length} fine`);
if (opt('--json')) writeFileSync(opt('--json'), JSON.stringify(out, null, 1));
