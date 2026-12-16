// Short #5 "The Sky Shakes": the film's clips (shot plan v1, Claude Doc QfXrt3vxq2w9gZHDbzg3qL). One entry per clip:
// CLIPS5[n](ctx) builds what the clip needs on top of its place (web/short05.html) and returns ANIM(f, t) (t = voice seconds).
// SensBlox motion rules (sensblox_motion.md): every camera move runs at CONSTANT speed from frame 0 (arc-length paths, no ease,
// no wobble); characters hold a pose and change face/body only on key words (0.25 s blend). Safe zones: eyes ~1/3 down.
import { grabBar } from './real.js';
const WORDS = await (await fetch(new URL('short05_words.json', location.href))).json();
const clean = (w) => w.toLowerCase().replace(/[^a-z']/g, '');
// time of a word: wt('shake', 11) = start of the first "shake" at or after 11 s
export const wt = (w, after = 0) => { const x = WORDS.find(o => clean(o.w) === clean(w) && o.s >= after - 0.05); if (!x) throw new Error('word ' + w + ' @' + after); return x.s; };

export const CLIPS5 = {};
const lerp = (a, b, u) => a + (b - a) * u, clamp01 = (x) => Math.max(0, Math.min(1, x));
const J = ['Torso', 'Head', 'LeftArm', 'RightArm', 'LeftLeg', 'RightLeg'];
function blendPose(a, b, k) { const o = {}; for (const j of J) { const x = a[j] || [0, 0, 0], y = b[j] || [0, 0, 0]; o[j] = x.map((v, i) => lerp(v, y[i], k)); } o.bob = lerp(a.bob || 0, b.bob || 0, k); return o; }
// key-word pose holds: keys = [[t, pose], ...] sorted; 0.25 s blend into each new pose
export function poseAt(keys, t) { let i = 0; while (i + 1 < keys.length && t >= keys[i + 1][0]) i++;
  if (i > 0) { const k = clamp01((t - keys[i][0]) / 0.25); if (k < 1) return blendPose(keys[i - 1][1], keys[i][1], k); } return keys[i][1]; }
export const laughFace = (c, t, ph = 0) => c.setFace(((t * 4.6 + ph) % 1) < 0.55 ? 'laugh' : 'smile_open');
export const laughBody = (p, t, ph = 0) => { const b = Math.abs(Math.sin(t * 10 + ph)), T = p.Torso || [0, 0, 0], H = p.Head || [0, 0, 0]; return { ...p, Torso: [T[0] - 0.05 * b, T[1], T[2]], Head: [H[0] - 0.12 * b, H[1], H[2]], bob: (p.bob || 0) - 0.025 * b }; };
export function faceAt(keys, t) { let f = keys[0][1]; for (const [tt, ff] of keys) if (t >= tt) f = ff; return f; }

function kit(ctx) {
  const { THREE, camera, focus } = ctx, V = (x, y, z) => new THREE.Vector3(x, y, z);
  // constant-speed camera path: cam + look points (2+ each), u 0..1 over the clip
  const path = (cam, look) => { const c = new THREE.CatmullRomCurve3(cam.map(p => V(...p)), false, 'centripetal'), l = new THREE.CatmullRomCurve3(look.map(p => V(...p)), false, 'centripetal');
    return (u, fov, fd = null, roll = 0) => { camera.position.copy(c.getPointAt(clamp01(u))); const tg = l.getPointAt(clamp01(u)); camera.up.set(Math.sin(roll), Math.cos(roll), 0); camera.lookAt(tg);
      camera.fov = fov; camera.updateProjectionMatrix(); focus(fd ?? camera.position.distanceTo(tg)); }; };
  // falling (or rising) snow in a box: disp(t) = metres moved (negative = down)
  const flakes = (n, b, size = 0.05) => { ctx.FLAKES && (ctx.FLAKES.visible = false); const p = ctx.snowFall(n, b); p.material.size = size; p.frustumCulled = false;
    const a = p.geometry.attributes.position, y0 = Float32Array.from({ length: a.count }, (_, i) => a.getY(i)), x0 = Float32Array.from({ length: a.count }, (_, i) => a.getX(i)), H = b[3] - b[2];
    const C = ctx.camera.position;   // no flake within 2.5 m of the lens (they became big blurry blobs that popped frame to frame)
    p.at = (disp, drift = 0) => { for (let i = 0; i < a.count; i++) { let y = y0[i] + disp + Math.sin(i * 1.7 + disp * 0.9) * 0.05; y = b[2] + ((((y - b[2]) % H) + H) % H); const x = x0[i] + drift * Math.sin(i * 0.37);
      if ((x - C.x) ** 2 + (y - C.y) ** 2 + (a.getZ(i) - C.z) ** 2 < 6.25) y = -50; a.setY(i, y); a.setX(i, x); } a.needsUpdate = true; };
    return p; };
  return { V, path, flakes };
}
const SEC = (ctx) => ({ u: (t) => (t - ctx.CLIP.t0) / (ctx.CLIP.t1 - ctx.CLIP.t0) });

// a red wall handle in the street's world space (the town rule), for extra handles a shot needs
function handleAt(ctx, x, y, z, ry = 0) { const g = grabBar({ len: 0.6, snowM: ctx.snowRoof }); g.rotation.set(0, ry, Math.PI / 2); g.position.set(x, y, z - 0.02); ctx.scene.add(g); return g; }
// the house record for (x, side): world front-wall z, door x, end-handle xs
function house(ctx, x, side = -1) { const r = ctx.HOUSES.find(h => h[0] === x && h[1] === side), w = r[3], h = ctx.HH[x + ',' + side], fz = side * 13.5 + side * -1 * 4.02;
  return { x, w, h, fz, door: x + w * 0.2 * (side < 0 ? 1 : -1), endL: x - w * 0.45 + 0.6, endR: x + w * 0.45 - 0.5, hg: ctx.HG[x + ',' + side], hx: ctx.HX[x + ',' + side] }; }

// v3 (Harish 19:57 UTC: "he's not perfectly grabbing that bar ... she's not even holding the handle ... not grabbing the door properly"):
// solve one arm so the HAND lands on a grip point: sweep the arm's raise angle (axis ax of the arm rotation) until the hand is at the
// grip height, then slide the body sideways (x/z only, feet stay planted) so the hand sits exactly on it. Returns the solved pose.
export function gripTo(ctx, c, arm, pose, grip, { ax = 2, lo = -1.6, hi = 1.6, keepZ = false } = {}) { const { THREE } = ctx, hand = new THREE.Vector3();
  let best = null, bd = 1e9;
  for (let a = lo; a <= hi; a += 0.02) { const P = { ...pose, [arm]: (pose[arm] || [0, 0, 0]).map((v, i) => i === ax ? a : v) }; c.applyPose(P); c.root.updateMatrixWorld(true);
    c.p[arm].localToWorld(hand.set(0, -0.62, 0)); const d = Math.abs(hand.y - grip.y); if (d < bd) { bd = d; best = P; } }
  c.applyPose(best); c.root.updateMatrixWorld(true); c.p[arm].localToWorld(hand.set(0, -0.62, 0));
  c.root.position.x += grip.x - hand.x; if (!keepZ) c.root.position.z += grip.z - hand.z; c.root.updateMatrixWorld(true); return best; }
// ===== part 1 (0 - 43.8 s) =====
// Jake backed against his house wall, his left hand out on the red end handle (the town rule)
// hide the small street props (shrubs, bins, lamps...) standing within r of (x, z) so nothing blocks a shot
export function clearAround(ctx, x, z, r) { const { THREE } = ctx, b = new THREE.Box3(), c = new THREE.Vector3(), s = new THREE.Vector3();
  globalThis.STREET.children.forEach(o => { if (!o.isGroup && !o.isObject3D) return; if (o.isLight) return; b.setFromObject(o); if (b.isEmpty()) return; b.getSize(s); if ((s.x > 5 || s.z > 5) && !o.userData.fir) return; b.getCenter(c);
    if (Math.hypot(c.x - x, c.z - z) < r) o.visible = false; }); }
// hide single meshes of a house's extras group (fence pickets, mailbox...) whose centre is within r of (x, z), world space
export function hideNear(ctx, grp, x, z, r) { const c = new ctx.THREE.Vector3(); grp.updateMatrixWorld(true);
  grp.children.forEach(o => { if (!o.isMesh) return; o.getWorldPosition(c); if (Math.hypot(c.x - x, c.z - z) < r) o.visible = false; }); }
// hide one house's front picket fence (pickets, rails, snow caps) between world x0..x1, so a camera in the yard sees the porch
export function hideFence(ctx, H, x0, x1) { const { THREE } = ctx, b = new THREE.Box3(); H.hx.updateMatrixWorld(true);
  H.hx.children.forEach(o => { if (!o.isMesh || o.position.z < 7.18 || o.position.z > 7.75) return;   /* fence line 7.26-7.3 + mailbox 7.6 */ b.setFromObject(o); if (b.max.x > x0 && b.min.x < x1) o.visible = false; }); }
// the world shakes (story motion, not handheld wobble): a = 0..1 strength
export function shakeCam(camera, a, t) { if (a <= 0) return; camera.position.x += a * 0.06 * (Math.sin(t * 11) + 0.5 * Math.sin(t * 17.3)); camera.position.y += a * 0.04 * Math.sin(t * 13.1 + 1); camera.rotateZ(a * 0.02 * Math.sin(t * 7.3)); }   /* a smooth sway, not a jitter */
export const jolt = (t, tt, dur = 0.7) => { const k = t - tt; return k < 0 || k > dur ? 0 : Math.exp(-k * 5) * Math.abs(Math.sin(k * 40)) * 1.6; };
// Harish 15:51: "our character is grabbing on the WHITE frame of the house, not that red one": Jake on the porch deck gripping the
// front porch post (white), his left hand on it; the fence in front of the yard is hidden so nothing crosses the lens
function porchGrip(ctx) { const H = house(ctx, -6), jake = ctx.CAST.s5_jake; ctx.CAST.s5_mia.root.visible = false; ctx.CAST.s5_mom.root.visible = false;
  const px = H.door + 1.6, pz = H.fz + 1.72, jx = px - 0.93, jz = pz; jake.place(jx, jz, 0, 0.3); clearAround(ctx, jx, jz + 2.5, 4.5); hideFence(ctx, H, jx - 3, jx + 3); return { H, jake, jx, jz, px, pz }; }
const HOLD = { Torso: [0, 0, 0], Head: [0, -0.15, 0], LeftArm: [0, 0, 1.18], RightArm: [0.05, 0, -0.1], LeftLeg: [0, 0, 0.04], RightLeg: [0, 0, -0.04] };
const BRACE = { Torso: [-0.06, 0, -0.05], Head: [-0.25, 0.1, -0.05], LeftArm: [0, 0, 1.18], RightArm: [0.25, 0, -0.35], LeftLeg: [0, 0, 0.04], RightLeg: [0, 0, -0.12] };
// camera aim that turns at a CONSTANT angular speed from dir a to dir b (a plain look-point path tilts fast near the lens)
function aimLerp(THREE, a, b, u) { const ya = Math.atan2(a.x, a.z), pa = Math.asin(a.y / a.length()), yb = Math.atan2(b.x, b.z), pb = Math.asin(b.y / b.length());
  let dy = yb - ya; if (dy > Math.PI) dy -= 2 * Math.PI; if (dy < -Math.PI) dy += 2 * Math.PI; const y = ya + dy * u, p = pa + (pb - pa) * u;
  return new THREE.Vector3(Math.sin(y) * Math.cos(p), Math.sin(p), Math.cos(y) * Math.cos(p)); }
// C1 = shot 1 (0-2.5) REDO (Harish 15:51): show Jake FIRST, then the camera goes backwards and up and tilts to the sky as it
// starts to shake (the approved cracked-glass sky). On "shake" the whole world shakes.
CLIPS5[1] = async (ctx) => {
  const { THREE, CAST, camera } = ctx, K = kit(ctx), P = globalThis.SKYP, jake = CAST.s5_jake; CAST.s5_mia.root.visible = false;
  const J = new THREE.Vector3(-6.1, 0.2, -4.9); jake.place(J.x, J.z, 0.45, 0.2);
  const PJ = [[0, { ...HOLD, LeftArm: [0.05, 0, 0.12], Head: [0, 0, 0] }], [wt('sky'), { ...HOLD, LeftArm: [0.05, 0, 0.12], Head: [-0.55, 0, 0] }], [wt('shake'), { ...BRACE, LeftArm: [0.2, 0, 0.5], Head: [-0.6, 0, 0] }]];
  const F = [[0, 'side_glance'], [wt('sky'), 'awe_up'], [wt('shake'), 'terrified_tear']];
  const snow = K.flakes(7000, [-16, 4, 0, 14, -12, 2], 0.05);
  const f0 = new THREE.Vector3(Math.sin(0.45), 0, Math.cos(0.45));
  const C0 = J.clone().addScaledVector(f0, 3.4).setY(1.5), C1 = J.clone().addScaledVector(f0, 4.0).setY(1.55), C2 = new THREE.Vector3(-4.5, 2.5, 0.4);
  const head = new THREE.Vector3(J.x, 1.0, J.z), tA = wt('sky') - 0.1, t1 = ctx.CLIP.t1, dA = head.clone().sub(C1).normalize(), dB = P.T_END.clone().sub(C2).normalize();
  /* v4 (Harish: 'show the sky around F51, don't take too long, till 101 F2, show the sky shaking'): the tilt reaches the cracked sky by F51 and the sky shakes from there to the cut */
  const tS = Math.max(tA + 0.4, ctx.CLIP.t0 + 51 / 30), tShake = Math.min(wt('shake'), tS);
  return (f, t) => { // beat 1 (to "sky"): slow steady pull-back on Jake; beat 2: back + up, tilting to the crack at constant speed
    if (t < tA) { camera.position.lerpVectors(C0, C1, t / tA); camera.lookAt(head); }
    else { const u = Math.min(1, (t - tA) / (tS - tA)); camera.position.lerpVectors(C1, C2, u); camera.lookAt(camera.position.clone().add(aimLerp(THREE, dA, dB, u))); }
    camera.fov = 56; camera.updateProjectionMatrix(); ctx.focus(t < tA + 0.4 ? camera.position.distanceTo(head) : 30);
    const a = Math.max(0, Math.min(1, (t - tShake) / 0.2)); shakeCam(camera, a * 1.1, t);
    jake.applyPose(poseAt(PJ, t)); jake.setFace(faceAt(F, t)); snow.at(-0.9 * t + a * (t - 2) * 3); };
};
// C101 = shot 1b (2.5-3.8): "you grab onto something": Jake grips the white porch post; the shake is on, snow jumps off the porch roof
CLIPS5[101] = async (ctx) => {
  const { THREE, camera } = ctx, K = kit(ctx), S = SEC(ctx), { H, jake, jx, jz, px } = porchGrip(ctx);
  const PG = gripTo(ctx, jake, 'LeftArm', { ...BRACE, LeftArm: [0, 0, 1.12], RightArm: [0.3, 0, -0.35] }, new THREE.Vector3(px - 0.085, 1.45, jz), { lo: 0.2, hi: 1.6 });   /* v3: the hand ON the white post */
  const P = [[0, { ...BRACE, LeftArm: [0.25, 0, 1.0], RightArm: [-0.6, 0, -0.5] }], [wt('grab') + 0.1, PG]];
  const F = [[0, 'gasp'], [wt('grab') + 0.1, 'frown']];
  // a soft cool fill from the street side on his face (the porch light is now up high and behind him)
  const fill = new THREE.SpotLight(0xdfe8ff, 6, 9, 0.5, 0.9, 2); fill.position.set(jx + 1.5, 2.1, jz + 4.5); fill.target.position.set(jx, 1.4, jz); ctx.scene.add(fill, fill.target);
  const snow = K.flakes(7000, [jx - 7, jx + 7, 0, 7, jz - 2, jz + 8], 0.045);
  const cam = K.path([[jx + 0.75, 1.75, jz + 4.6], [jx + 0.7, 1.68, jz + 3.7]], [[jx + 0.45, 1.3, jz], [jx + 0.45, 1.3, jz]]);
  return (f, t) => { cam(S.u(t), 54); shakeCam(camera, 0.8, t); jake.applyPose(poseAt(P, t)); jake.setFace(faceAt(F, t)); snow.at(-0.9 * t + (t - 2) * 2.2); };
};
// C2 = shot 2 (3.8-7.0): steady crane up and back into a drone wide; the world tilts and the snow lifts off the roofs
CLIPS5[2] = async (ctx) => {
  const { THREE } = ctx, K = kit(ctx), S = SEC(ctx), { jake, jx, jz, px } = porchGrip(ctx);
  gripTo(ctx, jake, 'LeftArm', { ...BRACE, LeftArm: [0, 0, 1.12], RightArm: [0.3, 0, -0.35] }, new THREE.Vector3(px - 0.085, 1.45, jz), { lo: 0.2, hi: 1.6 }); const F = [[0, 'gasp'], [wt('upside'), 'terrified_tear']];
  const snow = K.flakes(14000, [-40, 30, 0, 40, -30, 30], 0.06);
  // Harish 14:04: the drone wide looks DOWN THE STREET: road in the centre, houses on both sides
  const cam = K.path([[jx + 0.8, 3.2, jz + 5.8], [jx + 7, 8, -0.8], [jx + 16, 12.5, 0]], [[jx - 0.2, 1.3, jz], [jx - 8, 1.0, -2.0], [jx - 34, 1.0, 0]]);
  const N = 2500, g = new THREE.BufferGeometry(), p = new Float32Array(N * 3), base = [];
  for (let i = 0; i < N; i++) { const hs = ctx.HOUSES[i % ctx.HOUSES.length], hx = hs[0] + (Math.random() - 0.5) * hs[3], hz = hs[1] * 13.5 + (Math.random() - 0.5) * 8, hy = ctx.HH[hs[0] + ',' + hs[1]] + 1.6 + Math.random() * 0.8; base.push([hx, hy, hz, 0.5 + Math.random()]); }
  g.setAttribute('position', new THREE.BufferAttribute(p, 3)); const roofSnow = new THREE.Points(g, snow.material.clone()); roofSnow.material.size = 0.14; roofSnow.frustumCulled = false; ctx.scene.add(roofSnow);
  const t0 = ctx.CLIP.t0;
  return (f, t) => { const u = S.u(t), k = t - t0; cam(u, 58 + 4 * u, null, k * 0.04); jake.setFace(faceAt(F, t)); snow.at(-0.9 * t + k * 2.4);
    for (let i = 0; i < N; i++) { const b = base[i]; p[i * 3] = b[0] + Math.sin(i) * k * 0.3; p[i * 3 + 1] = b[1] + k * b[3] * 1.4; p[i * 3 + 2] = b[2] + Math.cos(i) * k * 0.3; }
    g.attributes.position.needsUpdate = true; };
};
// C3 = shot 3 (7.0-11.0): Harish 14:04: our red car CENTRED and in focus as it lifts off and rolls up; on "the snow falls up"
// a small zoom in and the focus moves to the snow lifting off the road right in front of us. Houses tip behind.
CLIPS5[3] = async (ctx) => {
  const { THREE, CAST, camera } = ctx, K = kit(ctx), S = SEC(ctx), car = globalThis.CAR;
  for (const n of ['s5_jake', 's5_mia', 's5_mom']) CAST[n].root.visible = false;
  const tips = [[1, 1, 0.07], [14, 1, -0.05], [-12, 1, 0.04], [7, -1, -0.04]].map(([x, sd, a]) => ({ g: [ctx.HG[x + ',' + sd], ctx.HX[x + ',' + sd]], a }));
  const c0 = car.position.clone(), r0 = car.rotation.clone(), tRoll = wt('roll'), tUp = wt('falls');
  const snow = K.flakes(9000, [c0.x - 14, c0.x + 14, 0, 14, c0.z - 10, c0.z + 12], 0.05);
  // snow lifting off the road near the lens (the hero of the second beat): big soft flakes rising from the ground
  const N = 900, gg = new THREE.BufferGeometry(), pp = new Float32Array(N * 3), B = [];
  for (let i = 0; i < N; i++) B.push([c0.x - 6.5 + Math.random() * 5.5, -2.0 + Math.random() * 4.6, Math.random() * 1.2, 0.6 + Math.random() * 0.9]);   /* v3: the lifting snow lies on the road between us and the car */
  gg.setAttribute('position', new THREE.BufferAttribute(pp, 3)); const lift = new THREE.Points(gg, snow.material.clone()); lift.material.size = 0.035; lift.frustumCulled = false; ctx.scene.add(lift);
  // v3 (Harish 19:57 UTC clip 3 F15: 'take the camera to the back side of the car, the lane in the centre, houses on both sides, the car flying'):
  // we stand on the road behind the car looking straight down the street; the car lifts and flies up ahead of us
  const camP = K.path([[c0.x - 9.5, 1.7, 0.6], [c0.x - 8.0, 1.85, 0.7]], [[c0.x + 30, 1.4, 0.6], [c0.x + 30, 1.4, 0.7]]);
  const tgt = new THREE.Vector3(), snowAim = new THREE.Vector3(c0.x, 1.3, c0.z - 4.6);
  globalThis.STREET.scale.z = 0.86;   /* v3 check: houses nearer on both sides of the lane, as in clip 13 */
  /* v4 (Harish clip 3 F94: the snow on the car must act naturally): each snow slab on the car breaks up at its own moment as the car
     tilts: it first slides/falls off the car (a downward kick + the car's own motion), then the upside-down gravity takes over and the
     clumps and powder accelerate UP past the car, tumbling and spreading. Car pose is analytic, so any frame renders the same. */
  const slabs = []; car.traverse(o => { if (o.userData.snowSlab) slabs.push(o); });
  const carAt = (tt, M) => { const d = Math.max(0, tt - tRoll), o = new THREE.Object3D(); o.position.set(c0.x + d * 0.15, c0.y + 0.9 * Math.pow(d, 1.6), c0.z + d * 0.1); o.rotation.set(r0.x + d * 0.3, r0.y + d * 0.12, r0.z + d * 0.4); o.scale.copy(car.scale); o.updateMatrix(); car.parent.updateMatrixWorld(true); return M.multiplyMatrices(car.parent.matrixWorld, o.matrix); };
  const SP = [], rr = (() => { let sd = 42; return () => (sd = (sd * 16807) % 2147483647) / 2147483647; })();
  slabs.forEach((m, si) => { const { size, pos } = m.userData.snowSlab, tr = tRoll + 0.15 + si * 0.18; m.userData.tr = tr;
    for (let i = 0; i < 260; i++) SP.push({ si, tr: tr + rr() * 0.35, lp: new THREE.Vector3(pos[0] + (rr() - 0.5) * size[0], pos[1] + size[1] / 2 + rr() * 0.04, pos[2] + (rr() - 0.5) * size[2]),
      v: new THREE.Vector3((rr() - 0.5) * 0.7, -0.9 - rr() * 0.9, (rr() - 0.5) * 0.7), g: 2.6 + rr() * 1.6, big: i < 70 }); });
  const mkPts = (n, sz) => { const gq = new THREE.BufferGeometry(); gq.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); const pm = new THREE.Points(gq, snow.material.clone()); pm.material.size = sz; pm.frustumCulled = false; ctx.scene.add(pm); return pm; };
  const big = SP.filter(o => o.big), fine = SP.filter(o => !o.big), PB = mkPts(big.length, 0.13), PF = mkPts(fine.length, 0.05), M4 = new THREE.Matrix4(), W = new THREE.Vector3(), V1 = new THREE.Vector3(), V0 = new THREE.Vector3();
  const slabSnow = tt => { slabs.forEach(m => { m.visible = tt < m.userData.tr; });
    for (const [L, P] of [[big, PB], [fine, PF]]) { const arr = P.geometry.attributes.position.array;
      L.forEach((o, i) => { if (tt < o.tr) { W.set(0, -999, 0); } else { const dt = tt - o.tr;
          carAt(o.tr, M4); W.copy(o.lp).applyMatrix4(M4); carAt(o.tr + 0.05, M4); V1.copy(o.lp).applyMatrix4(M4); V0.subVectors(V1, W).multiplyScalar(20);   /* the car's own velocity at release */
          W.addScaledVector(V0, dt * 0.8).addScaledVector(o.v, dt); W.y += 0.5 * o.g * dt * dt; W.x += Math.sin(dt * 3 + i) * 0.05 * dt; W.z += Math.cos(dt * 2.4 + i) * 0.05 * dt; }
        arr[i * 3] = W.x; arr[i * 3 + 1] = W.y; arr[i * 3 + 2] = W.z; }); P.geometry.attributes.position.needsUpdate = true; } };
  return (f, t) => { const u = S.u(t);
    const k = Math.max(0, t - wt('houses') - 0.1); tips.forEach(o => o.g.forEach(g => { g.rotation.x = o.a * Math.min(1, k / 2.5); }));
    const d = Math.max(0, t - tRoll); car.position.set(c0.x + d * 0.15, c0.y + 0.9 * Math.pow(d, 1.6), c0.z + d * 0.1); car.rotation.set(r0.x + d * 0.3, r0.y + d * 0.12, r0.z + d * 0.4);
    camP(u, 50);
    // beat 1: the car stays dead centre (we tilt up with it at the same steady rate); beat 2: tilt down a little to the lifting snow
    tgt.set(c0.x + 6, 1.3, 0.9).lerp(car.position, Math.min(0.95, Math.max(0, t - tRoll) * 1.1)); camera.lookAt(tgt);   /* the street stays centred, we tilt up a little as the car climbs */
    camera.fov = 58; camera.updateProjectionMatrix(); ctx.focus(camera.position.distanceTo(car.position));
    snow.at(-0.9 * (t - 7) + Math.max(0, t - tUp + 0.4) * 2.2 * Math.min(1, Math.max(0, t - tUp + 0.4)));
    const e = Math.max(0, t - tUp + 0.3); for (let i = 0; i < N; i++) { const b = B[i]; pp[i * 3] = b[0] + Math.sin(i + e) * 0.08; pp[i * 3 + 1] = 0.08 + Math.max(0, e - b[2] * 0.4) * b[3] * 1.1; pp[i * 3 + 2] = b[1]; }
    gg.attributes.position.needsUpdate = true; slabSnow(t); };
};
// C4 = shot 4 (11.0-13.4): the family on their porch, backs to the wall, holding the handles; steady push-in
CLIPS5[4] = async (ctx) => {
  const { CAST } = ctx, K = kit(ctx), S = SEC(ctx), H = house(ctx, -6), { s5_jake: jake, s5_mia: mia, s5_mom: mom } = CAST;
  const hz = H.fz + 0.72, y = 0.3, hl = H.door - 1.1, hr = H.door + 1.1;
  mom.place(hl + 0.37, hz, 0.12, y); jake.place(hr - 0.37, hz, -0.12, y); mia.place(H.door, hz + 0.25, 0, y);
  mom.applyPose({ Torso: [-0.05, 0, 0], Head: [-0.12, 0, 0], RightArm: [1.0, 0, -0.05], LeftArm: [0.1, 0, 0.12] });
  jake.applyPose({ Torso: [-0.05, 0, 0], Head: [-0.12, 0, 0], LeftArm: [1.0, 0, 0.05], RightArm: [0.1, 0, -0.12] });
  mia.applyPose({ Torso: [0.05, 0, 0], Head: [-0.2, 0, 0], LeftArm: [0.85, 0, 0.2], RightArm: [0.85, 0, -0.2] });
  const FJ = [[0, 'side_glance'], [wt('why'), 'frown'], [wt('shake', 12), 'squint']], FM = [[0, 'squint']], FA = [[0, 'frown'], [wt('shake', 12), 'squint']];
  clearAround(ctx, H.door, H.fz + 4, 4);
  const snow = K.flakes(7000, [H.door - 8, H.door + 8, 0, 6, H.fz, H.fz + 9], 0.045);
  // v3 (Harish 19:57 UTC clip 4 F11: 'come from a long wide shot and lock with the F47 frame'): a fast glide in from the street
  // (whole house + yard + roofs) that settles exactly on the old F47 framing, then holds it with a tiny drift
  const { THREE, camera } = ctx, LOCK = new THREE.Vector3(H.door + 0.135, 1.75, H.fz + 4.12), WIDE = new THREE.Vector3(H.door + 1.2, 4.2, H.fz + 15.5), LK = new THREE.Vector3(H.door, 1.49, hz), LW = new THREE.Vector3(H.door, 2.6, hz);
  return (f, t) => { const k = Math.min(1, f / 47), e = 1 - Math.pow(1 - k, 3), drift = Math.max(0, f - 47) * 0.004;
    camera.position.lerpVectors(WIDE, LOCK, e); camera.position.z -= drift; camera.lookAt(LW.clone().lerp(LK, e)); camera.fov = 58; camera.updateProjectionMatrix(); ctx.focus(camera.position.distanceTo(LK)); jake.setFace(faceAt(FJ, t)); mom.setFace(faceAt(FM, t)); mia.setFace(faceAt(FA, t)); snow.at(-0.9 * t); };
};
// C5 = shot 5 (13.4-18.3): steady track along a wall lined with steel grab bars, ending on Mia hanging from one (learns to hold on first)
// Harish 14:04 fixes: real handles, nothing through the kids or the house (row ends well before the porch; Jake stands clear of it)
CLIPS5[5] = async (ctx) => {
  const { CAST } = ctx, K = kit(ctx), S = SEC(ctx), H = house(ctx, 7), { s5_jake: jake, s5_mia: mia } = CAST; CAST.s5_mom.root.visible = false;
  const HY = 0.95, xs = []; for (let x = H.endL + 0.8; x < H.door - 3.0; x += 0.85) { xs.push(x); handleAt(ctx, x, HY, H.fz); }
  const mx = xs[xs.length - 1], jx = mx + 0.95;
  // Mia, back to the wall, reaches out sideways and grips the grab bar beside her (like Jake in C1), feet on the snow
  mia.place(mx - 0.5, H.fz + 0.36, 0.35, 0); const MG = gripTo(ctx, mia, 'LeftArm', { Torso: [0, 0, -0.06], Head: [-0.1, -0.2, 0], LeftArm: [0, 0, 0.6], RightArm: [0.05, 0, -0.12], LeftLeg: [0, 0, 0.05], RightLeg: [0, 0, -0.05] }, new ctx.THREE.Vector3(mx, HY - 0.06, H.fz + 0.08), { lo: 0, hi: 1.6 });   /* v3: her hand really closes on the bar */
  jake.place(jx, H.fz + 1.0, -0.5, 0); const PJ = [[0, { Head: [0, 0.4, 0], LeftArm: [-0.4, 0, 0.1], RightArm: [-0.9, 0, -0.2] }], [wt('hold', 15), { Head: [0, 0.5, 0], LeftArm: [-0.4, 0, 0.1], RightArm: [-1.5, 0, -0.35] }]];
  const FM = [[0, 'smile_open'], [wt('hold', 15), 'laugh']], FJ = [[0, 'content'], [wt('walk', 15), 'smile_open']];
  clearAround(ctx, (xs[0] + jx) / 2, H.fz + 2.5, 7);
  const snow = K.flakes(7000, [xs[0] - 4, jx + 6, 0, 6, H.fz, H.fz + 8], 0.045);
  const cam = K.path([[xs[0] - 1.0, 1.45, H.fz + 2.2], [mx - 0.5, 1.55, H.fz + 4.0]], [[xs[0] + 1.4, 1.3, H.fz], [mx + 0.45, 1.15, H.fz + 0.5]]);
  // v3 (Harish clip 5 F135: 'the camera should rise up for a top view and come down'): from F95 a fast crane straight up over the two
  // of them to a top view, then back down to eye level by the end of the clip
  const mp = mia.root.position.clone(), up = new ctx.THREE.Vector3();
  /* v4 (Harish clip 5 F75: 'she should walk and grab the handles'): Mia side-steps along the wall from handle to handle: her hand lets go,
     reaches to the next bar and closes on it, then her body steps over under it (small step bob, legs alternate). The arm angle is solved
     every frame so the hand is ON the bar whenever it holds one. Ends on the last bar at 'hold', as before. */
  const BW = xs.slice(-4), MBASE = { Torso: [0, 0, -0.06], Head: [-0.1, -0.2, 0], RightArm: [0.05, 0, -0.12] }, tA5 = ctx.CLIP.t0 + 0.25, tB5 = wt('hold', 15) - 0.15;
  const GT = new ctx.THREE.Vector3(), HP = new ctx.THREE.Vector3(), myY = mia.root.position.y, myZ = mia.root.position.z, sm = v => v * v * (3 - 2 * v);
  const miaWalk = tt => { const nb = BW.length; let bx, tx, ty = HY - 0.06, step = 0;
    if (tt <= tA5) { bx = BW[0]; tx = BW[0]; } else if (tt >= tB5) { bx = BW[nb - 1]; tx = BW[nb - 1]; }
    else { const g = (tt - tA5) / (tB5 - tA5) * (nb - 1), i = Math.min(nb - 2, Math.floor(g)), s2 = g - i;
      if (s2 < 0.32) { const r = s2 / 0.32; bx = BW[i]; tx = BW[i] + (BW[i + 1] - BW[i]) * sm(r); ty += 0.14 * Math.sin(PI * r); }
      else { const r = (s2 - 0.32) / 0.68; bx = BW[i] + (BW[i + 1] - BW[i]) * sm(r); tx = BW[i + 1]; step = Math.sin(PI * r); } }
    mia.root.position.set(bx - 0.62, myY + 0.035 * step, myZ); GT.set(tx, ty, H.fz + 0.08);
    let best = null, bd = 1e9; for (let a2 = -0.2; a2 <= 1.7; a2 += 0.03) { const P = { ...MBASE, LeftArm: [0, 0, a2], LeftLeg: [0, 0, 0.05 + 0.22 * step], RightLeg: [0, 0, -0.05 - 0.12 * step] }; mia.applyPose(P); mia.root.updateMatrixWorld(true);
      mia.p.LeftArm.localToWorld(HP.set(0, -0.62, 0)); const d = HP.distanceTo(GT); if (d < bd) { bd = d; best = P; } }
    mia.applyPose(best); };
  /* v3 check: anything standing between the top-view lens and the two kids (porch post, sill) steps aside while we are up there */
  const OCC = []; { const T = ctx.THREE, mxs = (mia.root.position.x + jake.root.position.x) / 2, U = new T.Vector3(mxs, 10.5, mp.z + 3.2), R = new T.Raycaster(), d = new T.Vector3();
    ctx.scene.updateMatrixWorld(true); const isChar = o => { for (let q = o; q; q = q.parent) if (q === mia.root || q === jake.root) return true; return false; };
    for (const c of [mia, jake]) for (const pn of ['Head', 'Torso', 'LeftLeg', 'RightArm', 'LeftArm']) { const w = new T.Vector3(); c.p[pn].getWorldPosition(w); d.subVectors(w, U); const L = d.length(); R.set(U, d.normalize()); R.far = L - 0.35;
      for (const h of R.intersectObjects(ctx.scene.children, true)) if (h.object.isMesh && h.object.visible && !isChar(h.object) && !OCC.includes(h.object)) OCC.push(h.object); } }
  return (f, t) => { cam(S.u(t), 56); miaWalk(t); { const c = ctx.camera, mxx = mia.root.position.x; c.position.set(mxx + 0.75 + 0.2 * S.u(t), 1.5, H.fz + 3.8 - 0.3 * S.u(t)); c.lookAt(mxx + 0.32, 1.05, H.fz + 0.3); }   /* v4: we travel with her */
    if (f >= 95) { const k1 = Math.min(1, (f - 95) / 25), k2 = Math.max(0, Math.min(1, (f - 122) / 24)), e1 = k1 * k1 * (3 - 2 * k1), e2 = k2 * k2 * (3 - 2 * k2), a = e1 * (1 - e2);
      const c = ctx.camera, mx2 = (mia.root.position.x + jake.root.position.x) / 2; up.set(mx2, 10.5, mp.z + 3.2); c.position.lerp(up, a); c.position.y = Math.max(c.position.y, 1.2);
      c.lookAt(mx2, 1.0 - a * 0.6, mp.z + 0.45 + a * 0.3); }
    for (const o of OCC) o.visible = !(f >= 100 && f <= 142);
    miaWalk(t);
    if (t >= wt('hold', 15)) laughFace(mia, t); else mia.setFace(faceAt(FM, t)); jake.setFace(faceAt(FJ, t)); jake.applyPose(poseAt(PJ, t)); snow.at(-0.9 * t); };
};
// C6 = shots 6-7 (18.3-23.8): flashback, cooler grade. Two years ago: the world upside down, Dad hangs UP from a wall handle;
// on "enough" his hand slips and he falls up into the sky. Low camera, steady tilt up after him.
CLIPS5[6] = async (ctx) => {
  const { THREE, CAST, PI, grade } = ctx, K = kit(ctx), S = SEC(ctx), H = house(ctx, 33);
  for (const n of ['s5_jake', 's5_mia', 's5_mom']) CAST[n].root.visible = false;
  grade.uniforms.saturation.value = 0.55; grade.uniforms.shadowTint.value.set(0.85, 0.95, 1.18); grade.uniforms.highTint.value.set(0.95, 1.0, 1.08);
  const dad = await ctx.cast('s5_dad', 0, 0, 0, 'shocked', {});
  const hx = H.endL, hy = 1.4, hz = H.fz + 0.07;   // the house's own end grab bar (no second copy on top of it = no flicker)
  const hang = { Torso: [0, 0, 0], Head: [0.35, 0, 0], RightArm: [PI - 0.05, 0, 0.05], LeftArm: [0.3, 0, 0.5], LeftLeg: [0.15, 0, 0.1], RightLeg: [-0.1, 0, -0.1] };
  const flail = { Torso: [0.1, 0, 0], Head: [0.5, 0, 0], RightArm: [PI - 0.6, 0, 0.5], LeftArm: [PI - 0.7, 0, -0.5], LeftLeg: [0.4, 0, 0.2], RightLeg: [-0.3, 0, -0.2] };
  const tSlip = wt('enough'), hand = new THREE.Vector3();
  dad.root.rotation.set(0, 0, PI); dad.root.position.set(hx, 3.6, hz + 0.3); dad.applyPose(hang); dad.root.updateMatrixWorld(true);
  dad.p.RightArm.localToWorld(hand.set(0, -0.62, 0.02)); const P0 = dad.root.position.clone().add(new THREE.Vector3(hx, hy, hz).sub(hand));
  const PD = [[0, hang], [tSlip, flail]], FD = [[0, 'frown'], [wt('hold', 19), 'gasp'], [tSlip, 'terrified_tear']];
  clearAround(ctx, hx, H.fz + 3, 5);
  const snow = K.flakes(9000, [hx - 10, hx + 10, 0, 40, H.fz - 2, H.fz + 12], 0.05);
  // Harish 14:04: Dad CENTRED, from a wide long shot pushing in to a close shot; after the slip we tilt up with him, still centred
  const cx = P0.x, camP = K.path([[cx, 1.3, H.fz + 9.0], [cx, 1.55, H.fz + 5.2], [cx, 1.7, H.fz + 3.4]], [[cx, 2.2, hz], [cx, 2.3, hz], [cx, 2.4, hz]]);
  const ctr = new THREE.Vector3(), tSlipU = (tSlip - ctx.CLIP.t0) / (ctx.CLIP.t1 - ctx.CLIP.t0);
  // v3 (Harish clip 6: 'from F61 go for a long wide shot, the camera showing upside ... at F112 he goes through the roof, fix that ... zoom in
  // a little close up for F157'): F0-61 the push-in as before; F61-100 a steady pull back + down into a low wide shot looking UP at the house
  // and the sky; when he falls up he first drifts OUT from the wall (clears the eave + snow lip by > 1 m); F148-160 a push of the lens to a close-up.
  const cam = ctx.camera, A = new THREE.Vector3(), Wd = new THREE.Vector3(cx + 1.5, 0.7, H.fz + 13.5);
  return (f, t) => { const d = Math.max(0, t - tSlip), y = 3.2 * d * d * 0.5 + 0.8 * d, out = 1.9 * (1 - Math.exp(-d * 2.2));
    dad.root.position.set(P0.x + d * 0.3, P0.y + y, P0.z + out); dad.root.rotation.set(d * 0.25, 0, PI + d * 0.2); dad.applyPose(poseAt(PD, t)); dad.setFace(faceAt(FD, t));
    dad.root.updateMatrixWorld(true); new THREE.Box3().setFromObject(dad.p.Torso).getCenter(ctr);
    if (f <= 61) { camP(Math.min(f / 61, 1), 46); }
    else { camP(1, 46); A.copy(cam.position); const k = Math.min(1, (f - 61) / 39); cam.position.lerpVectors(A, Wd, k * k * (3 - 2 * k));
      const z = Math.max(0, Math.min(1, (f - 144) / 12)); cam.fov = 46 + 12 * Math.min(1, (f - 61) / 39) - 46 * z * z * (3 - 2 * z); cam.updateProjectionMatrix(); }
    ctr.x = cx + (ctr.x - cx) * 0.5; cam.lookAt(ctr.x, ctr.y - 0.25 * Math.min(1, d), ctr.z); ctx.focus(cam.position.distanceTo(ctr));
    snow.at(1.2 * (t - 18.3)); };
};
// C7 = shot 8 (23.8-27.0): our living room, a slow steady arc round the three of us on the couch
CLIPS5[7] = async (ctx) => {
  const { CAST } = ctx, K = kit(ctx), S = SEC(ctx), { s5_jake: jake, s5_mia: mia, s5_mom: mom } = CAST;
  const FJ = [[0, 'sad_tear']], FM = [[0, 'frown'], [wt('mom', 24.5), 'content']], FA = [[0, 'side_glance'], [wt('mia', 26), 'smile_open']];
  // v3 (Harish clip 7 F82: 'go for a full 180-degree camera motion'): one constant-speed half circle round the couch, from its left end,
  // across the front, to its right end (radius 2.9 m, never behind the couch / through a wall)
  const C = new ctx.THREE.Vector3(0.6, 1.05, 2.05), cam = ctx.camera;
  return (f, t) => { const u = S.u(t), a = -PI / 2 + PI * u; cam.position.set(Math.min(3.95, C.x + 3.6 * Math.sin(a)), 2.55, C.z - 3.1 * Math.cos(a));
    cam.position.z = Math.min(cam.position.z, 2.7); cam.lookAt(C.x, 0.95, C.z); cam.fov = 62; cam.updateProjectionMatrix(); ctx.focus(2.9); jake.setFace(faceAt(FJ, t)); mom.setFace(faceAt(FM, t)); mia.setFace(faceAt(FA, t)); };
};
// C8 = shot 9 (27.0-30.2): Mia's room, steady dolly from her shelf of globes back to her
CLIPS5[8] = async (ctx) => {
  const { CAST } = ctx, K = kit(ctx), S = SEC(ctx), mia = CAST.s5_mia;
  const F = [[0, 'content'], [wt('loves'), 'laugh'], [wt('shelf'), 'smile_open']];
  const cam = K.path([[-1.75, 1.72, -1.35], [-1.45, 1.74, 0.85], [1.35, 1.72, 2.3]], [[-1.15, 1.62, -2.75], [-0.4, 1.15, -1.9], [0.2, 0.78, -1.5]]);
  return (f, t) => { cam(S.u(t), 58); mia.setFace(faceAt(F, t)); };
};
// C9 = shot 10a (30.2-32.5): steady push into the favourite globe in her hands
CLIPS5[9] = async (ctx) => {
  const { THREE, CAST } = ctx, K = kit(ctx), S = SEC(ctx), mia = CAST.s5_mia, fav = globalThis.MIAR.fav;
  // v3 (Harish clip 9 F11: the globe must really be IN her hands): both arms forward, the globe's base resting on her two palms
  mia.applyPose({ Torso: [0, 0, 0], Head: [0.12, 0, 0], LeftArm: [-1.05, 0, -0.32], RightArm: [-1.05, 0, 0.32] }); mia.root.updateMatrixWorld(true);
  const hl = mia.p.LeftArm.localToWorld(new THREE.Vector3(0, -0.6, 0)), hr = mia.p.RightArm.localToWorld(new THREE.Vector3(0, -0.6, 0));
  fav.position.copy(hl).add(hr).multiplyScalar(0.5); fav.position.y += 0.02; fav.parent && fav.parent.updateMatrixWorld(true);
  const g = fav.position, c = [g.x, g.y + 0.14, g.z];
  const F = [[0, 'smile_open']]; mia.setFace('smile_open');
  // end on the globe from slightly above (her face stays out of a giant close-up, Harish's rule)
  const cam = K.path([[g.x + 0.9, g.y + 0.62, g.z + 1.55], [g.x + 0.45, g.y + 0.55, g.z + 1.1]], [[g.x - 0.25, g.y + 0.45, g.z - 0.4], [g.x, g.y + 0.2, g.z]]);   /* v3 check: end waist-up, no giant face */
  return (f, t) => { cam(S.u(t), 56); mia.setFace(faceAt(F, t)); };
};
// C10 = shot 10b (32.5-36.0): inside the globe: the tiny town, push in to the tiny red car outside our tiny house
CLIPS5[10] = async (ctx) => {
  const K = kit(ctx), S = SEC(ctx);
  // v3 (Harish clip 10 F98: 'it is going past through the wall'): the glide now comes down the GAP between two houses onto the little road
  const cam = K.path([[0.15, 1.15, 3.9], [0.15, 0.62, 2.1], [0.15, 0.3, 0.5]], [[0.1, 0.55, 0], [0.15, 0.25, -0.2], [0.17, 0.14, -0.35]]);
  return (f, t) => { cam(S.u(t), 48); };
};
// night in Mia's room: lamps low, moonlight through the window
function miaNight(ctx) { const { renderer, sun, hemi } = ctx; renderer.toneMappingExposure = 1.2; hemi.intensity = 0.22; sun.intensity = 1.2; sun.color.setHex(0x8fa8e8);
  globalThis.KEY.intensity = 22; globalThis.KEY.color.setHex(0xffc890); }
// C11 = shot 11 (36.0-41.3): night, Mia shakes the globe before bed; slow steady orbit; snow swirls in the globe
CLIPS5[11] = async (ctx) => {
  const { THREE, CAST } = ctx, K = kit(ctx), S = SEC(ctx), mia = CAST.s5_mia, fav = globalThis.MIAR.fav, g0 = fav.position.clone(); miaNight(ctx);
  const N = 160, gg = new THREE.BufferGeometry(), pp = new Float32Array(N * 3); gg.setAttribute('position', new THREE.BufferAttribute(pp, 3));
  const swirl = new THREE.Points(gg, new THREE.PointsMaterial({ color: 0xffffff, size: 0.012 })); swirl.frustumCulled = false; fav.add(swirl);
  const base = { Torso: [0, 0, 0], Head: [0.1, 0, 0], LeftArm: [-1.1, 0, -0.2], RightArm: [-1.1, 0, 0.2] };
  const F = [[0, 'content'], [wt('shakes', 37)], [wt('shakes', 37), 'smile_open'], [wt('little', 39), 'laugh'], [wt('says', 40), 'smile_open']].filter(k => k.length === 2);
  const tS = wt('shakes', 37), tE = wt('says', 40);
  const cam = K.path([[1.55, 1.6, 1.4], [0.9, 1.6, 2.0], [0.0, 1.6, 2.2]], [[-0.1, 1.05, -1.1], [-0.1, 1.05, -1.1], [-0.15, 1.05, -1.1]]);
  return (f, t) => { cam(S.u(t), 54);
    const on = t > tS - 0.3 && t < tE ? 1 : 0, s = Math.sin(t * 2 * Math.PI * 3.2) * on;
    fav.position.set(g0.x, g0.y + 0.05 * s, g0.z); mia.applyPose({ ...base, LeftArm: [-1.1 - 0.07 * s, 0, -0.2], RightArm: [-1.1 - 0.07 * s, 0, 0.2], Torso: [0.02 * s, 0, 0] }); if (t >= wt('little', 39) && t < wt('says', 40)) laughFace(mia, t); else mia.setFace(faceAt(F, t));
    const k = Math.max(0, t - tS + 0.3); for (let i = 0; i < N; i++) { const a = i * 2.4 + k * (1.5 + (i % 7) * 0.2), r = 0.04 + (i % 13) * 0.011, fall = Math.max(0, t - tE) * 0.04;
      pp[i * 3] = Math.cos(a) * r; pp[i * 3 + 1] = Math.max(0.1, 0.13 + ((i * 0.37) % 0.18) + 0.03 * Math.sin(a * 1.3) - fall); pp[i * 3 + 2] = Math.sin(a) * r; } gg.attributes.position.needsUpdate = true; };
};
// C12 = shot 12 (41.3-43.8): over Mia's shoulder to Jake in the doorway: "I tell her not to" (frown), "weird feeling" (squint)
CLIPS5[12] = async (ctx) => {
  const { CAST } = ctx, K = kit(ctx), S = SEC(ctx), mia = CAST.s5_mia; miaNight(ctx);
  const jake = await ctx.cast('s5_jake', 1.7, 1.6, -2.5, 'frown', { Head: [0.05, 0.1, 0], LeftArm: [0, 0, 0.08], RightArm: [-0.35, 0, -0.1] });
  mia.applyPose({ Head: [0.1, 0.3, 0], LeftArm: [-1.1, 0, -0.2], RightArm: [-1.1, 0, 0.2] });
  globalThis.KEY.position.set(0.2, 3.0, -1.4); globalThis.KEY.target.position.set(1.7, 1.2, 1.6);
  const F = [[0, 'frown'], [wt('weird', 42), 'squint']];
  const cam = K.path([[-1.25, 1.62, -1.95], [-1.1, 1.6, -1.7]], [[1.6, 1.4, 1.5], [1.65, 1.4, 1.55]]);
  return (f, t) => { cam(S.u(t), 50); jake.setFace(faceAt(F, t)); };
};

// ===== part 2 (43.8 - 68.5 s): the street gets worse, the biggest shake, we fall into the sky =====
const hideKids = (ctx) => { for (const n of ['s5_jake', 's5_mia', 's5_mom']) ctx.CAST[n] && (ctx.CAST[n].root.visible = false); };
// rock every house a little (the town shakes): a = 0..1
function rockHouses(ctx, a, t) { for (const [x, sd] of ctx.HOUSES) { const k = x * 0.37 + sd, r = a * 0.018 * Math.sin(t * 9 + k); ctx.HG[x + ',' + sd].rotation.z = r; ctx.HX[x + ',' + sd].rotation.z = r; } }
// dusk: low orange sun, the sky dimmed, windows and lamps glowing
function streetDusk(ctx) { const { scene, sun, hemi, renderer } = ctx; scene.backgroundIntensity = 0.42; scene.environmentIntensity = 0.32; sun.color.setHex(0xff9a5c); sun.intensity = 1.5;
  hemi.intensity = 0.25; hemi.color.setHex(0x8a90c0); renderer.toneMappingExposure = 0.95; scene.fog.color.setHex(0x6a6a88); }
// night: dark starry sky with a moon, cold moonlight, lit windows, porch and street lamps
function streetNight(ctx) { const { THREE, scene, sun, hemi, renderer } = ctx;
  const c = document.createElement('canvas'); c.width = 4096; c.height = 2048; const x = c.getContext('2d'); const g = x.createLinearGradient(0, 0, 0, 1024);
  g.addColorStop(0, '#04070f'); g.addColorStop(0.75, '#0c1426'); g.addColorStop(1, '#1b2540'); x.fillStyle = g; x.fillRect(0, 0, 4096, 1024); x.fillStyle = '#1b2540'; x.fillRect(0, 1024, 4096, 1024);
  let sd = 11; const r = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 5200; i++) { const px = r() * 4096, py = Math.pow(r(), 1.4) * 900, b = r(); x.fillStyle = `rgba(${220 + b * 35},${225 + b * 30},255,${0.25 + b * 0.75})`; const s = b > 0.97 ? 2.6 : b > 0.85 ? 1.7 : 1.1; x.fillRect(px, py, s, s); }
  const mg = x.createRadialGradient(1300, 330, 0, 1300, 330, 46); mg.addColorStop(0, '#fbfbf4'); mg.addColorStop(0.85, '#e9ebe6'); mg.addColorStop(1, 'rgba(233,235,230,0)'); x.fillStyle = mg; x.beginPath(); x.arc(1300, 330, 46, 0, 7); x.fill();
  const t = new THREE.CanvasTexture(c); t.mapping = THREE.EquirectangularReflectionMapping; t.colorSpace = THREE.SRGBColorSpace; scene.background = t; scene.backgroundIntensity = 1;
  scene.environmentIntensity = 0.1; sun.color.setHex(0x9fb6ff); sun.intensity = 0.7; hemi.intensity = 0.16; hemi.color.setHex(0x6a7fae); hemi.groundColor.setHex(0x1a1f2a);
  renderer.toneMappingExposure = 1.1; scene.fog.color.setHex(0x0f1626); scene.fog.near = 50; scene.fog.far = 300; }
