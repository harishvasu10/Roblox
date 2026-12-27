// Measures the camera in a rendered video and compares every shot with SensBlox (293 shots of 7 top Shorts).
// Usage: node tools/camera_check/check.mjs video.mp4 [--cuts 0,2.4,5.1] [--json out.json] [--from s] [--to s] [--ref n0vix]
//        [--plan <slug>_camera_frames.json]  takes the cuts and the emotion of every take from the checked plan (output of plan.mjs) and
//                 flags a camera that is much faster or slower than SensBlox is for that feeling. Give --from the take's start for a part.
//   --ref n0vix  compare with N0vix, The Last Kid Left in Simon Says (131 shots) instead of SensBlox
//   --cuts  the real cut times in seconds, when you know them (better than letting it guess; fast whips can look like cuts)
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import { readFileSync, writeFileSync } from 'node:fs';
const track = createRequire(import.meta.url)('./track.cjs');
const [file, ...rest] = process.argv.slice(2), opt = (k, d) => { const i = rest.indexOf(k); return i < 0 ? d : rest[i + 1]; };
if (!file) { console.log('usage: node tools/camera_check/check.mjs video.mp4 [--cuts 0,2.4,5.1]'); process.exit(1); }

// SensBlox, measured 2026-12-22. speed = combined zoom + slide + tilt in % of the frame per second.
const SENS = { len: { p5: 0.6, p25: 1.7, p50: 2.5, p75: 3.9, p95: 7.9 }, speed: { p5: 4.2, p10: 6.6, p25: 12.1, p50: 20.1, p75: 30.8, p90: 44.4 }, mix: { push: 56, slide: 23, pull: 9, tilt: 8, still: 4 } };
// N0vix, measured 2026-12-26 on all 131 shots (camera_lab/n0vix_shots.csv). speed = slide and tilt only, so 'speed' here is compared without zoom.
const N0VIX = { len: { p5: 0.7, p25: 1.0, p50: 1.3, p75: 1.5, p95: 2.2 }, speed: { p5: 5, p25: 8, p50: 13, p75: 22, p95: 60 } };
const useN = opt('--ref', 'sens') === 'n0vix', WHO = useN ? 'N0vix' : 'SensBlox';
export const REF = useN ? N0VIX : SENS;

const FPS = 15, W = 120, from = +opt('--from', 0), to = opt('--to', null);
const [vw, vh] = execFileSync('ffprobe', ['-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', file]).toString().trim().split(',').map(Number);
const H = Math.round(W * vh / vw / 4) * 4, N = W * H;
const raw = execFileSync('ffmpeg', ['-v', 'error', '-ss', String(from), ...(to ? ['-to', String(to)] : []), '-i', file, '-vf', `fps=${FPS},scale=${W}:${H}:flags=area,format=gray`, '-f', 'rawvideo', '-'], { maxBuffer: 2 ** 31 - 1 });
const n = Math.floor(raw.length / N), T = [];
for (let i = 1; i < n; i++) T.push(track(raw.subarray((i - 1) * N, i * N), raw.subarray(i * N, (i + 1) * N), W, H));

const takes = opt('--plan', null) ? JSON.parse(readFileSync(opt('--plan'))) : null;
const EMO = takes ? JSON.parse(readFileSync(new URL('../../camera/sens_emotions.json', import.meta.url))).emotions : null;
let cuts = (takes ? takes.map(t => t.startFrame / 30) : opt('--cuts', null)?.split(',').map(parseFloat))?.map(s => Math.round((s - from) * FPS)).filter(c => c > 0 && c < T.length);
if (!cuts) { cuts = []; for (let i = 1; i < T.length - 1; i++) { const [a, b, c] = [T[i - 1], T[i], T[i + 1]];
  if (b.q < .3 && b.d > 18 && b.d > 1.45 * Math.max(Math.min(a.d, c.d), 4) && b.d > 1.2 * Math.max(a.d, c.d) && i - (cuts.at(-1) ?? 0) >= FPS * .3) cuts.push(i); } }
cuts = [0, ...cuts, T.length];

