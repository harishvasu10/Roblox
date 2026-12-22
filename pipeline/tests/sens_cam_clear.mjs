// findClear and applyWhip on a tiny set. Run from pipeline/: node tests/sens_cam_clear.mjs
import * as THREE from 'three';
import assert from 'node:assert';
import { readFileSync } from 'node:fs';
import { findClear, applyWhip, playMove, solve } from '../web/lib/sens_cam.js';
const M = JSON.parse(readFileSync(new URL('../camera/sens_moves.json', import.meta.url))).moves, ctx = { A: { pos: [0, 0, 0], h: 2.6, face: 0 }, floorY: 0, aspect: 9 / 16 };
const wall = (x, z, w, d) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, 30, d), new THREE.MeshBasicMaterial({ side: THREE.DoubleSide })); m.position.set(x, 10, z); m.updateMatrixWorld(true); return m; };
assert.deepEqual(findClear(M.fly_in_settle, ctx, []), { opt: {}, bad: 0 });                       // open field: as designed
const left = wall(-4, 6, .3, 24), a = findClear(M.fly_in_settle, ctx, [left]);                      // wall on the side it starts from: mirrored
assert(a.bad === 0 && a.opt.mirror, JSON.stringify(a));
const box = [wall(-1.2, 0, .1, 40), wall(1.2, 0, .1, 40)], b = findClear(M.arc, ctx, box); assert(b.bad > 0);   // narrow corridor: no arc fits, and it says so
assert(findClear(M.arc, ctx, [left], { ignore: [left] }).bad === 0);
// the two sides of a whip must turn the same way and leave the middle of the shot alone
const dirAt = (t, o) => { const c = new THREE.PerspectiveCamera(40, 9 / 16); playMove(c, M.push_steady, ctx, .5); const f = c.getWorldDirection(new THREE.Vector3()); applyWhip(c, t, { t0: 0, t1: 2, ...o }); return c.getWorldDirection(new THREE.Vector3()).sub(f).x; };
assert(dirAt(1.99, { outDir: 'right' }) > .2 && dirAt(0.01, { inDir: 'right' }) < -.2 && Math.abs(dirAt(1, { inDir: 'right', outDir: 'right' })) < 1e-9);   // leaves to the right, arrives from the left
for (const [k, m] of Object.entries(M)) for (let u = 0; u <= 1; u += .02) { const s = solve(m, { ...ctx, B: { pos: [3, 0, -9], h: 5, face: 0 } }, u); assert(s.pos.every(Number.isFinite) && s.pos[1] > 0, k); }
console.log('findClear, applyWhip and the floor clamp OK');