// snow puffing off the roofs (a burst after each jolt), fades as it rises
function roofPuff(ctx, n = 1600) { const { THREE } = ctx, g = new THREE.BufferGeometry(), p = new Float32Array(n * 3), B = [];
  for (let i = 0; i < n; i++) { const hs = ctx.HOUSES[i % ctx.HOUSES.length]; B.push([hs[0] + (Math.random() - 0.5) * hs[3], ctx.HH[hs[0] + ',' + hs[1]] + 1.2 + Math.random() * 1.4, hs[1] * 13.5 + (Math.random() - 0.5) * 8, 0.5 + Math.random()]); }
  g.setAttribute('position', new THREE.BufferAttribute(p, 3)); const m = new THREE.PointsMaterial({ color: 0xf4f7ff, size: 0.12, transparent: true, depthWrite: false, opacity: 0 }); const pts = new THREE.Points(g, m); pts.frustumCulled = false; ctx.scene.add(pts);
  pts.at = (k) => { m.opacity = k < 0 ? 0 : Math.max(0, 0.9 - k * 0.6); for (let i = 0; i < n; i++) { const b = B[i], e = Math.max(0, k); p[i * 3] = b[0] + Math.sin(i) * e * 0.8; p[i * 3 + 1] = b[1] + e * b[3] * 1.2; p[i * 3 + 2] = b[2] + Math.cos(i) * e * 0.8; } g.attributes.position.needsUpdate = true; };
  return pts; }