const mean = (L, k) => L.length ? L.reduce((s, t) => s + t[k], 0) / L.length * FPS * (k === 'r' ? 1 : 100) : 0;
const shots = cuts.slice(0, -1).map((c, i) => {
  // the step right at a cut compares two different shots, so it is left out on both sides
  const L = T.slice(c + (i ? 1 : 0), Math.max(c + 1, cuts[i + 1] - (i < cuts.length - 2 ? 1 : 0))), ok = L.filter(t => t.q >= .35 && t.z != null), th = Math.max(1, Math.floor(ok.length / 3));
  const v = (A) => ({ zoom: mean(A, 'z'), slide: mean(A, 'x'), tilt: mean(A, 'y'), roll: mean(A, 'r') }), a = v(ok), sp = (o) => Math.hypot(useN ? 0 : o.zoom, o.slide, o.tilt);
  const parts = { push: a.zoom, pull: -a.zoom, slide: Math.abs(a.slide), tilt: Math.abs(a.tilt) }, top = Object.entries(parts).sort((x, y) => y[1] - x[1])[0];
  const tail = ok.slice(-Math.max(2, Math.round(FPS * .2))), len = (cuts[i + 1] - c) / FPS, seen = ok.length / Math.max(1, L.length), first = sp(v(ok.slice(0, th))), last = sp(v(ok.slice(-th)));
  const s = { n: i + 1, start: from + c / FPS, len, kind: seen < .4 ? '?' : top[1] < 4 ? 'still' : top[0], ...a, speed: sp(a), first, last, tail: sp(v(tail)), seen, notes: [] };
  if (seen < .4) s.notes.push('too fast or busy to measure, check by eye');
  else {
    if (len >= .8 && s.speed < REF.speed.p5 && Math.abs(a.zoom) < 4 && Math.abs(a.roll) < 4) s.notes.push(`FROZEN: slower than 95% of ${WHO} shots, use a drift or a push`);
    else if (len >= .8 && s.tail < 1.5 && Math.abs(v(tail).roll) < 1.5) s.notes.push('DEAD STOP: the camera has stopped before the cut, end on a slow drift');
  }
  if (takes) {
    const t = takes.findLast(t => t.startFrame / 30 <= s.start + .5 / FPS), e = EMO[t?.emotion]; s.emotion = t?.emotion;
    if (e?.speed && seen >= .4 && len >= .6) {
      // a fast start that settles is SensBlox's signature, and push_ramp is meant to end fast: neither is too fast
      if (t.move !== 'push_ramp' && Math.min(s.speed, s.last) > e.speed[1] * 1.5) s.notes.push(`TOO FAST for ${t.emotion}: SensBlox ${e.speed[0]} to ${e.speed[1]}%/s`);
      else if (s.speed < e.speed[0] / 1.5) s.notes.push(`TOO SLOW for ${t.emotion}: SensBlox ${e.speed[0]} to ${e.speed[1]}%/s`);
    }
  }
  if (len > REF.len.p95) s.notes.push(`LONG: over ${REF.len.p95} s`);
  return s; });
shots.forEach((s, i) => { const L = shots.slice(Math.max(0, i - 3), i + 1); if (L.length === 4 && L.every(x => x.kind === s.kind && x.seen >= .4) && Math.max(...L.map(x => x.speed)) < 1.35 * Math.min(...L.map(x => x.speed))) s.notes.push(`SAME AGAIN: 4 ${s.kind} shots in a row at nearly the same speed`); });

const f = (v, w = 5) => String(Math.round(v)).padStart(w);
console.log(' shot  start   len  kind    zoom slide  tilt  roll  speed first>last  notes');
for (const s of shots) console.log(`${f(s.n)} ${s.start.toFixed(1).padStart(6)} ${s.len.toFixed(1).padStart(5)}  ${s.emotion ? s.emotion.padEnd(14) : ''}${s.kind.padEnd(6)}${f(s.zoom)} ${f(s.slide)} ${f(s.tilt)} ${f(s.roll)}  ${f(s.speed)} ${f(s.first)}>${String(Math.round(s.last)).padEnd(4)}  ${s.notes.join('; ')}`);
const med = (A) => { A = [...A].sort((a, b) => a - b); return A[(A.length - 1) >> 1]; }, good = shots.filter(s => s.seen >= .4), share = (k) => Math.round(100 * good.filter(s => s.kind === k).length / Math.max(1, good.length));
console.log(`\nshot length   ours ${med(shots.map(s => s.len)).toFixed(1)} s     ${WHO} ${REF.len.p50} s (half of shots ${REF.len.p25} to ${REF.len.p75})`);
if (good.length) console.log(`camera speed  ours ${med(good.map(s => s.speed)).toFixed(0)}%/s    ${WHO} ${REF.speed.p50}%/s (half of shots ${REF.speed.p25} to ${REF.speed.p75})`);
if (REF.mix) console.log('mix           ' + Object.keys(REF.mix).map(k => `${k} ${share(k)}% (SensBlox ${REF.mix[k]}%)`).join(', '));
const flagged = shots.filter(s => s.notes.some(x => /^[A-Z]{2}/.test(x)));
console.log(flagged.length ? `\n${flagged.length} of ${shots.length} shots need a look: ${flagged.map(s => s.n).join(', ')}` : `\nAll ${shots.length} shots pass.`);
if (opt('--json', null)) writeFileSync(opt('--json'), JSON.stringify({ file, shots, ref: REF }, null, 1));
