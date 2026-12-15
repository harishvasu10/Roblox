// Short #5 "The Sky Shakes": the film's clips (shot plan v1, Claude Doc QfXrt3vxq2w9gZHDbzg3qL). One entry per clip:
// CLIPS5[n](ctx) builds what the clip needs on top of its place (web/short05.html) and returns ANIM(f, t) (t = voice seconds).
// SensBlox motion rules (sensblox_motion.md): every camera move runs at CONSTANT speed from frame 0 (arc-length paths, no ease,
// no wobble); characters hold a pose and change face/body only on key words (0.25 s blend). Safe zones: eyes ~1/3 down.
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
    p.at = (disp, drift = 0) => { for (let i = 0; i < a.count; i++) { let y = y0[i] + disp + Math.sin(i * 1.7 + disp * 0.9) * 0.05; y = b[2] + ((((y - b[2]) % H) + H) % H); a.setY(i, y); a.setX(i, x0[i] + drift * Math.sin(i * 0.37)); } a.needsUpdate = true; };
    return p; };
  return { V, path, flakes };
}
const SEC = (ctx) => ({ u: (t) => (t - ctx.CLIP.t0) / (ctx.CLIP.t1 - ctx.CLIP.t0) });

// a red wall handle in the street's world space (the town rule), for extra handles a shot needs
function handleAt(ctx, x, y, z, ry = 0) { const { THREE, std, box, add } = ctx; const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; ctx.scene.add(g);
  const mt = std(0x6c6f74, 0.35, { metalness: 0.8 }); box(g, [0.08, 0.08, 0.14], [0, -0.3, 0.07], mt); box(g, [0.08, 0.08, 0.14], [0, 0.3, 0.07], mt);
  add(g, new THREE.CylinderGeometry(0.035, 0.035, 0.68, 10), std(0xb83a2a, 0.4, { metalness: 0.3 }), [0, 0, 0.15]); return g; }
// the house record for (x, side): world front-wall z, door x, end-handle xs
function house(ctx, x, side = -1) { const r = ctx.HOUSES.find(h => h[0] === x && h[1] === side), w = r[3], h = ctx.HH[x + ',' + side], fz = side * 13.5 + side * -1 * 4.02;
  return { x, w, h, fz, door: x + w * 0.2 * (side < 0 ? 1 : -1), endL: x - w * 0.45 + 0.6, endR: x + w * 0.45 - 0.5, hg: ctx.HG[x + ',' + side], hx: ctx.HX[x + ',' + side] }; }

// ===== part 1 (0 - 43.8 s) =====
// Jake backed against his house wall, his left hand out on the red end handle (the town rule)
// hide the small street props (shrubs, bins, lamps...) standing within r of (x, z) so nothing blocks a shot
export function clearAround(ctx, x, z, r) { const { THREE } = ctx, b = new THREE.Box3(), c = new THREE.Vector3(), s = new THREE.Vector3();
  globalThis.STREET.children.forEach(o => { if (!o.isGroup && !o.isObject3D) return; if (o.isLight) return; b.setFromObject(o); if (b.isEmpty()) return; b.getSize(s); if (s.x > 5 || s.z > 5) return; b.getCenter(c);
    if (Math.hypot(c.x - x, c.z - z) < r) o.visible = false; }); }
function jakeAtWall(ctx) { const H = house(ctx, -6), jake = ctx.CAST.s5_jake; ctx.CAST.s5_mia.root.visible = false; ctx.CAST.s5_mom.root.visible = false;
  const jx = H.endR - 1.08, jz = H.fz + 0.38; jake.place(jx, jz, 0, 0.0); clearAround(ctx, jx, jz + 2, 4.5); return { H, jake, jx, jz }; }