// C13 = shot 13 (43.8-47.7): day, drone down the street; the town jolts on "Every day" and harder on "twice"
CLIPS5[13] = async (ctx) => {
  const { camera } = ctx, K = kit(ctx), S = SEC(ctx); hideKids(ctx); globalThis.CAR.visible = true;
  globalThis.STREET.scale.z = 0.86;   /* v3 (Harish clip 13: 'get the houses a little closer, 5-10%, reduce the road size'): the whole street 14% narrower in this drone shot */
  const snow = K.flakes(16000, [-60, 40, 0, 30, -25, 25], 0.06), tA = wt('every', 45.5), tB = wt('twice', 46), pA = roofPuff(ctx), pB = roofPuff(ctx);
  const cam = K.path([[30, 13, 3.5], [6, 11.5, 2.5]], [[-20, 0.5, -0.5], [-44, 0.5, -0.5]]);
  return (f, t) => { cam(S.u(t), 54); const a = jolt(t, tA) * 0.6 + jolt(t, tB); shakeCam(camera, a, t); rockHouses(ctx, a * 0.7, t); pA.at(t - tA); pB.at(t - tB); snow.at(-0.9 * t); };
};
// C14 = shots 14 (47.7-53.2): dusk; a slow steady push on one of the empty houses: every light on, nobody inside, a sled left in the snow
function interiorTex(THREE, k) { const c = document.createElement('canvas'); c.width = 256; c.height = 272; const x = c.getContext('2d');
  const g = x.createLinearGradient(0, 0, 0, 272); g.addColorStop(0, ['#f6d6a0', '#f2c890', '#f7dcb0'][k % 3]); g.addColorStop(1, '#c8955a'); x.fillStyle = g; x.fillRect(0, 0, 256, 272);
  x.fillStyle = 'rgba(120,80,50,0.55)'; x.fillRect(0, 200, 256, 72);                                   // floor
  if (k % 3 === 0) { x.fillStyle = '#7a5a48'; x.fillRect(30, 150, 120, 60); x.fillRect(30, 120, 22, 90); x.fillRect(128, 120, 22, 90); }   // empty armchair
  if (k % 3 === 1) { x.fillStyle = '#5a4030'; x.fillRect(60, 170, 140, 14); x.fillRect(70, 184, 10, 30); x.fillRect(180, 184, 10, 30); x.fillStyle = '#e8e0d0'; x.fillRect(110, 150, 30, 20); }   // a table, a mug
  if (k % 3 === 2) { x.fillStyle = '#2a2a30'; x.fillRect(70, 110, 120, 70); x.fillStyle = '#8fb8e8'; x.fillRect(76, 116, 108, 58); }   // a TV left on
  x.fillStyle = '#fff4d8'; x.beginPath(); x.moveTo(205, 60); x.lineTo(240, 60); x.lineTo(232, 90); x.lineTo(213, 90); x.fill(); x.fillStyle = '#4a3a2a'; x.fillRect(220, 90, 5, 110);   // floor lamp
  x.fillStyle = 'rgba(255,255,255,0.18)'; x.fillRect(0, 0, 26, 272); x.fillRect(230, 0, 26, 272);   // curtains
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return new THREE.MeshStandardMaterial({ color: 0xffffff, map: t, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: 1.1, roughness: 0.4 }); }
CLIPS5[14] = async (ctx) => {
  const { THREE } = ctx, K = kit(ctx), S = SEC(ctx), H = house(ctx, 20); hideKids(ctx); streetDusk(ctx);
  let k = 0; H.hg.traverse(o => { if (o.isMesh && o.geometry.parameters && o.geometry.parameters.width === 1.5 && o.geometry.parameters.height === 1.6) o.material = globalThis.INTERIOR(k++); });   /* v3: the parallax room windows (was a flat painted picture) */
  // the front door left open a crack is not possible on the solid wall: instead a kid's red sled abandoned in the untouched snow of the yard
  const sled = new THREE.Group(); sled.position.set(H.x - 2.2, 0.32, H.fz + 2.4); sled.rotation.y = 0.5; ctx.scene.add(sled);
  ctx.rbox(sled, [1.0, 0.08, 0.5], [0, 0, 0], ctx.std(0xc0262d, 0.4), 0.04); ctx.rbox(sled, [0.12, 0.16, 0.5], [0.48, 0.06, 0], ctx.std(0xc0262d, 0.4), 0.05);
  ctx.rbox(sled, [0.9, 0.03, 0.4], [-0.04, 0.06, 0], ctx.snowRoof, 0.015);
  clearAround(ctx, H.x, H.fz + 6, 9);
  const snow = K.flakes(9000, [H.x - 10, H.x + 10, 0, 9, H.fz, H.fz + 14], 0.05);
  /* v4 (Harish: 'clip 14 shows just the house for a long time'): one faster wide->close move: from down the empty street (other lit houses),
     across the yard past the abandoned sled, right up to a lit window of the empty room */
  const cam = K.path([[H.x + 8.5, 2.6, H.fz + 15], [H.x + 3.0, 2.0, H.fz + 8.5], [H.x + 0.4, 2.2, H.fz + 5.0]], [[H.x - 4, 2.0, H.fz - 2], [H.x - 1.2, 1.6, H.fz + 1.5], [H.x - 0.9, 2.1, H.fz]]);
  return (f, t) => { cam(S.u(t) * 0.78, 54); snow.at(-0.7 * t); };
};
// C15 = shot 15 (53.2-56.1): night. A steady crane up over our street; on "shake" the biggest shake ever: houses rock, snow lifts off the ground
CLIPS5[15] = async (ctx) => {
  const { camera } = ctx, K = kit(ctx), S = SEC(ctx); hideKids(ctx); streetNight(ctx);
  const tS = wt('shake', 54), snow = K.flakes(16000, [-40, 25, 0, 30, -22, 22], 0.06), pA = roofPuff(ctx, 2400);
  const cam = K.path([[4, 1.7, 3.0], [8, 7.5, 4.2]], [[-12, 2.6, -4], [-26, 2.0, -1]]);
  return (f, t) => { cam(S.u(t), 58); const a = t < tS ? 0 : Math.min(1, (t - tS) / 0.25) * (0.8 + 0.2 * Math.sin(t * 3)); shakeCam(camera, a, t); rockHouses(ctx, a, t); pA.at((t - tS) * 0.8);
    snow.at(-0.9 * t + Math.max(0, t - tS) * 3.2); };
};
// the porch at night: Mom on the side railing, Jake on the door lever, Mia at the front post with her snow globe (shots 16-18)
function porchNight(ctx) { const { CAST } = ctx, H = house(ctx, -6), { s5_jake: jake, s5_mia: mia, s5_mom: mom } = CAST; streetNight(ctx);
  globalThis.FACEKEY.i = 2.2; const dx = H.door, fz = H.fz; mom.place(dx - 0.62, fz + 0.95, 0, 0.3); jake.place(dx + 0.325 + 0.98, fz + 0.5, 0, 0.3); mia.place(dx + 1.6 - 0.93, fz + 1.72, 0, 0.3);
  clearAround(ctx, dx, fz + 4, 5); hideFence(ctx, H, dx - 5, dx + 5);
  const gl = ctx.globe(99); gl.scale.setScalar(0.75); ctx.scene.add(gl);
  // a cool moon fill + the porch lantern keep the three faces readable at night (no black frames)
  const { THREE } = ctx, fill = new THREE.SpotLight(0xc8d6ff, 9, 12, 0.6, 0.9, 2); fill.position.set(dx + 1.5, 2.6, fz + 6); fill.target.position.set(dx + 0.2, 1.3, fz + 1); ctx.scene.add(fill, fill.target);
  return { H, dx, fz, jake, mia, mom, gl }; }
