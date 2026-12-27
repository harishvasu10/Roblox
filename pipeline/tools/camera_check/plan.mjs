// Checks a camera plan and turns it into frame numbers the animation code can use.
// Usage: node tools/camera_check/plan.mjs <slug>_camera.json [--clips <slug>_clips.json] [--out <slug>_camera_frames.json] [--moves n0vix]
//   --moves n0vix  plan with the N0vix catalogue (pipeline/camera/n0vix_moves.json) instead of the SensBlox one; also checks its pace
// Plan = list of takes: { "clips": [2, 3], "emotion": "wonder", "move": "tilt_up_to", "A": "town square", "B": "giant TV", "why": "..." }
//   emotion = what the viewer should feel on these words (names in pipeline/camera/sens_emotions.json). SensBlox plans only.
//             A move that SensBlox does not use for that feeling is flagged; keep it only with a reason in "emotionWhy".
//   clips = first and last clip the camera move covers (from the clip-timer's file); or give "start" and "end" in seconds.
//   optional: mirror, sizeMul, part ("short" or [from, to]), whipOut / whipIn ("left" "right" "up" "down")
import { readFileSync, writeFileSync } from 'node:fs';
const [file, ...rest] = process.argv.slice(2), opt = (k) => { const i = rest.indexOf(k); return i < 0 ? null : rest[i + 1]; };
if (!file) { console.log('usage: node tools/camera_check/plan.mjs plan.json [--clips clips.json] [--out frames.json]'); process.exit(1); }
const style = opt('--moves') ?? 'sens', N0VIX = style === 'n0vix';
if (!['sens', 'n0vix'].includes(style)) { console.log('--moves must be sens or n0vix'); process.exit(1); }
const MOVES = JSON.parse(readFileSync(new URL(`../../camera/${style}_moves.json`, import.meta.url))).moves;
const EMO = N0VIX ? null : JSON.parse(readFileSync(new URL('../../camera/sens_emotions.json', import.meta.url))).emotions;
const plan = JSON.parse(readFileSync(file)), takes = plan.takes ?? plan, clips = opt('--clips') ? JSON.parse(readFileSync(opt('--clips'))) : null;
const err = [], warn = [], out = [], DIRS = ['left', 'right', 'up', 'down'];
const FAST = new Set(['launch_back', 'one_take', 'fly_in_settle', 'crash_in', 'pull_reveal', 'fly_away', 'go_through', 'turn_to', 'tilt_up_to', 'sink_through', 'boom_to_top']);
takes.forEach((t, i) => {
  const id = `take ${i + 1} (${t.move})`, m = MOVES[t.move];
  if (!m) return err.push(`${id}: no such move. Choose from ${Object.keys(MOVES).join(', ')}`);
  let f0, f1;
  if (t.clips) {
    const [a, b = a] = [].concat(t.clips), ca = clips?.find(c => c.n === a), cb = clips?.find(c => c.n === b);
    if (!ca || !cb) return err.push(`${id}: clip ${ca ? b : a} is not in the clip list${clips ? '' : ' (pass --clips)'}`);
    [f0, f1] = [ca.startFrame, cb.endFrame]; t.words ??= clips.filter(c => c.n >= a && c.n <= b).map(c => c.text).join(' ');
  } else { if (!(t.end > t.start)) return err.push(`${id}: needs "clips" or a "start" and "end"`); [f0, f1] = [Math.round(t.start * 30), Math.round(t.end * 30)]; }
  const sec = (f1 - f0) / 30, last = out.at(-1), part = t.part ?? (sec < m.dur[0] && m.short ? 'short' : undefined);
  if (!t.A) err.push(`${id}: say who or what A is`);
  if (m.needs === 'AB' && !t.B) err.push(`${id}: this move goes from A to B, so it needs a B`);
  if (last && f0 !== last.endFrame) err.push(`${id}: starts at frame ${f0} but the take before ends at ${last.endFrame}`);
  for (const k of ['whipIn', 'whipOut']) if (t[k] && !DIRS.includes(t[k])) err.push(`${id}: ${k} must be ${DIRS.join(', ')}`);
  if (last?.whipOut && t.whipIn !== last.whipOut) err.push(`${id}: the take before whips ${last.whipOut}, so this one needs "whipIn": "${last.whipOut}"`);
  if (sec > m.dur[2] * 1.15) warn.push(`${id}: ${sec.toFixed(1)} s is long for this move (usual ${m.dur[1]} s), split it`);
  const need = m.short ? m.dur[0] * (m.short[1] - m.short[0]) * .8 : m.dur[0] * .6;
  if (sec < need) warn.push(`${id}: ${sec.toFixed(1)} s is too short for this move, use push_steady, face_drift, detail_in or crash_in, or let it cover the next clip too`);
  if (last?.move === t.move) warn.push(`${id}: same move as the take before`);
  if (FAST.has(t.move) && FAST.has(last?.move) && FAST.has(out.at(-2)?.move)) warn.push(`${id}: third big move in a row, give the eye a rest (wide_drift, push_steady, face_drift)`);
  if (EMO) {
    const e = EMO[t.emotion];
    if (!e) err.push(`${id}: ${t.emotion ? `"${t.emotion}" is not an emotion in the guide` : 'has no "emotion"'}. Choose from ${Object.keys(EMO).join(', ')}`);
    else if (!t.emotionWhy) {
      if (e.avoid.includes(t.move)) warn.push(`${id}: fights the feeling "${t.emotion}". ${e.say} Use ${e.best.join(', ')}`);
      else if (!e.best.includes(t.move) && !e.ok.includes(t.move)) warn.push(`${id}: not a move SensBlox was seen using for "${t.emotion}". Use ${[...e.best, ...e.ok].join(', ')}, or say why in "emotionWhy"`);
    }
  }
  if (N0VIX && last && last.A === t.A) {
    // neighbours that show the same subject from the same place look like one long dull shot
    const view = (x) => { const k = MOVES[x.move].keys, mid = k[k.length >> 1]; return { az: (x.mirror ? -1 : 1) * (mid.az ?? 0), el: mid.el ?? 5, size: (mid.size ?? .7) * (x.sizeMul ?? 1) }; };
    const p = view(last), q = view(t), turn = Math.abs(((q.az - p.az + 540) % 360) - 180);
    if (turn < 25 && Math.abs(q.el - p.el) < 8 && Math.max(p.size / q.size, q.size / p.size) < 1.3) warn.push(`${id}: same subject from the same place as the take before, change side, height or distance`);
  }
  out.push({ ...t, n: i + 1, startFrame: f0, endFrame: f1, ...(part ? { part } : {}) });
});
if (clips && out.length && !err.length) { const [a, b] = [clips[0].startFrame, clips.at(-1).endFrame]; if (out[0].startFrame > a || out.at(-1).endFrame < b) warn.push(`the plan covers frames ${out[0].startFrame} to ${out.at(-1).endFrame}, the script runs ${a} to ${b}`); }
for (const t of out) console.log(`${String(t.n).padStart(3)}  ${(t.startFrame / 30).toFixed(2).padStart(6)} s  ${((t.endFrame - t.startFrame) / 30).toFixed(2)} s  ${EMO ? (t.emotion ?? '?').padEnd(14) + ' ' : ''}${t.move.padEnd(14)} ${(t.part ? 'short' : '').padEnd(6)}${t.A}${t.B ? ' > ' + t.B : ''}   "${t.words ?? ''}"`);
const cnt = {}; out.forEach(t => cnt[t.move] = (cnt[t.move] ?? 0) + 1);
console.log(`\n${out.length} takes, ${Object.keys(cnt).length} different moves. Most used: ${Object.entries(cnt).sort((a, b) => b[1] - a[1]).slice(0, 4).map(([k, v]) => `${k} x${v}`).join(', ')}`);
if (EMO && out.length) {
  const fits = out.filter(t => EMO[t.emotion]?.best.includes(t.move)).length, feel = new Set(out.map(t => t.emotion));
  console.log(`emotion: ${feel.size} different feelings, ${fits} of ${out.length} takes use a first-choice move for theirs`);
}
if (N0VIX && out.length > 5) {
  const mean = out.reduce((s, t) => s + t.endFrame - t.startFrame, 0) / out.length / 30, fast = out.filter(t => MOVES[t.move].group === 'fast').length / out.length;
  console.log(`average shot ${mean.toFixed(2)} s (N0vix 1.3), fast shots ${Math.round(fast * 100)}% (N0vix 7 to 13%)`);
  if (mean > 1.6) warn.push(`shots are ${mean.toFixed(1)} s on average, N0vix cuts every 1.3 s`);
  if (fast > .25) warn.push('more than 1 shot in 4 is fast; keep speed for running, driving and strikes');
}
warn.forEach(w => console.log('CHECK  ' + w)); err.forEach(e => console.log('ERROR  ' + e));
if (!err.length && opt('--out')) { writeFileSync(opt('--out'), JSON.stringify(out, null, 1)); console.log('wrote ' + opt('--out')); }
if (!err.length && !warn.length) console.log('Plan OK.');
process.exit(err.length ? 1 : 0);