const HOLD = { Torso: [0, 0, 0], Head: [0, -0.15, 0], LeftArm: [0, 0, 1.18], RightArm: [0.05, 0, -0.1], LeftLeg: [0, 0, 0.04], RightLeg: [0, 0, -0.04] };
const BRACE = { Torso: [-0.06, 0, -0.05], Head: [-0.25, 0.1, -0.05], LeftArm: [0, 0, 1.18], RightArm: [0.25, 0, -0.35], LeftLeg: [0, 0, 0.04], RightLeg: [0, 0, -0.12] };
// C1 = shot 1 (0-3.8): slow steady pull-back on Jake as he grabs on
CLIPS5[1] = async (ctx) => {
  const K = kit(ctx), S = SEC(ctx), { jake, jx, jz } = jakeAtWall(ctx);
  const P = [[0, HOLD], [wt('grab'), BRACE]];
  const F = [[0, 'side_glance'], [wt('shake'), 'squint'], [wt('grab'), 'frown']];
  const snow = K.flakes(9000, [jx - 12, jx + 12, 0, 9, jz - 4, jz + 12], 0.05);
  const cam = K.path([[jx + 0.15, 1.5, jz + 2.3], [jx + 0.45, 1.75, jz + 4.1]], [[jx - 0.05, 1.3, jz], [jx - 0.1, 1.28, jz]]);
  return (f, t) => { const u = S.u(t); cam(u, 56); jake.applyPose(poseAt(P, t)); jake.setFace(faceAt(F, t)); snow.at(-0.9 * t); };
};
// C2 = shot 2 (3.8-7.0): steady crane up and back into a drone wide; the world tilts and the snow lifts off the roofs
CLIPS5[2] = async (ctx) => {
  const { THREE } = ctx, K = kit(ctx), S = SEC(ctx), { jake, jx, jz } = jakeAtWall(ctx);
  jake.applyPose(BRACE); const F = [[0, 'gasp'], [wt('upside'), 'terrified_tear']];
  const snow = K.flakes(14000, [-40, 30, 0, 40, -30, 30], 0.06);
  const cam = K.path([[jx + 0.6, 3.4, jz + 5.5], [jx + 2.5, 14, jz + 18], [jx + 4, 30, jz + 28]], [[jx - 0.2, 1.3, jz], [jx - 0.6, 0.6, jz - 3], [jx - 1, 0, jz - 8]]);
  const N = 2500, g = new THREE.BufferGeometry(), p = new Float32Array(N * 3), base = [];
  for (let i = 0; i < N; i++) { const hs = ctx.HOUSES[i % ctx.HOUSES.length], hx = hs[0] + (Math.random() - 0.5) * hs[3], hz = hs[1] * 13.5 + (Math.random() - 0.5) * 8, hy = ctx.HH[hs[0] + ',' + hs[1]] + 1.6 + Math.random() * 0.8; base.push([hx, hy, hz, 0.5 + Math.random()]); }
  g.setAttribute('position', new THREE.BufferAttribute(p, 3)); const roofSnow = new THREE.Points(g, snow.material.clone()); roofSnow.material.size = 0.14; roofSnow.frustumCulled = false; ctx.scene.add(roofSnow);
  const t0 = ctx.CLIP.t0;
  return (f, t) => { const u = S.u(t), k = t - t0; cam(u, 58 + 6 * u, null, k * 0.04); jake.setFace(faceAt(F, t)); snow.at(-0.9 * t + k * 2.4);
    for (let i = 0; i < N; i++) { const b = base[i]; p[i * 3] = b[0] + Math.sin(i) * k * 0.3; p[i * 3 + 1] = b[1] + k * b[3] * 1.4; p[i * 3 + 2] = b[2] + Math.cos(i) * k * 0.3; }
    g.attributes.position.needsUpdate = true; };
};
// C3 = shot 3 (7.0-11.0): low steady dolly along the road; houses tip, our red car rolls up into the clouds, the snow falls up
CLIPS5[3] = async (ctx) => {
  const { THREE, CAST } = ctx, K = kit(ctx), S = SEC(ctx), car = globalThis.CAR;
  for (const n of ['s5_jake', 's5_mia', 's5_mom']) CAST[n].root.visible = false;
  clearAround(ctx, 2, -5.5, 3);
  const tips = [[1, 1, 0.07], [14, 1, -0.05], [-12, 1, 0.04], [7, -1, -0.04]].map(([x, sd, a]) => ({ g: [ctx.HG[x + ',' + sd], ctx.HX[x + ',' + sd]], a }));
  const snow = K.flakes(12000, [-14, 20, 0, 14, -8, 12], 0.05);
  const c0 = car.position.clone(), r0 = car.rotation.clone(), tRoll = wt('roll'), tUp = wt('falls');
  const cam = K.path([[-0.5, 1.25, -1.8], [2.2, 1.5, -2.2], [4.0, 1.7, -2.4]], [[6.8, 1.2, 4.5], [7.0, 3.5, 4.0], [7.2, 8.5, 3.5]]);
  return (f, t) => { const u = S.u(t); cam(u, 60);
    const k = Math.max(0, t - wt('houses') - 0.1); tips.forEach(o => o.g.forEach(g => { g.rotation.x = o.a * Math.min(1, k / 2.5); }));
    const d = Math.max(0, t - tRoll); car.position.set(c0.x + d * 0.4, c0.y + 1.25 * Math.pow(d, 1.7), c0.z + d * 0.2); car.rotation.set(r0.x + d * 0.35, r0.y + d * 0.15, r0.z + d * 0.5);
    snow.at(-0.9 * (t - 7) + Math.max(0, t - tUp + 0.6) * 2.0 * Math.min(1, Math.max(0, t - tUp + 0.6))); };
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
  const cam = K.path([[H.door + 0.2, 1.8, H.fz + 4.9], [H.door + 0.1, 1.72, H.fz + 3.7]], [[H.door, 1.5, hz], [H.door, 1.48, hz]]);
  return (f, t) => { cam(S.u(t), 54); jake.setFace(faceAt(FJ, t)); mom.setFace(faceAt(FM, t)); mia.setFace(faceAt(FA, t)); snow.at(-0.9 * t); };
};
// C5 = shot 5 (13.4-18.3): steady track along a wall lined with red handles, ending on Mia hanging from one (learns to hold on first)
CLIPS5[5] = async (ctx) => {
  const { CAST } = ctx, K = kit(ctx), S = SEC(ctx), H = house(ctx, 7), { s5_jake: jake, s5_mia: mia } = CAST; CAST.s5_mom.root.visible = false;
  const xs = []; for (let x = H.x - H.w / 2 + 0.5; x < H.door - 1.5; x += 0.85) { xs.push(x); handleAt(ctx, x, 1.0, H.fz); }
  const mx = xs[xs.length - 1], jx = mx + 1.15;
  mia.place(mx, H.fz + 0.42, 0, 0.22); mia.applyPose({ Torso: [0, 0, 0], Head: [-0.15, 0, 0], LeftArm: [1.25, 0, 0.12], RightArm: [1.25, 0, -0.12], LeftLeg: [-0.3, 0, 0.06], RightLeg: [0.25, 0, -0.06] });
  jake.place(jx, H.fz + 0.9, -0.5, 0); const PJ = [[0, { Head: [0, 0.4, 0], LeftArm: [-0.4, 0, 0.1], RightArm: [-0.9, 0, -0.2] }], [wt('hold', 15), { Head: [0, 0.5, 0], LeftArm: [-0.4, 0, 0.1], RightArm: [-1.5, 0, -0.35] }]];
  const FM = [[0, 'smile_open'], [wt('hold', 15), 'laugh']], FJ = [[0, 'content'], [wt('walk', 15), 'smile_open']];
  clearAround(ctx, (xs[0] + jx) / 2, H.fz + 2.5, 7);
  const snow = K.flakes(7000, [xs[0] - 4, jx + 6, 0, 6, H.fz, H.fz + 8], 0.045);
  const cam = K.path([[xs[0] - 0.6, 1.25, H.fz + 1.6], [mx - 0.6, 1.45, H.fz + 3.3]], [[xs[0] + 1.6, 1.05, H.fz], [mx + 0.55, 1.2, H.fz + 0.5]]);
  return (f, t) => { cam(S.u(t), 56); mia.setFace(faceAt(FM, t)); jake.setFace(faceAt(FJ, t)); jake.applyPose(poseAt(PJ, t)); snow.at(-0.9 * t); };
};
// C6 = shots 6-7 (18.3-23.8): flashback, cooler grade. Two years ago: the world upside down, Dad hangs UP from a wall handle;
// on "enough" his hand slips and he falls up into the sky. Low camera, steady tilt up after him.
CLIPS5[6] = async (ctx) => {
  const { THREE, CAST, PI, grade } = ctx, K = kit(ctx), S = SEC(ctx), H = house(ctx, 33);
  for (const n of ['s5_jake', 's5_mia', 's5_mom']) CAST[n].root.visible = false;
  grade.uniforms.saturation.value = 0.55; grade.uniforms.shadowTint.value.set(0.85, 0.95, 1.18); grade.uniforms.highTint.value.set(0.95, 1.0, 1.08);
  const dad = await ctx.cast('s5_dad', 0, 0, 0, 'shocked', {});
  const hx = H.endL, hy = 1.4, hz = H.fz + 0.15; handleAt(ctx, hx, hy, H.fz);
  const hang = { Torso: [0, 0, 0], Head: [0.35, 0, 0], RightArm: [PI - 0.05, 0, 0.05], LeftArm: [0.3, 0, 0.5], LeftLeg: [0.15, 0, 0.1], RightLeg: [-0.1, 0, -0.1] };
  const flail = { Torso: [0.1, 0, 0], Head: [0.5, 0, 0], RightArm: [PI - 0.6, 0, 0.5], LeftArm: [PI - 0.7, 0, -0.5], LeftLeg: [0.4, 0, 0.2], RightLeg: [-0.3, 0, -0.2] };
  const tSlip = wt('enough'), hand = new THREE.Vector3();
  dad.root.rotation.set(0, 0, PI); dad.root.position.set(hx, 3.6, hz + 0.3); dad.applyPose(hang); dad.root.updateMatrixWorld(true);
  dad.p.RightArm.localToWorld(hand.set(0, -0.62, 0.02)); const P0 = dad.root.position.clone().add(new THREE.Vector3(hx, hy, hz + 0.1).sub(hand));
  const PD = [[0, hang], [tSlip, flail]], FD = [[0, 'frown'], [wt('hold', 19), 'gasp'], [tSlip, 'terrified_tear']];
  clearAround(ctx, hx, H.fz + 3, 5);
  const snow = K.flakes(9000, [hx - 10, hx + 10, 0, 40, H.fz - 2, H.fz + 12], 0.05);
  const camP = K.path([[hx + 0.9, 0.55, H.fz + 3.0], [hx + 1.1, 0.5, H.fz + 3.2]], [[hx, 2.4, hz], [hx, 2.4, hz]]);
  return (f, t) => { const d = Math.max(0, t - tSlip), y = 3.2 * d * d * 0.5 + 0.8 * d;
    dad.root.position.set(P0.x + d * 0.3, P0.y + y, P0.z + d * 0.2); dad.root.rotation.set(d * 0.25, 0, PI + d * 0.2); dad.applyPose(poseAt(PD, t)); dad.setFace(faceAt(FD, t));
    camP(S.u(t), 62); const tg = new THREE.Vector3(hx - 0.15, 2.4 + (P0.y + y - 2.4 - (P0.y - 2.4)) * 0.85 + S.u(t) * 1.2, hz); ctx.camera.lookAt(tg); ctx.focus(ctx.camera.position.distanceTo(dad.root.position));
    snow.at(1.2 * (t - 18.3)); };
};
// C7 = shot 8 (23.8-27.0): our living room, a slow steady arc round the three of us on the couch
CLIPS5[7] = async (ctx) => {
  const { CAST } = ctx, K = kit(ctx), S = SEC(ctx), { s5_jake: jake, s5_mia: mia, s5_mom: mom } = CAST;
  const FJ = [[0, 'sad_tear']], FM = [[0, 'frown'], [wt('mom', 24.5), 'content']], FA = [[0, 'side_glance'], [wt('mia', 26), 'smile_open']];
  const cam = K.path([[-2.35, 2.0, -2.15], [-1.5, 1.98, -2.45], [-0.55, 1.95, -2.5]], [[0.45, 1.05, 2.0], [0.5, 1.05, 2.0], [0.6, 1.05, 2.0]]);
  return (f, t) => { cam(S.u(t), 60); jake.setFace(faceAt(FJ, t)); mom.setFace(faceAt(FM, t)); mia.setFace(faceAt(FA, t)); };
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
  const { THREE, CAST } = ctx, K = kit(ctx), S = SEC(ctx), mia = CAST.s5_mia, g = globalThis.MIAR.fav.position, c = [g.x, g.y + 0.14, g.z];
  const F = [[0, 'smile_open']]; mia.setFace('smile_open');
  const cam = K.path([[g.x + 0.9, g.y + 0.62, g.z + 1.55], [g.x + 0.22, g.y + 0.26, g.z + 0.5]], [[g.x - 0.25, g.y + 0.45, g.z - 0.4], c]);
  return (f, t) => { cam(S.u(t), 56); mia.setFace(faceAt(F, t)); };
};
// C10 = shot 10b (32.5-36.0): inside the globe: the tiny town, push in to the tiny red car outside our tiny house
CLIPS5[10] = async (ctx) => {
  const K = kit(ctx), S = SEC(ctx);
  const cam = K.path([[0.0, 1.15, 3.9], [0.25, 0.62, 2.1], [0.38, 0.32, 1.05]], [[0.0, 0.62, 0], [0.12, 0.3, -0.05], [0.18, 0.14, -0.12]]);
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
    fav.position.set(g0.x, g0.y + 0.05 * s, g0.z); mia.applyPose({ ...base, LeftArm: [-1.1 - 0.07 * s, 0, -0.2], RightArm: [-1.1 - 0.07 * s, 0, 0.2], Torso: [0.02 * s, 0, 0] }); mia.setFace(faceAt(F, t));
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