const V3 = (THREE, x, y, z) => new THREE.Vector3(x, y, z);
function holdGlobe(ctx, mia, gl, out = 0) { mia.root.updateMatrixWorld(true); const h = mia.p.RightArm.localToWorld(V3(ctx.THREE, 0, -0.66, 0.05)); gl.position.set(h.x, h.y - 0.16 + out, h.z); }
const MIA_POST = { Torso: [0, 0, 0], Head: [-0.1, 0, 0], LeftArm: [0, 0, 1.12], RightArm: [-0.75, 0, -0.1], LeftLeg: [0, 0, 0.05], RightLeg: [0, 0, -0.05] };
// C16 = shot 16 (56.1-59.9): "The ground tilted. Mom grabbed the railing. I grabbed the door." Steady track from Mom to Jake, the frame tilts
CLIPS5[16] = async (ctx) => {
  const { THREE, camera } = ctx, K = kit(ctx), S = SEC(ctx), { dx, fz, jake, mia, mom, gl } = porchNight(ctx);
  const tT = wt('tilted'), tM = wt('grabbed', 57), tJ = wt('grabbed', 58.5);
  const flail = { Torso: [0.08, 0, 0], Head: [-0.2, 0, 0], LeftArm: [-0.6, 0, 0.9], RightArm: [-0.6, 0, -0.9] };
  const PM = [[0, flail], [tM, { Torso: [0, 0, -0.05], Head: [-0.1, 0.3, 0], RightArm: [0, 0, -1.0], LeftArm: [-0.5, 0, 0.5], LeftLeg: [0, 0, 0.1], RightLeg: [0, 0, -0.05] }]];
  const PJ = [[0, flail], [tJ, { Torso: [0, 0, 0.05], Head: [-0.1, -0.3, 0], RightArm: [0, 0, -1.22], LeftArm: [-0.4, 0, 0.6], LeftLeg: [0, 0, 0.05], RightLeg: [0, 0, -0.1] }]];
  mia.applyPose(MIA_POST); mia.setFace('terrified_tear');
  // v3 (Harish clip 16 F110: 'not grabbing the door properly, his right hand is going through something'): Jake turns a little toward
  // the door and his right hand is solved onto the lever itself, in front of the casing
  jake.place(dx + 1.25, fz + 0.5, -0.45, 0.3); PJ[1][1] = gripTo(ctx, jake, 'RightArm', PJ[1][1], new THREE.Vector3(dx + 0.37, 1.31, fz + 0.12), { lo: -1.6, hi: -0.1 });
  const FM = [[0, 'gasp'], [tM, 'frown']], FJ = [[0, 'squint'], [tT, 'terrified_tear'], [tJ, 'frown']];
  const snow = K.flakes(9000, [dx - 9, dx + 9, 0, 8, fz - 2, fz + 10], 0.045);
  const cam = K.path([[dx - 0.9, 1.75, fz + 5.2], [dx + 1.1, 1.75, fz + 5.0]], [[dx - 0.6, 1.3, fz + 1], [dx + 0.9, 1.3, fz + 0.9]]);
  return (f, t) => { const roll = Math.max(0, t - tT) * 0.1; cam(S.u(t), 56, null, roll); shakeCam(camera, 0.55, t);
    mom.applyPose(poseAt(PM, t)); jake.applyPose(poseAt(PJ, t)); mom.setFace(faceAt(FM, t)); jake.setFace(faceAt(FJ, t)); holdGlobe(ctx, mia, gl); snow.at(-0.6 * t + (t - 56) * 1.5); };
};
// Mia's flight: she lets go on "let" and drifts out from under the porch roof, then falls up faster (shared by C17 + C18)
const miaRise = (t, tL, tC, tB) => { if (t < tL) return [0, 0]; const s = t - tL, dz = Math.min(s, 1.2) * 0.8; let dy = 1.2 * Math.pow(Math.min(t, tC) - tL, 1.6);
  if (t > tC) dy += (t - tC) * 0.45; if (t > tB) dy += 2.6 * (t - tB) * (t - tB); return [dy, dz]; };
