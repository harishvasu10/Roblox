// sens_cam.js - SensBlox-style camera moves for our three.js pages.
// The moves live in ../../camera/sens_moves.json; blender/sens_cam.py plays the same file with the same maths.
//
//   import { loadMoves, playMove, applyWhip } from './lib/sens_cam.js';
//   const MOVES = await loadMoves();
//   // inside a shot: u = 0..1 through the clip
//   playMove(camera, MOVES.fly_in_settle, { A: subject(jake.root), floorY: 0 }, u);
//   // A = who the shot is about, B = the second place or thing (only for moves whose "needs" says AB)
//
// Every key of a move is a framing, not a position, so a move fits any subject from a mug to a giant wave:
//   u     when in the clip (0..1)
//   size  how much of the frame height the subject fills (0.8 = 80%)
//   az    camera angle round the subject in degrees: 0 = in front of the face, 90 = its left side, 180 = behind
//   el    camera height angle in degrees: 0 = level, 90 = straight above, negative = looking up at it
//   px,py where the subject sits in the frame (-0.5..0.5, 0 = centre, py + = higher)
//   at    which part of the subject is framed (0 = feet, 0.5 = middle, 0.85 = face)
//   roll  tilt of the horizon in degrees;  fov = vertical lens angle in degrees
//   slide sideways travel in frame widths (camera and aim move together: a truck, not a pan)
//   pos,look  0 = at subject A, 1 = at subject B (lets the camera travel or turn from A to B)
// A move with "landing": "B" measures az round B's own face by the time it arrives, so it always lands in front of B.
import * as THREE from 'three';

const DEF = { size: 0.7, az: 0, el: 5, px: 0, py: 0, at: 0.5, roll: 0, fov: 42, slide: 0, pos: 0, look: 0 };
const PARAMS = Object.keys(DEF), RAD = Math.PI / 180;

export async function loadMoves(url = new URL('../../camera/sens_moves.json', import.meta.url)) {
  return (await (await fetch(url)).json()).moves;
}

// Monotone cubic through the keys: no overshoot, and the camera already moves on frame 0 and still moves on the last one.
export function curve(us, vs, u) {
  const n = us.length;
  if (n === 1 || u <= us[0]) return vs[0];
  if (u >= us[n - 1]) return vs[n - 1];
  const h = [], d = [];
  for (let i = 0; i < n - 1; i++) { h.push(us[i + 1] - us[i]); d.push((vs[i + 1] - vs[i]) / h[i]); }
  const m = [d[0]];
  for (let i = 1; i < n - 1; i++) {
    if (d[i - 1] * d[i] <= 0) m.push(0);
    else { const a = 2 * h[i] + h[i - 1], b = h[i] + 2 * h[i - 1]; m.push((a + b) / (a / d[i - 1] + b / d[i])); }
  }
  m.push(d[n - 2]);
  let i = 0; while (u > us[i + 1]) i++;
  const s = (u - us[i]) / h[i], s2 = s * s, s3 = s2 * s;
  return (2 * s3 - 3 * s2 + 1) * vs[i] + (s3 - 2 * s2 + s) * h[i] * m[i] + (-2 * s3 + 3 * s2) * vs[i + 1] + (s3 - s2) * h[i] * m[i + 1];
}

const within = (move, u, opt) => { const p = opt.part === 'short' ? move.short : opt.part; return p ? p[0] + (p[1] - p[0]) * u : u; };
// opt: mirror (swap left and right), sizeMul (tighter/wider), azAdd (turn the whole move), part: [from, to] or 'short' (play only that stretch of the move)
export function framing(move, u, opt = {}) {
  u = within(move, u, opt);
  const us = move.keys.map(k => k.u), out = {};
  for (const p of PARAMS) {
    const vs = move.keys.map(k => k[p] ?? move.base?.[p] ?? DEF[p]);
    out[p] = p === 'size' ? Math.exp(curve(us, vs.map(Math.log), u)) : curve(us, vs, u);
  }
  if (opt.mirror) for (const p of ['az', 'px', 'roll', 'slide']) out[p] = -out[p];
  out.size *= opt.sizeMul ?? 1;
  out.az += opt.azAdd ?? 0;
  return out;
}