// C17 = shot 17 (59.9-62.9): "But Mia was reaching for her snow globe, and she let go." The globe floats up out of her hand; she reaches; she lets go
CLIPS5[17] = async (ctx) => {
  const { THREE, camera } = ctx, K = kit(ctx), S = SEC(ctx), { dx, fz, jake, mia, mom, gl } = porchNight(ctx);
  mom.applyPose({ Torso: [0, 0, -0.05], Head: [-0.1, 0.3, 0], RightArm: [0, 0, -1.0], LeftArm: [-0.5, 0, 0.5] }); mom.setFace('terrified_tear');
  jake.applyPose({ Head: [-0.2, -0.4, 0], RightArm: [0, 0, -1.22], LeftArm: [-0.4, 0, 0.6] }); jake.setFace('frown');
  const tR = wt('reaching'), tL = wt('let', 62), m0 = mia.root.position.clone();
  const PA = [[0, MIA_POST], [tR, { ...MIA_POST, Head: [-0.5, 0, 0], RightArm: [-2.75, 0, -0.04] }], [tL, { ...MIA_POST, Head: [-0.6, 0, 0], RightArm: [-2.9, 0, -0.04], LeftArm: [-2.6, 0, 0.06], LeftLeg: [0.3, 0, 0.1], RightLeg: [-0.2, 0, -0.1] }]];
  const FA = [[0, 'terrified_tear'], [tR, 'gasp'], [tL, 'cry_open']];
  const snow = K.flakes(9000, [dx - 9, dx + 9, 0, 9, fz - 2, fz + 10], 0.045);
  let g0 = null;
  const cam = K.path([[dx + 0.75, 1.55, fz + 5.4], [dx + 0.7, 1.85, fz + 4.6]], [[dx + 0.65, 1.45, fz + 1.72], [dx + 0.65, 2.0, fz + 1.9]]);
  return (f, t) => { cam(S.u(t), 56, null, 0.38); shakeCam(camera, 0.5, t);
    const [dy, dz] = miaRise(t, tL, 99, 99); mia.root.position.set(m0.x, m0.y + dy, m0.z + dz); mia.root.rotation.x = -Math.min(0.25, dy * 0.2);
    mia.applyPose(poseAt(PA, t)); mia.setFace(faceAt(FA, t));
    if (t < tR - 0.4) holdGlobe(ctx, mia, gl); else { if (!g0) g0 = gl.position.clone(); const e = t - tR + 0.4; gl.position.set(g0.x - e * 0.05, g0.y + 0.55 * e * e + 0.3 * e, g0.z + e * 0.25); gl.rotation.z = e * 0.6; }
    snow.at(-0.6 * t + (t - 56) * 1.5); };
};
// C18 = shot 18 (62.9-66.3): "I jumped and caught her ankle, and we both fell into the sky." Low in the yard looking up; we rise with them
CLIPS5[18] = async (ctx) => {
  const { THREE, camera } = ctx, K = kit(ctx), S = SEC(ctx), { dx, fz, jake, mia, mom, gl } = porchNight(ctx); gl.visible = false;
  mom.applyPose({ Torso: [0, 0, -0.05], Head: [-0.5, 0.3, 0], RightArm: [0, 0, -1.0], LeftArm: [-2.4, 0, 0.3] }); mom.setFace('cry_open');
  const tL = wt('let', 62), tJ = wt('jumped'), tC = wt('caught'), tB = wt('both', 64.5), m0 = mia.root.position.clone(), j0 = jake.root.position.clone();
  const MP = { Torso: [0, 0, 0], Head: [-0.6, 0, 0], RightArm: [-2.8, 0, -0.2], LeftArm: [-2.5, 0, 0.35], LeftLeg: [0.25, 0, 0.08], RightLeg: [-0.25, 0, -0.1] };
  const JP = [[0, { Torso: [0.15, 0, 0], Head: [-0.6, 0, 0], RightArm: [0, 0, -1.22], LeftArm: [-1.2, 0, 0.3], LeftLeg: [-0.3, 0, 0], RightLeg: [-0.3, 0, 0] }],
    [tJ, { Torso: [-0.1, 0, 0], Head: [-0.6, 0, 0], RightArm: [-2.9, 0, -0.1], LeftArm: [-2.7, 0, 0.2], LeftLeg: [0.3, 0, 0], RightLeg: [-0.2, 0, 0] }],
    [tC, { Torso: [0, 0, 0], Head: [-0.5, 0, 0], RightArm: [-PI + 0.05, 0, 0], LeftArm: [-0.6, 0, 0.7], LeftLeg: [0.2, 0, 0.1], RightLeg: [-0.15, 0, -0.1] }]];
  const FJ = [[0, 'terrified_tear'], [tJ, 'frown'], [tC, 'gasp'], [tB, 'terrified_tear']], FA = [[0, 'cry_open'], [tC, 'surprised_o'], [tB, 'terrified_tear']];
  const snow = K.flakes(9000, [dx - 9, dx + 9, 0, 14, fz - 2, fz + 12], 0.045);
  const ank = new THREE.Vector3(), hand = new THREE.Vector3(), mid = new THREE.Vector3(), cp = K.path([[dx + 0.9, 1.0, fz + 7.4], [dx + 0.9, 3.6, fz + 8.6]], [[dx, 0, fz], [dx, 0, fz]]);
  let jStart = null;
  // a cold moon key that follows the two of them up into the dark (never black frames)
  const fol = new THREE.SpotLight(0xc8d6ff, 40, 16, 0.5, 0.8, 2); ctx.scene.add(fol, fol.target);
  j0.x += 1.25;   /* v4 (Harish clip 18 F15): he starts clear of the white post, so it is never in front of / through his body */
  return (f, t) => { cp(S.u(t), 58); shakeCam(camera, 0.4, t);
    const [dy, dz] = miaRise(t, tL, tC, tB); mia.root.position.set(m0.x, m0.y + dy, m0.z + dz); mia.root.rotation.x = -0.25; mia.applyPose(MP); mia.setFace(faceAt(FA, t));
    jake.applyPose(poseAt(JP, t)); jake.setFace(faceAt(FJ, t)); mia.root.updateMatrixWorld(true); mia.p.LeftLeg.localToWorld(ank.set(0, -0.6, 0));
    if (t < tJ) jake.root.position.copy(j0);
    else { jake.root.position.set(0, 0, 0); jake.root.updateMatrixWorld(true); jake.p.RightArm.localToWorld(hand.set(0, -0.64, 0)); const want = ank.clone().sub(hand);
      if (t < tC) { const u = (t - tJ) / (tC - tJ); jStart = jStart || j0.clone(); const ux = Math.pow(u, 1.8), uz = Math.sqrt(u);   /* v4: he starts right of the post, so out toward us first, across in front of the post after */   /* v3: sideways first, out from under the porch after = never through the post */
        jake.root.position.set(jStart.x + (want.x - jStart.x) * ux, jStart.y + (want.y - jStart.y) * u + Math.sin(u * PI) * 0.5, jStart.z + (want.z - jStart.z) * uz); }
      else jake.root.position.copy(want); }
    mid.addVectors(mia.root.position, jake.root.position).multiplyScalar(0.5); mid.y += 0.9; fol.position.set(mid.x + 1.5, mid.y + 2.5, mid.z + 5); fol.target.position.copy(mid); camera.lookAt(mid.x, Math.max(1.4, mid.y), mid.z); ctx.focus(camera.position.distanceTo(mid));
    snow.at(-0.4 * t + (t - 56) * 1.5); };
};
const PI = Math.PI;
// C19 = shot 19 (66.3-68.5): "Past the rooftops. Past the clouds." From above: the two of them falling up at us, the night town shrinking, clouds rush past
CLIPS5[19] = async (ctx) => {
  const { THREE, CAST, camera, scene } = ctx, H = house(ctx, -6), { s5_jake: jake, s5_mia: mia, s5_mom: mom } = CAST; mom.root.visible = false; streetNight(ctx); scene.fog.far = 420; globalThis.FACEKEY.i = 2.2;
  const x0 = H.door + 0.6, z0 = H.fz + 3.0, MP = { Head: [-0.7, 0, 0], RightArm: [-2.8, 0, -0.2], LeftArm: [-2.5, 0, 0.35], LeftLeg: [0.25, 0, 0.08], RightLeg: [-0.25, 0, -0.1] };
  mia.applyPose(MP); mia.setFace('terrified_tear'); jake.applyPose({ Head: [-0.7, 0, 0], RightArm: [-PI + 0.05, 0, 0], LeftArm: [-0.6, 0, 0.7], LeftLeg: [0.2, 0, 0.1] }); jake.setFace('terrified_tear');
  // soft moonlit cloud puffs in a layer high above the town
  const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d');
  for (let i = 0; i < 26; i++) { const px = 30 + Math.random() * 68, py = 34 + Math.random() * 60, r = 18 + Math.random() * 26, g = x.createRadialGradient(px, py, 0, px, py, r); g.addColorStop(0, 'rgba(255,255,255,0.35)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); }
  const ct = new THREE.CanvasTexture(c), cm = new THREE.SpriteMaterial({ map: ct, color: 0x5d6a86, transparent: true, depthWrite: false, fog: false, opacity: 0.8 });
  for (let i = 0; i < 45; i++) { const s = new THREE.Sprite(cm); const sz = 14 + Math.random() * 18; s.scale.set(sz, sz * 0.7, 1); s.position.set(x0 + (Math.random() - 0.5) * 70, 42 + Math.random() * 14, z0 + (Math.random() - 0.5) * 70); scene.add(s); }
  const tC = wt('clouds', 67), Y = (t) => 9 + 24 * (t - 66.3) + 6 * (t - 66.3) * (t - 66.3), ank = new THREE.Vector3(), hand = new THREE.Vector3();
  const fol = new THREE.SpotLight(0xc8d6ff, 50, 20, 0.5, 0.8, 2); scene.add(fol, fol.target);
  return (f, t) => { const y = Y(t); mia.place(x0, z0, 0.3, y); fol.position.set(x0 + 2, y + 5, z0 + 3); fol.target.position.set(x0, y, z0); mia.root.rotation.x = -0.25; mia.root.updateMatrixWorld(true); mia.p.LeftLeg.localToWorld(ank.set(0, -0.6, 0));
    jake.place(0, 0, 0.1, 0); jake.root.updateMatrixWorld(true); jake.p.RightArm.localToWorld(hand.set(0, -0.64, 0)); jake.root.position.copy(ank.sub(hand));
    const cy = y + 6.2 - (t - 66.3) * 0.6; camera.position.set(x0 + 1.4, cy, z0 + 2.6); camera.up.set(0, 1, 0); camera.lookAt(x0, y - 3.5, z0 - 0.5); camera.fov = 62; camera.updateProjectionMatrix();
    ctx.focus(camera.position.distanceTo(mia.root.position) - 0.5); };
};

// ===== part 3 (68.5 - 141.1 s): the glass sky, the giant's room, Dad, PLEASE STOP, home, the ending =====
// a white flash in front of the lens (hides the cut where we hit the glass)
function flashPlane(ctx) { const { THREE, camera, scene } = ctx, m = new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0, depthTest: false, depthWrite: false, toneMapped: false });
  const p = new THREE.Mesh(new THREE.PlaneGeometry(6, 6), m); p.position.set(0, 0, -0.3); p.renderOrder = 999; camera.add(p); scene.add(camera); return m; }