// ctx: { A:{pos:[x,y,z] feet, h: height, face: yaw in radians}, B:{...}, aspect, floorY }
// returns { pos, right, up, back, fov, dist } in Y-up space
export function solve(move, ctx, u, opt = {}) {
  const f = framing(move, u, opt), A = ctx.A, B = ctx.B ?? ctx.A, aspect = ctx.aspect ?? 9 / 16;
  const mixP = (k) => A.pos.map((v, i) => v + (B.pos[i] - v) * k);
  const h = Math.exp(Math.log(A.h) + (Math.log(B.h) - Math.log(A.h)) * f.pos);
  const hl = Math.exp(Math.log(A.h) + (Math.log(B.h) - Math.log(A.h)) * f.look);
  const th = Math.tan(f.fov * RAD / 2), dist = h / (2 * th * f.size);
  const c = mixP(f.pos), aim = mixP(f.look); c[1] += h * f.at; aim[1] += hl * f.at;
  const fa = A.face ?? 0, df = (B.face ?? 0) - fa, turn = move.landing === 'B' ? Math.atan2(Math.sin(df), Math.cos(df)) * f.pos : 0;
  const az = fa + turn + f.az * RAD, el = f.el * RAD;
  const pos = [c[0] + dist * Math.sin(az) * Math.cos(el), c[1] + dist * Math.sin(el), c[2] + dist * Math.cos(az) * Math.cos(el)];
  const sl = f.slide * 2 * th * aspect * dist, rx = Math.cos(az), rz = -Math.sin(az);
  pos[0] += rx * sl; pos[2] += rz * sl; aim[0] += rx * sl; aim[2] += rz * sl;
  if (ctx.floorY != null) pos[1] = Math.max(pos[1], ctx.floorY + 0.06 * A.h);
  // look-at basis (back = from aim to camera); straight-down shots use the azimuth as "up"
  let back = norm(sub(pos, aim));
  let right = cross([0, 1, 0], back);
  const rl = Math.hypot(...right), flat = [Math.cos(az), 0, -Math.sin(az)];
  right = rl < 1e-4 ? flat : right.map(v => v / rl);
  let up = cross(back, right);
  // put the subject off-centre by turning the camera, then roll the horizon
  const yaw = Math.atan(f.px * 2 * th * aspect), pitch = -Math.atan(f.py * 2 * th), roll = f.roll * RAD;
  [right, back] = [add(mul(right, Math.cos(yaw)), mul(back, -Math.sin(yaw))), add(mul(right, Math.sin(yaw)), mul(back, Math.cos(yaw)))];
  [up, back] = [add(mul(up, Math.cos(pitch)), mul(back, Math.sin(pitch))), add(mul(up, -Math.sin(pitch)), mul(back, Math.cos(pitch)))];
  [right, up] = [add(mul(right, Math.cos(roll)), mul(up, Math.sin(roll))), add(mul(right, -Math.sin(roll)), mul(up, Math.cos(roll)))];
  return { pos, right, up, back, fov: f.fov, dist };
}
const sub = (a, b) => a.map((v, i) => v - b[i]), add = (a, b) => a.map((v, i) => v + b[i]), mul = (a, k) => a.map(v => v * k);
const norm = (a) => { const l = Math.hypot(...a) || 1; return a.map(v => v / l); };
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];

export function playMove(camera, move, ctx, u, opt = {}) {
  const s = solve(move, { aspect: camera.aspect, ...ctx }, u, opt), v = (a) => new THREE.Vector3(...a);
  camera.position.set(...s.pos);
  camera.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(v(s.right), v(s.up), v(s.back)));
  camera.fov = s.fov; camera.updateProjectionMatrix(); camera.updateMatrixWorld(true);
  return s;
}

// Subject from any object: feet position, height, facing (+Z forward, like our characters). Pass h to skip measuring.
export function subject(obj, { h = null, face = null } = {}) {
  obj.updateWorldMatrix(true, true);
  const b = new THREE.Box3().setFromObject(obj), f = new THREE.Vector3(0, 0, 1).transformDirection(obj.matrixWorld), p = obj.getWorldPosition(new THREE.Vector3());
  return { pos: [p.x, b.min.y, p.z], h: h ?? b.max.y - b.min.y, face: face ?? Math.atan2(f.x, f.z) };
}

// Is the way clear? Checks the move against the set and returns the first variant that never goes through or behind a wall:
// as designed, mirrored, tighter, tighter + mirrored. ignore = meshes that may cross the frame (leaves, crowd).
export function findClear(move, ctx, objects, { ignore = [], steps = 12, tries = null } = {}) {
  const ray = new THREE.Raycaster(), variants = tries ?? [{}, { mirror: true }, { sizeMul: 1.25 }, { sizeMul: 1.25, mirror: true }, { sizeMul: 1.5 }, { sizeMul: 1.5, mirror: true }];
  const hitBetween = (a, b, pad = 0) => { const d = new THREE.Vector3().subVectors(b, a), L = d.length(); if (L < 1e-5) return false;
    ray.set(a, d.normalize()); ray.near = 0; ray.far = Math.max(0, L - pad); return ray.intersectObjects(objects, true).some(h => !ignore.includes(h.object)); };
  let best = null;
  for (const opt of variants) {
    let bad = 0, last = null;
    for (let i = 0; i <= steps; i++) {
      const u = i / steps, s = solve(move, ctx, u, opt), p = new THREE.Vector3(...s.pos), f = framing(move, u, opt), B = ctx.B ?? ctx.A;
      const S = f.look < 0.5 ? ctx.A : B, aim = new THREE.Vector3(S.pos[0], S.pos[1] + S.h * f.at, S.pos[2]);
      if (last && hitBetween(last, p)) bad += 2;                         // flew through something
      if ((f.look < 0.05 || f.look > 0.95) && hitBetween(p, aim, S.h * 0.6)) bad++;   // something hides the subject
      last = p;
    }
    if (!best || bad < best.bad) best = { opt, bad };
    if (!bad) break;
  }
  return best;   // { opt, bad: 0 } = clear; bad > 0 = pick another move or open the set
}

// Whip at a cut: call after playMove. t0,t1 = this clip, dir = 'left'|'right'|'up'|'down'. Both sides of the cut use the same dir.
// Returns blur strength 0..1 so the page can drive its directional blur pass.
export function applyWhip(camera, t, { t0, t1, inDir = null, outDir = null, dur = 0.17, deg = 38 } = {}) {
  const go = (dir, a) => { const s = { left: [0, 1], right: [0, -1], up: [1, 1], down: [1, -1] }[dir]; s[0] ? camera.rotateX(a * s[1] * RAD) : camera.rotateY(a * s[1] * RAD); camera.updateMatrixWorld(true); };
  if (outDir && t > t1 - dur) { const k = Math.min(1, (t - (t1 - dur)) / dur) ** 2; go(outDir, deg * k); return k; }
  if (inDir && t < t0 + dur) { const k = Math.max(0, 1 - (t - t0) / dur) ** 2; go(inDir, -deg * k); return k; }
  return 0;
}