// lie a character on the glass, face up; heading = which way the head points
function lie(c, x, z, heading, y = 0.17) { c.root.rotation.order = 'YXZ'; c.root.position.set(x, y, z); c.root.rotation.set(-PI / 2, heading, 0); }
// C20 = shot 20 (68.5-70.9): "And we hit something hard. It was glass." We slam onto the glass (white flash), they lie hurt on the frost
CLIPS5[20] = async (ctx) => {
  const { CAST, camera } = ctx, K = kit(ctx), S = SEC(ctx), jake = CAST.s5_jake, mia = CAST.s5_mia, fl = flashPlane(ctx), tH = wt('hit', 68.5);
  const F = [[0, 'hurt'], [wt('glass', 70), 'gasp']], PJ = [[0, { Head: [0, 0, 0], LeftArm: [0, 0, 0.5], RightArm: [0, 0, -0.6], LeftLeg: [0, 0, 0.15] }], [wt('glass', 70), { Head: [0.55, 0, 0], LeftArm: [0, 0, 0.5], RightArm: [0, 0, -0.6], LeftLeg: [0, 0, 0.15] }]];
  mia.applyPose({ Head: [0, 0.3, 0], LeftArm: [-0.4, 0, 0.6], RightArm: [0, 0, -0.4], RightLeg: [0.3, 0, -0.1] }); mia.setFace('cry_open');
  const cam = K.path([[0.9, 3.6, 3.7], [0.75, 3.0, 3.1]], [[0.3, 0.1, 0.9], [0.3, 0.15, 0.9]]);
  return (f, t) => { cam(S.u(t), 56); const d = Math.max(0, tH - t) * 6; lie(jake, -0.35, 1.45, 0.4, 0.17 + d); lie(mia, 0.95, 0.75, -0.5, 0.17 + d);
    jake.applyPose(poseAt(PJ, t)); jake.setFace(faceAt(F, t)); fl.opacity = t < tH ? 0 : Math.max(0, 1 - (t - tH) / 0.45); };
};
const SIT = { Head: [-0.5, 0, 0], LeftArm: [0.55, 0, 0.25], RightArm: [0.55, 0, -0.25], LeftLeg: [-PI / 2, 0, 0.05], RightLeg: [-PI / 2, 0, -0.05] };
// C21 = shot 21 (70.9-72.7): "The sky was made of glass." Low skim over the frost to the two of them sitting up, staring up
CLIPS5[21] = async (ctx) => {
  const { CAST } = ctx, K = kit(ctx), S = SEC(ctx), jake = CAST.s5_jake, mia = CAST.s5_mia;
  jake.place(-0.25, 1.4, PI + 0.3, -0.6); mia.place(0.85, 1.05, PI - 0.3, -0.6); jake.applyPose(SIT); mia.applyPose({ ...SIT, Head: [-0.6, 0, 0] });
  const FJ = [[0, 'awe_up'], [wt('glass', 71.5), 'gasp']], FA = [[0, 'surprised_o']];
  const cam = K.path([[4.6, 0.6, 1.3], [3.6, 0.72, 1.3]], [[0.3, 0.6, 1.2], [0.3, 0.7, 1.2]]);
  return (f, t) => { cam(S.u(t), 54); jake.setFace(faceAt(FJ, t)); mia.setFace(faceAt(FA, t)); };
};
// C22 = shot 22 (72.7-75.8): "on the other side, there was a bedroom. A giant one." Behind them, rise and tilt up to his room through the glass
CLIPS5[22] = async (ctx) => {
  const { THREE, CAST, camera } = ctx, jake = CAST.s5_jake, mia = CAST.s5_mia, S = SEC(ctx);
  const FJ = [[0, 'awe_up'], [wt('giant', 74.5), 'terrified_tear']], FA = [[0, 'awe_up'], [wt('giant', 74.5), 'gasp']];
  const C0 = new THREE.Vector3(0.75, 1.05, 4.0), C1 = new THREE.Vector3(1.0, 1.55, 6.3), dA = new THREE.Vector3(0.4, 1.25, 1.3).sub(C0).normalize(), dB = new THREE.Vector3(0.45, 6.0, -16).sub(C1).normalize();
  return (f, t) => { const u = S.u(t); camera.position.lerpVectors(C0, C1, u); camera.lookAt(camera.position.clone().add(aimLerp(THREE, dA, dB, u))); camera.fov = 58 + 6 * u; camera.updateProjectionMatrix();
    ctx.focus(u < 0.4 ? 3.2 : 5.2); jake.setFace(faceAt(FJ, t)); mia.setFace(faceAt(FA, t)); };
};
// ---- the giant's bedroom (normal scale: the globes are snow globes, he is a kid) ----
function shelfGlobes(R) { return R.g.children.filter(o => o.isGroup && o.children.length > 3 && o.position.z < -2.3 && o.position.z > -3.0); }
function swapGlobe(ctx, R, x, row, opts) { const y = 0.985 + row * 0.62; let best = null;
  for (const o of shelfGlobes(R)) if (o.visible && Math.abs(o.position.y - y) < 0.04 && (!best || Math.abs(o.position.x - x) < Math.abs(best.position.x - x))) best = o;
  best.visible = false; if (!opts) return best; const n = ctx.globe(7, opts); n.position.copy(best.position); n.rotation.copy(best.rotation); n.scale.copy(best.scale); R.g.add(n); return n; }
// C23 = shots 23-24 (75.8-83.3): one long steady dolly along his shelves: hundreds of towns, then cracked ones, then empty ones
// v2 (Harish: quick transitions like SensBlox, no shot drags): split in two. C23 = "Every shelf ... Hundreds of them": a steady rise back to the whole wall of towns
CLIPS5[23] = async (ctx) => {
  const { THREE } = ctx, K = kit(ctx), S = SEC(ctx), R = globalThis.BEDR; R.kid.root.visible = false; R.held.visible = false;
  const sh = new THREE.SpotLight(0xffd8b0, 14, 7, 0.9, 0.8, 2); sh.position.set(0.0, 3.3, 0.2); sh.target.position.set(0, 1.8, -2.7); ctx.scene.add(sh, sh.target);
  const cam = K.path([[0.5, 1.55, -1.45], [1.0, 2.15, 1.7]], [[-0.3, 1.6, -2.7], [-0.15, 1.95, -2.7]]);
  return (f, t) => { cam(S.u(t), 58); };
};
// C24 = "Each one with a tiny town inside. Some were cracked. Some were empty.": steady dolly along the rows, past cracked and empty globes
CLIPS5[24] = async (ctx) => {
  const { THREE } = ctx, K = kit(ctx), S = SEC(ctx), R = globalThis.BEDR; R.kid.root.visible = false; R.held.visible = false;
  const x0 = -1.4, x1 = 1.7, at = (tt) => x0 + (x1 - x0) * S.u(tt) + 0.35;
  for (const r of [1, 2]) { swapGlobe(ctx, R, at(wt('cracked')), r, { cracked: true }); swapGlobe(ctx, R, at(wt('empty', 82)), r, { empty: true }); }
  const sh = new THREE.SpotLight(0xffd8b0, 14, 6, 0.9, 0.8, 2); sh.position.set(0.0, 3.2, -0.6); sh.target.position.set(0, 1.7, -2.7); ctx.scene.add(sh, sh.target);
  const cam = K.path([[x0, 1.95, -1.55], [x1, 1.82, -1.6]], [[x0 + 0.35, 1.8, -2.7], [x1 + 0.35, 1.75, -2.7]]);
  return (f, t) => { cam(S.u(t), 56); };
};
// C25 = shot 25 (83.3-88.2): low angle up at the giant kid holding our town; "Shaking it. And smiling."
CLIPS5[25] = async (ctx) => {
  const K = kit(ctx), S = SEC(ctx), R = globalThis.BEDR, kid = R.kid, h0 = R.held.position.clone(), tS = wt('shaking'), tE = wt('smiling') - 0.1;
  const base = { Torso: [0.05, 0, 0], Head: [0.12, -0.15, 0], LeftArm: [-1.05, 0, -0.18], RightArm: [-1.05, 0, 0.18] }, F = [[0, 'smile_open'], [tS, 'laugh'], [wt('smiling'), 'creepy_in']];   /* v4: he reacts: eager grin, laughs while shaking it, then the creepy smile */
  const HL = new ctx.THREE.Vector3(), HR = new ctx.THREE.Vector3();
  const cam = K.path([[1.7, 0.75, 1.7], [1.15, 0.85, 0.95]], [[-0.45, 1.55, -1.05], [-0.48, 1.5, -1.1]]);
  return (f, t) => { cam(S.u(t), 54); const s = t > tS && t < tE ? Math.sin((t - tS) * 2 * PI * 4.5) : 0;
    R.held.position.set(h0.x + 0.05 * s, h0.y + 0.03 * Math.abs(s), h0.z); kid.applyPose({ ...base, Head: [0.12 + (t > tS && t < tE ? 0.08 : 0), -0.15 + 0.05 * s, 0], LeftArm: [-1.05 - 0.06 * s, 0, -0.18], RightArm: [-1.05 - 0.06 * s, 0, 0.18], Torso: [0.05, 0, 0.03 * s] }); kid.setFace(faceAt(F, t));
    /* v4 (Harish clip 25: 'he is not holding the globe'): the globe sits between his two hands every frame */
    kid.root.updateMatrixWorld(true); kid.p.LeftArm.localToWorld(HL.set(0, -0.62, 0)); kid.p.RightArm.localToWorld(HR.set(0, -0.62, 0)); HL.add(HR).multiplyScalar(0.5);
    if (R.held.parent) { R.held.parent.updateMatrixWorld(true); R.held.parent.worldToLocal(HL); } R.held.position.copy(HL); R.held.position.y -= 0.04; };
};
// ---- the eye at the glass ----
// C26 = shot 26 (88.2-92.6): "Then he stopped. And a huge eye came right up to the glass. Looking for us." (option B: one huge eye)
CLIPS5[26] = async (ctx) => {
  const { CAST } = ctx, K = kit(ctx), S = SEC(ctx), E = globalThis.EYEP, jake = CAST.s5_jake, mia = CAST.s5_mia, tE = wt('eye', 89), tG = wt('glass', 90.5), tL = wt('looking', 91);
  const FJ = [[0, 'squint'], [tE, 'terrified_tear']], FA = [[0, 'side_glance'], [tE, 'gasp']];
  const cam = K.path([[1.3, 1.9, 6.6], [1.05, 1.82, 5.7]], [[0.1, 3.8, -8], [0.1, 3.7, -8]]), blink = eyeLid(ctx, new ctx.THREE.Vector3(0, 0, 0));
  return (f, t) => { cam(S.u(t), 62, 6.0); const k = Math.min(1, Math.max(0, (t - ctx.CLIP.t0) / (tG - ctx.CLIP.t0)));
    E.giant.root.position.set(E.base.x - Math.max(0, t - tL) * 0.9, E.base.y, E.base.z - 30 * (1 - k)); jake.setFace(faceAt(FJ, t)); mia.setFace(faceAt(FA, t));
    blink(f, [48, 100]); };   /* v4: two short blinks (Harish clip 26 F48) */
};
// C31 = shot 31 (108.1-112.2): "But the eye was already on Mia." From the side: Mia small below, the eye right on her; push in
// v3 (Harish clip 31 F113: "make the giant's eye blink, realistic short blinks"): an upper eyelid in his skin colour slides down over the
// eye and back up (0.2 s), with a dark lash line on its edge. E.want = the eye centre at the base position; off = where the clip moved him.
function eyeLid(ctx, off, R = 3.12) { const { THREE } = ctx, E = globalThis.EYEP;
  const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { b: { value: 0 }, skin: { value: new THREE.Color(0xe6bd90) } },
    vertexShader: 'varying vec2 vU; void main(){ vU = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }',
    fragmentShader: `uniform float b; uniform vec3 skin; varying vec2 vU; void main(){ vec2 q = vU - 0.5; float r = length(q); if (r > 0.5) discard;
      float edge = 1.0 - b * 1.08; float lid = 0.5 - q.y; if (lid > 1.0 - edge + 0.0 && false) discard; float y = vU.y; if (y < edge) discard;
      vec3 c = skin * (0.86 + 0.14 * smoothstep(edge, edge + 0.25, y)) * (1.0 - 0.18 * smoothstep(0.25, 0.5, r));
      float le = max(edge, 0.36 + 0.5 * q.x * q.x); c = mix(vec3(0.08, 0.05, 0.04), c, smoothstep(0.0, 0.03, abs(y - le) - 0.006 * smoothstep(0.85, 1.0, b)) );
      gl_FragColor = vec4(c, smoothstep(0.5, 0.48, r)); }` });
  const lid = new THREE.Mesh(new THREE.PlaneGeometry(R * 2, R * 2), m); lid.position.copy(E.want).add(off); lid.position.x += 0.47; lid.position.y += 0.1; lid.position.z += 0.35; lid.renderOrder = 5;
  /* v4: the lids ride on the giant (follow him when he moves) and BOTH eyes blink: the second lid mirrors the first across his head centre */
  const G = E.giant.root, keep = G.position.clone(); G.position.copy(E.base).add(off); G.updateMatrixWorld(true); const hc = new THREE.Vector3(); E.giant.p.Head.getWorldPosition(hc);
  const lid2 = lid.clone(); lid2.position.x = 2 * hc.x - lid.position.x; ctx.scene.add(lid, lid2); G.attach(lid); G.attach(lid2); G.position.copy(keep); G.updateMatrixWorld(true);
  return (f, frames) => { let b = 0; for (const fb of frames) { const d = f - fb; if (d >= 0 && d < 7) b = Math.max(b, d < 3 ? (d + 1) / 3 : 1 - (d - 2) / 4); } m.uniforms.b.value = Math.max(0, Math.min(1, b)); lid.visible = lid2.visible = b > 0.001; }; }
CLIPS5[31] = async (ctx) => {
  const { CAST } = ctx, K = kit(ctx), S = SEC(ctx), E = globalThis.EYEP, jake = CAST.s5_jake, mia = CAST.s5_mia;
  E.giant.root.position.set(E.base.x + 0.2, E.base.y - 2.2, E.base.z); jake.setFace('terrified_tear');
  const F = [[0, 'gasp'], [wt('only', 110.5), 'frown']];
  const cam = K.path([[0.95, 1.75, 4.9], [0.75, 1.65, 3.6]], [[0.45, 2.7, -5], [0.45, 2.6, -5]]);
  const blink = eyeLid(ctx, new ctx.THREE.Vector3(0.2, -2.2, 0));
  return (f, t) => { cam(S.u(t), 60, S.u(t) < 0.5 ? 4.2 : 3.0); mia.setFace(faceAt(F, t)); blink(f, [38, 104]); };
};
// C32 = shot 32 (112.2-118.8): over Mia's shoulder: she breathes on the glass and wipes PLEASE STOP into the fog, letter by letter
const C32 = async (ctx, side) => {
  const { THREE, CAST } = ctx, K = kit(ctx), S = SEC(ctx), E = globalThis.EYEP, jake = CAST.s5_jake, mia = CAST.s5_mia; jake.root.visible = false;
  E.giant.root.position.set(E.base.x - 0.55, E.base.y - 3.9, E.base.z);
  mia.place(-0.2, -1.0, PI); const tB = wt('breathed'), tW0 = wt('wrote', 115), tW1 = wt('please', 117) - 0.25;
  const W = 512, Hh = 384, c = document.createElement('canvas'); c.width = W; c.height = Hh; const x = c.getContext('2d'), tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace;
  const fog = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 0.9), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false })); fog.position.set(0.42, 1.72, -1.555); ctx.scene.add(fog);
  /* v4 (Harish clip 322 F102: 'give a handwriting font'): finger-written letters in the fog = Caveat (OFL handwriting font), bold, slightly uneven */
  if (!globalThis.CAVEAT) { const ff = new FontFace('Caveat', `url(${new URL('../assets/fonts/Caveat.ttf', location.href).href})`, { weight: '400 700' }); await ff.load(); document.fonts.add(ff); globalThis.CAVEAT = 1; }
  const lines = [['PLEASE', 138], ['STOP', 238]]; x.font = '700 112px Caveat'; x.textBaseline = 'middle';
  const chars = []; for (const [w, y] of lines) { let cx = W / 2 - x.measureText(w).width / 2; for (const ch of w) { const cw = x.measureText(ch).width; chars.push({ ch, x: cx, y, w: cw }); cx += cw + 4; } }
  let last = -1;
  const draw = (fogA, p) => { const key = Math.round(fogA * 50) * 1000 + Math.round(p * 20); if (key === last) return; last = key; x.globalCompositeOperation = 'source-over'; x.clearRect(0, 0, W, Hh);
    const g = x.createRadialGradient(W / 2, Hh / 2, 20, W / 2, Hh / 2, 250); g.addColorStop(0, `rgba(226,236,248,${0.72 * fogA})`); g.addColorStop(0.7, `rgba(226,236,248,${0.5 * fogA})`); g.addColorStop(1, 'rgba(226,236,248,0)'); x.fillStyle = g; x.fillRect(0, 0, W, Hh);
    for (let i = 0; i < 260; i++) { const px = (i * 97.3) % W, py = (i * 57.1) % Hh; x.fillStyle = `rgba(255,255,255,${0.25 * fogA})`; x.beginPath(); x.arc(px, py, 1.2 + (i % 3), 0, 7); x.fill(); }   // tiny droplets
    x.globalCompositeOperation = 'destination-out'; x.fillStyle = 'rgba(0,0,0,0.92)';
    chars.forEach((o, i) => { const k = Math.min(1, Math.max(0, p - i)); if (k <= 0) return; x.save(); x.beginPath(); x.rect(o.x - 4, o.y - 50, (o.w + 8) * k, 100); x.clip(); x.fillText(o.ch, o.x, o.y);
      x.fillRect(o.x + o.w * 0.4, o.y + 30, 5, 10 + (i % 3) * 9); x.restore(); });                      // a drip under some letters
    x.globalCompositeOperation = 'source-over'; tex.needsUpdate = true; };
  const P = [[0, { Head: [-0.15, 0, 0], RightArm: [-0.3, 0, -0.1], LeftArm: [0, 0, 0.1] }], [tB, { Head: [0.05, 0, 0], Torso: [0.12, 0, 0], RightArm: [-0.3, 0, -0.1], LeftArm: [-0.6, 0, 0.3] }],
    [tW0 - 0.3, { Head: [0.05, 0, 0], Torso: [0.08, 0, 0], RightArm: [-1.55, 0, -0.35], LeftArm: [-0.6, 0, 0.3] }]];
  const F = [[0, 'frown'], [tB, 'content'], [tW0, 'frown']];
  const cam = side ? K.path([[1.55, 1.75, -0.35], [1.25, 1.7, -0.6]], [[-0.1, 1.65, -1.35], [-0.05, 1.65, -1.4]])
    : K.path([[-0.85, 2.1, 1.05], [-0.72, 2.0, 0.55]], [[0.35, 1.55, -1.6], [0.38, 1.6, -1.6]]);
  return (f, t) => { cam(S.u(t), 54, side ? 1.45 : 1.55); const fa = Math.min(1, Math.max(0, (t - tB) / 0.6)), p = Math.max(0, (t - tW0) / (tW1 - tW0)) * chars.length; draw(fa, p);
    const pose = poseAt(P, t); if (t > tW0 && p < chars.length) { const o = chars[Math.min(chars.length - 1, Math.floor(p))]; pose.RightArm = [-1.75 + (o.y - 190) / 427 * 1.1, 0, -0.15 - (o.x + o.w / 2 - W / 2) / 427 * 0.9]; }
    mia.applyPose(pose); mia.setFace(faceAt(F, t)); };
};
CLIPS5[32] = (ctx) => C32(ctx, true); CLIPS5[322] = (ctx) => C32(ctx, false);
// ---- Dad on the glass ----
function dadScene(ctx) { const c = ctx.CAST; return { jake: c.s5_jake, dad: c.s5_dad_lost }; }
// C27 = shot 27 (92.6-95.4): "That's when I heard someone whisper my name. It was Dad." Jake turns; steady pan from him to Dad curled on the glass
CLIPS5[27] = async (ctx) => {
  const { THREE, camera } = ctx, S = SEC(ctx), { jake, dad } = dadScene(ctx), tW = wt('whisper'), tD = wt('dad', 94.5);
  const mia = await ctx.cast('s5_mia', -1.65, 1.75, PI - 0.6, 'gasp', { ...ctx.CLIPS.idle(0.6), Head: [-0.1, 0, 0] });
  const FJ = [[0, 'side_glance'], [tW, 'surprised_o'], [tD, 'sad_tear']], FD = [[0, 'shivering'], [wt('name', 93.8), 'sad_tear']];
  const C0 = new THREE.Vector3(-0.15, 1.5, 3.5), C1 = new THREE.Vector3(1.5, 2.3, 3.6), dA = new THREE.Vector3(-0.9, 1.2, 1.1).sub(C0).normalize(), dB = new THREE.Vector3(0.2, 0.6, -0.4).sub(C1).normalize();
  return (f, t) => { const u = S.u(t); camera.position.lerpVectors(C0, C1, u); camera.lookAt(camera.position.clone().add(aimLerp(THREE, dA, dB, u))); camera.fov = 56; camera.updateProjectionMatrix(); ctx.focus(u < 0.5 ? 2.7 : 3.6);
    const k = Math.min(1, Math.max(0, (t - tW) / 0.4)); jake.root.rotation.y = 0.6 + (PI - 1.2) * k; jake.setFace(faceAt(FJ, t)); dad.setFace(faceAt(FD, t)); };
};
// C28 = shot 28 (95.4-101.0): a slow steady arc round Dad: two years on the glass, writing in the frost
CLIPS5[28] = async (ctx) => {
  const K = kit(ctx), S = SEC(ctx), { jake, dad } = dadScene(ctx); jake.place(-0.5, 1.0, PI - 0.6); jake.setFace('sad_tear');
  const cx = 0.35, cz = -0.4, pts = [1.35, 0.75, 0.15].map(a => [cx + Math.sin(a) * 3.3, 2.0, cz + Math.cos(a) * 3.3]), F = [[0, 'sad_tear'], [wt('help', 100.5), 'hurt']];
  const cam = K.path(pts, [[cx, 0.55, cz], [cx, 0.55, cz], [cx, 0.55, cz]]);
  return (f, t) => { cam(S.u(t), 54); dad.setFace(faceAt(F, t)); };
};
// C29 = shot 29 (101.0-103.8): "Warnings. Don't look up. Don't let him see you." Steady track down over the words scraped in the frost
CLIPS5[29] = async (ctx) => {
  const K = kit(ctx), S = SEC(ctx), G = globalThis.GLASS;
  G.frostWords(["DON'T LOOK UP"], 550, 380, 52); G.frostWords(["DON'T LET", 'HIM SEE YOU'], 550, 520, 52); G.frostT.needsUpdate = true;
  const X = 550 / 2048 * 12 - 6, Z = (py) => py / 2048 * 12 - 6;
  // v3 (Harish clip 29: 'all those wordings are not visible, go for a wide shot'): high and almost straight down over BOTH lines, every letter in frame
  const zc = Z(470), cam = K.path([[X, 7.0, zc + 1.6], [X, 6.3, zc + 1.4]], [[X, 0, zc], [X, 0, zc]]);
  return (f, t) => { cam(S.u(t), 50); };
};
// C30 = shot 30 (103.8-108.1): two-shot, Jake bent close to Dad: "He keeps the ones he sees... that's what the empty houses are."
CLIPS5[30] = async (ctx) => {
  const K = kit(ctx), S = SEC(ctx), { jake, dad } = dadScene(ctx);
  jake.place(-0.3, 0.45, 2.55); jake.applyPose({ Torso: [0.25, 0, 0], Head: [0.2, 0, 0], LeftArm: [-0.5, 0, 0.1], RightArm: [-0.3, 0, -0.1] });
  const FJ = [[0, 'squint'], [wt('keeps'), 'gasp'], [wt('empty', 106.5), 'terrified_tear']], FD = [[0, 'hurt'], [wt('whispered'), 'sad_tear']];
  const cam = K.path([[2.7, 1.75, 2.5], [2.3, 1.65, 2.0]], [[0.0, 0.8, 0.1], [0.02, 0.8, 0.1]]);
  return (f, t) => { cam(S.u(t), 54); jake.setFace(faceAt(FJ, t)); dad.setFace(faceAt(FD, t)); };
};
// C33 = shot 33 (118.8-125.1): he reads it, his smile gets wider; he turns and puts our world back on his shelf, next to the cracked ones
const C33 = async (ctx, near) => {
  const { THREE } = ctx, K = kit(ctx), S = SEC(ctx), R = globalThis.BEDR, kid = R.kid, held = R.held;
  const slot = swapGlobe(ctx, R, -0.61, 0, null); swapGlobe(ctx, R, -1.11, 0, { cracked: true }); swapGlobe(ctx, R, -0.11, 0, { cracked: true });
  const P0 = kid.root.position.clone(), y0 = 0.45, P1 = new THREE.Vector3(slot.position.x - 0.45, P0.y, slot.position.z + 0.7), tT0 = wt('put', 121.5), tT1 = wt('shelf', 122.5), hy = held.position.y;
  const F = [[0, 'squint'], [wt('wider'), 'creepy_in']];
  const PS = [[0, { Head: [0.4, -0.1, 0], LeftArm: [-1.05, 0, -0.18], RightArm: [-1.05, 0, 0.18] }], [wt('wider'), { Head: [0.15, -0.25, 0], LeftArm: [-1.05, 0, -0.18], RightArm: [-1.05, 0, 0.18] }],
    [tT1, { Head: [0.25, -0.3, 0], LeftArm: [-1.25, 0, -0.5], RightArm: [-1.25, 0, -0.3] }], [tT1 + 0.6, { Head: [0.15, 0, 0], LeftArm: [-0.1, 0, -0.05], RightArm: [-0.1, 0, 0.05] }]];
  const cam = near ? K.path([[0.75, 1.15, 0.75], [0.5, 1.25, 0.3]], [[-0.5, 1.55, -1.2], [-0.52, 1.6, -1.25]])
    : K.path([[2.0, 1.6, 0.8], [1.35, 1.45, -0.7]], [[-0.55, 1.3, -1.5], [-0.62, 1.1, -2.5]]);
  return (f, t) => { cam(S.u(t), 54); const k = Math.min(1, Math.max(0, (t - tT0) / (tT1 - tT0))), yaw = y0 + (PI - y0) * k;
    kid.root.position.lerpVectors(P0, P1, k); kid.root.rotation.y = yaw; kid.applyPose(poseAt(PS, t)); kid.setFace(faceAt(F, t));
    const carry = new THREE.Vector3(kid.root.position.x + Math.sin(yaw) * 0.62, hy, kid.root.position.z + Math.cos(yaw) * 0.62); held.position.lerpVectors(carry, slot.position, k * k);
    held.rotation.y = 0.45 + yaw; };
};
CLIPS5[33] = (ctx) => C33(ctx, true); CLIPS5[332] = (ctx) => C33(ctx, false);
// C34 = shot 34 (125.1-128.9): "The shake stopped. Dad came home." The four of them in one hug in our living room; warm steady arc
CLIPS5[34] = async (ctx) => {
  const { CAST, CLIPS, THREE } = ctx, K = kit(ctx), S = SEC(ctx), { s5_jake: jake, s5_mia: mia, s5_mom: mom } = CAST;
  // v3 (Harish 19:57 UTC: "go for a little wide shot, everybody should be covered, their bodies are getting through each other ... Mom is
  // going past through everyone"): the camera now looks ACROSS the room's long side (4.5 m back), the family stands in one open arc
  // with a real gap between every body: Mom | Dad | Jake, Mia in front between Mom and Dad. Arms reach to the next one's side, never into him.
  const dad = await ctx.cast('s5_dad', 0.85, 0.1, -PI / 2, 'laugh', CLIPS.idle(0.3));
  /* v4 (Harish clip 34 F62: bodies still pass through each other): one open row with clear gaps, Mia a step in FRONT between Mom and Dad,
     arms kept at their own sides (no reaching across anyone). Dad re-placed below. */
  mom.place(0.9, -0.78, -PI / 2 + 0.3, 0); jake.place(0.9, 0.78, -PI / 2 - 0.3, 0); mia.place(0.4, -0.15, -PI / 2, 0); dad.root.position.set(1.3, dad.root.position.y, 0.05);   /* a compact open arc: every pair >= 0.8 m apart */
  const PD = { ...CLIPS.idle(0.3), LeftArm: [-0.3, 0, 0.25], RightArm: [-0.3, 0, -0.25] };
  const PM = { ...CLIPS.idle(0.3), Head: [0, 0.2, 0], LeftArm: [0.05, 0, 0.18], RightArm: [-0.3, 0, -0.25] };
  const PJ = { ...CLIPS.idle(0.3), Head: [0, -0.2, 0], LeftArm: [-0.3, 0, 0.25], RightArm: [0.05, 0, -0.18] };
  const PA = { ...CLIPS.idle(0.3), Head: [-0.25, 0.25, 0], LeftArm: [-0.2, 0, -0.55], RightArm: [-0.2, 0, 0.55] };   /* happy, arms out a little at her sides */
  for (const o of ctx.scene.children) o.traverse && o.traverse(m => { if (m.isMesh && /coffee_table/.test(m.name)) m.visible = false; });
  const tH = wt('came', 126);
  const cam = K.path([[-3.55, 1.95, -0.55], [-3.6, 1.9, 0.1], [-3.5, 1.95, 0.65]], [[0.6, 1.05, 0.05], [0.6, 1.05, 0.05], [0.6, 1.05, 0.05]]);
  const soft = (P, t, ph) => { const o = laughBody(P, t, ph); return o; };
  /* v4 (Harish: '140-degree camera rotation from right to left on clip 34 from F84'): a fast constant-speed orbit around the family,
     tightening its radius so it stays inside the room (front wall z 3.0, fireplace wall z -3) */
  const OC = new THREE.Vector3(0.85, 1.0, 0.0), a0 = Math.atan2(0.6, -4.4);
  return (f, t) => { cam(S.u(t), 62); const L = t >= tH;
    if (f >= 84) { const u = Math.min(1, (f - 84) / 29), a = a0 - u * 140 * PI / 180, r = 2.6 + (Math.hypot(4.4, 0.6) - 2.6) * Math.pow(1 - u, 3), c = ctx.camera;
      c.position.set(OC.x + r * Math.cos(a), 1.95 + 0.6 * Math.sin(PI * u), OC.z + r * Math.sin(a)); c.lookAt(OC); }
    jake.applyPose(L ? soft(PJ, t, 0) : PJ); mia.applyPose(L ? soft(PA, t, 1.3) : PA); dad.applyPose(soft(PD, t, 2.1)); mom.applyPose(L ? soft(PM, t, 0.7) : PM);
    laughFace(dad, t, 0.3); if (L) { laughFace(jake, t, 0); laughFace(mia, t, 0.5); laughFace(mom, t, 0.8); } else { jake.setFace('sad_tear'); mia.setFace('content'); mom.setFace('smile_open'); } };
};
// C35 = shot 35 (128.9-132.6): that night Mia picks up her globe to shake it... and stops
CLIPS5[35] = async (ctx) => {
  const K = kit(ctx), S = SEC(ctx), mia = ctx.CAST.s5_mia, fav = globalThis.MIAR.fav, g0 = fav.position.clone(); miaNight(ctx);
  const tP = wt('picked'), tS = wt('shake', 131), tX = wt('stopped', 132), F = [[0, 'content'], [tP, 'smile_open'], [tX, 'surprised_o']];
  const cam = K.path([[1.45, 2.1, 1.35], [1.0, 2.0, 0.7]], [[-0.05, 1.25, -0.8], [-0.05, 1.25, -0.8]]);
  return (f, t) => { cam(S.u(t), 56); const k = Math.min(1, Math.max(0, (t - tP) / 0.8)), s = t > tS && t < tX ? Math.sin((t - tS) * 2 * PI * 3.2) : 0, a = -0.75 - 0.6 * k - 0.07 * s;
    fav.position.set(g0.x, g0.y - 0.18 + 0.2 * k + 0.04 * s, g0.z); mia.applyPose({ Head: [t > tX ? 0.35 : 0.1, 0, 0], LeftArm: [a * 0.8, 0, -0.2], RightArm: [a * 0.8, 0, 0.2] }); mia.setFace(faceAt(F, t)); };
};
// C36 = shot 36 (132.6-137.9): her globe, a steady push in until the tiny frost letters read: PLEASE STOP
CLIPS5[36] = async (ctx) => {
  const K = kit(ctx), S = SEC(ctx);
  const cam = K.path([[0.0, 1.1, 4.4], [0.0, 1.35, 3.25]], [[0.0, 0.85, 0.0], [0.0, 1.3, 1.2]]);
  return (f, t) => { cam(S.u(t), 46); };
};
// C37 = shot 37 (137.9-141.1): the approved crane up from the kids to the crack in the glass sky; on "shake" it starts again. Cut on "again".
CLIPS5[37] = async (ctx) => {
  const { THREE, CAST, camera } = ctx, K = kit(ctx), S = SEC(ctx), P = globalThis.SKYP, tS = wt('shake', 140);
  const FJ = [[0, 'terrified_tear']], FA = [[0, 'awe_up'], [tS, 'gasp']], snow = K.flakes(7000, [-16, 4, 0, 14, -12, 2], 0.05);
  const dA = P.T0.clone().sub(P.CAM0).normalize(), dB = P.T_END.clone().sub(P.CAM_END).normalize();
  return (f, t) => { const u = S.u(t); camera.position.lerpVectors(P.CAM0, P.CAM_END, u); camera.lookAt(camera.position.clone().add(aimLerp(THREE, dA, dB, u))); camera.fov = 64 + 4 * u; camera.updateProjectionMatrix();
    ctx.focus(u < 0.3 ? 2.0 : 30); const a = Math.min(1, Math.max(0, (t - tS) / 0.2)); shakeCam(camera, a, t); CAST.s5_jake.setFace(faceAt(FJ, t)); CAST.s5_mia.setFace(faceAt(FA, t)); snow.at(-0.9 * t + a * (t - tS) * 3); };
};
