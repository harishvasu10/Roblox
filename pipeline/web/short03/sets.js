// Sets for Short #3 "Never Smash A Snowman".
//   bedroom  at the origin   (Short #1's room, re-dressed as Mia's room: heater, wet footprints, snow drift)
//   street   at z = SZ        (snowy street: houses on the north side, dark pine woods across the road)
// Street-local layout: road along X at z = 0. Houses' fronts face +Z (the road and the woods).
// Snowmen stand in the front yards facing +Z (the woods); a "turned" snowman faces -Z (its house).
import * as THREE from 'three';
import { pbr, propKit } from '../lib/look.js';
import { windowTexture } from '../lib/fx.js';
import { buildBedroom } from '../short01/sets.js';

export const SZ = -150;
export const OURS = [0, -12], HOLT = [12, -12];          // house centres (street-local x, z)
export const HOUSE_D = 6;
export const FRONT_Z = OURS[1] + HOUSE_D / 2;            // -9: front wall
export const FENCE_Z = FRONT_Z + 3.6;                    // -5.4
export const GATE_X = 1.65;                              // our gate / path x (door at w*0.22)

function box(g, size, pos, mat, { rotY = 0, cast = true, receive = true } = {}) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(...size), mat);
  m.position.set(...pos); m.rotation.y = rotY; m.castShadow = cast; m.receiveShadow = receive;
  g.add(m); return m;
}
const std = (color, roughness = 0.8, extra = {}) => new THREE.MeshStandardMaterial({ color, roughness, ...extra });
export function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
}
const SNOW = () => std(0xf3f6fb, 0.85);
let seed = 31; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

// lumpy snow mound
function mound(g, x, z, r, h, mat) {
  const m = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), mat);
  m.scale.set(r, h, r * (0.8 + rnd() * 0.4)); m.position.set(x, 0, z); m.receiveShadow = true; g.add(m); return m;
}

function pine(g, x, z, h, mats) {
  const t = new THREE.Group(); t.position.set(x, 0, z); g.add(t);
  const trunk = new THREE.Mesh(new THREE.CylinderGeometry(0.12 * h / 6, 0.2 * h / 6, h * 0.3, 8), mats.bark); trunk.position.y = h * 0.15; t.add(trunk);
  for (let k = 0; k < 4; k++) {
    const r = h * (0.32 - k * 0.065), y = h * (0.28 + k * 0.17), hh = h * 0.3;
    const c = new THREE.Mesh(new THREE.ConeGeometry(r, hh, 9), mats.needles); c.position.y = y + hh / 2; c.castShadow = true; c.receiveShadow = true; t.add(c);
    const s = new THREE.Mesh(new THREE.ConeGeometry(r * 0.72, hh * 0.42, 9), mats.snow); s.position.y = y + hh * 0.84; t.add(s);
  }
  return t;
}

export async function buildSnowStreet(scene) {
  const g = new THREE.Group(); g.name = 'street'; g.position.z = SZ; scene.add(g);
  const snowM = SNOW();
  const siding = await pbr('dark_planks', { repeat: [3, 2], normalScale: 1.0 });
  const bark = await pbr('bark_brown_02', { repeat: [1, 3] });
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(220, 140, 60, 30), snowM);
  ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; g.add(ground);
  const road = std(0x5d636e, 0.7), slush = std(0xb9c0cb, 0.9);
  box(g, [220, 0.03, 6.6], [0, 0.015, 0], road, { cast: false });
  for (const s of [-1, 1]) box(g, [220, 0.12, 0.9], [0, 0.05, s * 3.6], slush, { cast: false });   // ploughed slush banks
  for (let i = 0; i < 40; i++) mound(g, -100 + i * 5 + rnd() * 2, (rnd() > 0.5 ? 1 : -1) * (4.3 + rnd() * 0.6), 0.6 + rnd() * 0.5, 0.25 + rnd() * 0.2, snowM);

  const palette = [0x8fa6c0, 0xc7a27c, 0x9bb59a, 0xc48b8b, 0xd8cfa8, 0x8b8fb8];
  const homes = {}, panes = [];
  function house(x, z, { w = 7, d = HOUSE_D, h = 4.8, color = null } = {}) {
    const hg = new THREE.Group(); hg.position.set(x, 0, z); g.add(hg);
    const m = siding.clone(); m.color = new THREE.Color(color ?? palette[Math.floor(rnd() * palette.length)]);
    box(hg, [w, h, d], [0, h / 2, 0], m);
    const shape = new THREE.Shape(); shape.moveTo(-w / 2 - 0.4, 0); shape.lineTo(w / 2 + 0.4, 0); shape.lineTo(0, h * 0.55); shape.lineTo(-w / 2 - 0.4, 0);
    const rg = new THREE.ExtrudeGeometry(shape, { depth: d + 0.6, bevelEnabled: false }); rg.translate(0, 0, -(d + 0.6) / 2);
    rg.rotateY(Math.PI / 2);   // ridge runs front-to-back? no: keep the gable to the side -> ridge along X
    rg.rotateY(-Math.PI / 2);
    const roof = new THREE.Mesh(rg, std(0x4a4f5a, 0.8)); roof.position.y = h; roof.castShadow = roof.receiveShadow = true; hg.add(roof);
    // snow on the roof: a slightly bigger white prism
    const sh = new THREE.Shape(); sh.moveTo(-w / 2 - 0.5, 0.12); sh.lineTo(w / 2 + 0.5, 0.12); sh.lineTo(0, h * 0.55 + 0.16); sh.lineTo(-w / 2 - 0.5, 0.12);
    const sg = new THREE.ExtrudeGeometry(sh, { depth: d + 0.7, bevelEnabled: false }); sg.translate(0, 0, -(d + 0.7) / 2);
    const sroof = new THREE.Mesh(sg, snowM); sroof.position.y = h; sroof.receiveShadow = true; hg.add(sroof);
    box(hg, [0.6, 1.6, 0.6], [w * 0.25, h + 1.4, -d * 0.15], std(0x5a3a2a, 0.9));
    const door = box(hg, [1.0, 2.1, 0.08], [w * 0.22, 1.25, d / 2 + 0.03], std(0x3a2418, 0.6));
    box(hg, [1.8, 0.2, 1.2], [w * 0.22, 0.1, d / 2 + 0.6], std(0x6a625a, 0.9));
    box(hg, [1.8, 0.06, 1.2], [w * 0.22, 0.23, d / 2 + 0.6], snowM);
    box(hg, [1.9, 0.08, 1.3], [w * 0.22, 2.7, d / 2 + 0.6], std(0x3a3430, 0.8));
    const pl = new THREE.Mesh(new THREE.SphereGeometry(0.09, 12, 8), new THREE.MeshStandardMaterial({ color: 0xffd9a0, emissive: 0xffb060, emissiveIntensity: 3 }));
    pl.position.set(w * 0.22 + 0.7, 2.25, d / 2 + 0.1); hg.add(pl);
    const porchL = new THREE.PointLight(0xffb060, 0, 7, 1.6); porchL.position.set(w * 0.22 + 0.7, 2.1, d / 2 + 0.7); hg.add(porchL);
    const slots = [[-w * 0.28, 1.45], [-w * 0.28, h - 1.15], [w * 0.05, h - 1.15], [w * 0.3, h - 1.15]];
    const ps = slots.map(([wx, wy], i) => {
      const tex = windowTexture({ warm: true, figure: false, seed: i + Math.floor(rnd() * 9) });
      const mat = new THREE.MeshStandardMaterial({ map: tex, emissiveMap: tex, emissive: 0xffffff, emissiveIntensity: 1.2, color: 0xffffff });
      const pane = new THREE.Mesh(new THREE.PlaneGeometry(0.95, 1.15), mat); pane.position.set(wx, wy, d / 2 + 0.05); hg.add(pane);
      box(hg, [1.1, 1.3, 0.05], [wx, wy, d / 2 + 0.005], std(0xe8e2d6, 0.6));
      box(hg, [1.15, 0.06, 0.12], [wx, wy - 0.62, d / 2 + 0.08], snowM);
      const o = { mat, pane, x: x + wx, y: wy, z: z + d / 2 + 0.05 }; panes.push(o); return o;
    });
    // picket fence with a gate gap in front of the path
    const fenceM = std(0xe8e2d6, 0.7);
    for (let k = -5; k <= 5; k++) if (Math.abs(k * 0.8 - w * 0.22) > 0.7) {
      box(hg, [0.1, 0.85, 0.06], [k * 0.8, 0.42, d / 2 + 3.6], fenceM);
      box(hg, [0.12, 0.05, 0.09], [k * 0.8, 0.87, d / 2 + 3.6], snowM);
    }
    for (const yy of [0.65, 0.3]) for (const s of [-1, 1]) {
      const a = s < 0 ? -4.2 : w * 0.22 + 0.65, b = s < 0 ? w * 0.22 - 0.65 : 4.2;
      box(hg, [b - a, 0.08, 0.06], [(a + b) / 2, yy, d / 2 + 3.6], fenceM);
    }
    // path from gate to porch (cleared)
    box(hg, [1.2, 0.02, 3.2], [w * 0.22, 0.012, d / 2 + 1.9], std(0x9aa3ad, 0.9), { cast: false });
    // Christmas dressing: scalloped bulb lights along the front eave, a wreath on the door, a mailbox, snowy bushes
    { const n = Math.round(w / 0.28), cols = [0xff3b30, 0x34c759, 0xffcc00, 0x0a84ff, 0xff9f0a];
      const im = new THREE.InstancedMesh(new THREE.SphereGeometry(0.06, 8, 6), new THREE.MeshBasicMaterial({ color: 0xffffff }), n);
      const mtx = new THREE.Matrix4(), col = new THREE.Color();
      for (let k = 0; k < n; k++) { const u = k / (n - 1), xx = -w / 2 - 0.3 + u * (w + 0.6), sag = 0.12 * Math.abs(Math.sin(u * Math.PI * Math.round(w / 1.2)));
        mtx.makeTranslation(xx, h - 0.05 - sag, d / 2 + 0.32); im.setMatrixAt(k, mtx); im.setColorAt(k, col.setHex(cols[k % cols.length]).multiplyScalar(1.6)); }
      hg.add(im);
      const cord = new THREE.Mesh(new THREE.BoxGeometry(w + 0.6, 0.015, 0.015), std(0x1d3324, 0.9)); cord.position.set(0, h - 0.04, d / 2 + 0.32); hg.add(cord); }
    { const wr = new THREE.Mesh(new THREE.TorusGeometry(0.22, 0.07, 10, 24), std(0x1f5a2e, 0.9)); wr.position.set(w * 0.22, 1.75, d / 2 + 0.1); hg.add(wr);
      const bow = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.1, 0.05), std(0xc0262b, 0.6)); bow.position.set(w * 0.22, 1.55, d / 2 + 0.14); hg.add(bow);
      for (let k = 0; k < 8; k++) { const bb = new THREE.Mesh(new THREE.SphereGeometry(0.025, 8, 6), std(0xd81b20, 0.4)); const a2 = k / 8 * Math.PI * 2; bb.position.set(w * 0.22 + Math.cos(a2) * 0.22, 1.75 + Math.sin(a2) * 0.22, d / 2 + 0.17); hg.add(bb); } }
    { const mx = w * 0.22 + 1.15, mz = d / 2 + 3.85; box(hg, [0.08, 1.05, 0.08], [mx, 0.52, mz], std(0x4a3426, 0.8));
      box(hg, [0.28, 0.22, 0.45], [mx, 1.12, mz], std([0x2f5d9e, 0xb23a3a, 0x3f8a4f][Math.floor(rnd() * 3)], 0.5, { metalness: 0.3 }));
      box(hg, [0.3, 0.05, 0.47], [mx, 1.25, mz], snowM); }
    for (const sx of [-w / 2 + 0.6, w / 2 - 0.6]) { const bsh = new THREE.Mesh(new THREE.SphereGeometry(0.55, 14, 10), std(0x234a2e, 0.9)); bsh.scale.set(1, 0.7, 0.8); bsh.position.set(sx, 0.32, d / 2 + 0.55); bsh.castShadow = true; hg.add(bsh);
      const cap = new THREE.Mesh(new THREE.SphereGeometry(0.5, 14, 8, 0, Math.PI * 2, 0, Math.PI / 2.4), snowM); cap.scale.set(1, 0.55, 0.8); cap.position.set(sx, 0.48, d / 2 + 0.55); hg.add(cap); }
    return { group: hg, door, porchLight: pl, porchL, panes: ps, w, h, d, x, z };
  }
  for (let i = -5; i <= 5; i++) {
    if (i === 0 || i === 1) continue;
    house(i * 12, -12, { w: 6.4 + rnd() * 1.5, h: 4.3 + rnd() * 1.0 });
  }
  homes.ours = house(OURS[0], OURS[1], { w: 7.5, h: 4.8, color: 0x9bb5c9 });
  // parked cars with snow on top (kept clear of our yard and Mrs. Holt's)
  for (const [cx, cc] of [[-31, 0xb23a3a], [-44, 0x2f5d9e], [-19.5, 0xd8cfa8], [27, 0x3f6f4f], [40.5, 0x8a8f98]]) {
    const car = new THREE.Group(); car.position.set(cx, 0, -2.5); g.add(car); const cm = std(cc, 0.35, { metalness: 0.4 });
    box(car, [4.1, 0.75, 1.75], [0, 0.6, 0], cm); box(car, [2.3, 0.62, 1.6], [-0.2, 1.28, 0], cm);
    box(car, [2.2, 0.5, 1.62], [-0.2, 1.3, 0], std(0x1b2430, 0.1, { metalness: 0.6 }));
    box(car, [2.35, 0.14, 1.66], [-0.2, 1.66, 0], snowM); box(car, [1.0, 0.08, 1.7], [1.45, 1.0, 0], snowM);
    for (const [wx, wz] of [[-1.3, 0.85], [1.3, 0.85], [-1.3, -0.85], [1.3, -0.85]]) { const wh = new THREE.Mesh(new THREE.CylinderGeometry(0.36, 0.36, 0.25, 18), std(0x15161a, 0.8)); wh.rotation.x = Math.PI / 2; wh.position.set(wx, 0.36, wz); car.add(wh); }
    for (const sz of [-0.6, 0.6]) { const hl = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.14, 0.3), new THREE.MeshStandardMaterial({ color: 0xfff4d8, emissive: 0xffe8b0, emissiveIntensity: 0.4 })); hl.position.set(2.06, 0.72, sz); car.add(hl); }
  }
  // sleds leaning on fences
  for (const sx of [-25.5, -37.5, 14.5, 33.5]) { const sl = new THREE.Group(); sl.position.set(sx, 0, -5.15); sl.rotation.x = -0.35; g.add(sl);
    box(sl, [0.5, 0.05, 1.2], [0, 0.6, 0], std(0xc0262b, 0.5)); box(sl, [0.04, 0.06, 1.25], [-0.22, 0.56, 0], std(0x333, 0.4, { metalness: 0.6 })); box(sl, [0.04, 0.06, 1.25], [0.22, 0.56, 0], std(0x333, 0.4, { metalness: 0.6 })); }
  homes.holt = house(HOLT[0], HOLT[1], { w: 7, h: 4.6, color: 0x7d9a7d });

  // woods across the road (dark pines, snow-capped) + a few behind the houses
  const pm = { bark, needles: std(0x1d3324, 0.9), snow: snowM };
  for (let i = 0; i < 70; i++) pine(g, -90 + i * 2.6 + rnd() * 1.5, 9 + rnd() * 18, 7 + rnd() * 5, pm);
  for (let i = 0; i < 30; i++) pine(g, -90 + i * 6 + rnd() * 3, -22 - rnd() * 8, 8 + rnd() * 4, pm);
  // deep-woods clearing (ending): a ring of tall pines around (0, 52), open towards the city side (the path in)
  for (let i = 0; i < 46; i++) { const ang = i / 46 * Math.PI * 2, r = 19 + rnd() * 6; if (Math.cos(ang) < -0.93) continue;
    pine(g, Math.sin(ang) * r, 52 + Math.cos(ang) * r, 9 + rnd() * 5, pm); }
  for (let i = 0; i < 16; i++) { const x = (i % 2 ? 1 : -1) * (8 + rnd() * 4), z = 26 + i * 0.6; pine(g, x, z, 8 + rnd() * 4, pm); }

  // street lamps on our side
  const poleM = std(0x222428, 0.5, { metalness: 0.6 });
  const lamps = [];
  for (let i = -5; i <= 5; i++) {
    const x = i * 12 + 6, z = -4.3;
    box(g, [0.14, 5.0, 0.14], [x, 2.5, z], poleM); box(g, [0.1, 0.1, 1.0], [x, 4.95, z + 0.45], poleM);
    const headM = new THREE.MeshStandardMaterial({ color: 0xffe2b0, emissive: 0xffc070, emissiveIntensity: 3 });
    const hd = new THREE.Mesh(new THREE.CylinderGeometry(0.26, 0.12, 0.2, 16), headM); hd.position.set(x, 4.8, z + 0.9); g.add(hd);
    const light = Math.abs(x - 6) < 30 ? new THREE.SpotLight(0xffc890, 40, 14, 0.95, 0.6, 1.5) : null;
    if (light) { light.position.set(x, 4.7, z + 0.9); light.target.position.set(x, 0, z + 1.4); g.add(light, light.target); }
    lamps.push({ headM, light });
  }
  const setLamps = (k) => lamps.forEach(l => { l.headM.emissiveIntensity = 3 * k; if (l.light) l.light.intensity = 40 * k; });

  // the rule sign at the end of the street (all text readable)
  const signTex = canvasTex(1024, 640, (c, w, h) => {
    c.fillStyle = '#e9e3cf'; c.fillRect(0, 0, w, h); c.strokeStyle = '#2b2b2b'; c.lineWidth = 18; c.strokeRect(9, 9, w - 18, h - 18);
    c.fillStyle = '#7a1414'; c.font = '86px Lilita One'; c.textAlign = 'center'; c.fillText('CITY RULE', w / 2, 120);
    c.fillStyle = '#1d1d1d'; c.font = '62px Lilita One';
    ['IF YOUR SNOWMAN', 'TURNS TO FACE YOUR HOUSE,'].forEach((s, i) => c.fillText(s, w / 2, 230 + i * 78));
    c.fillStyle = '#c41a1a'; c.fillText('SOMEONE INSIDE', w / 2, 400);
    c.fillStyle = '#1d1d1d'; c.fillText('IS GONE BY MORNING.', w / 2, 478);
    c.font = '44px Lilita One'; c.fillStyle = '#555'; c.fillText('SMASH IT. FAST.', w / 2, 570);
  });
  const sign = new THREE.Group(); sign.position.set(-8, 0, -4.6); g.add(sign);
  box(sign, [0.12, 2.6, 0.12], [-0.9, 1.3, 0], poleM); box(sign, [0.12, 2.6, 0.12], [0.9, 1.3, 0], poleM);
  const board = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 1.375), new THREE.MeshStandardMaterial({ map: signTex, roughness: 0.8 }));
  board.position.set(0, 2.0, 0.08); sign.add(board);
  box(sign, [2.3, 1.45, 0.1], [0, 2.0, 0], std(0x3a3a3a, 0.7));
  box(sign, [2.3, 0.08, 0.2], [0, 2.75, 0.02], snowM);

  // lights
  const hemi = new THREE.HemisphereLight(0xb8c8e8, 0x6c7080, 0.9); g.add(hemi);
  const sun = new THREE.DirectionalLight(0xffffff, 1.6); sun.position.set(-20, 30, 25); sun.target.position.set(0, 0, -8);
  sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0008; sun.shadow.normalBias = 0.05;
  Object.assign(sun.shadow.camera, { left: -30, right: 30, top: 30, bottom: -30, near: 1, far: 120 });
  g.add(sun, sun.target);
  const moonBall = new THREE.Mesh(new THREE.SphereGeometry(3, 32, 16), new THREE.MeshBasicMaterial({ color: 0xdfe8ff }));
  moonBall.position.set(-30, 40, 80); g.add(moonBall);
  return { group: g, homes, panes, lamps, setLamps, hemi, sun, moonBall, sign, board, snowM };
}

// ---------------------------------------------------------------- Mia's room (Short #1 bedroom re-dressed)
export async function buildMiaRoom(scene) {
  const R = await buildBedroom(scene);
  R.SM.visible = false; R.standMirror.visible = false; R.sheetOnFloor.visible = false;
  const g = R.group;
  // ---- cozy wooden-house interior (Harish: "change the room interior to something like a wooden house") ----
  const P = R.parts;
  const logs = await pbr('old_planks_02', { repeat: [2.2, 6], color: 0xe0b48a });
  [logs.map, logs.normalMap, logs.roughnessMap].forEach(t => { if (t) { t.center.set(0.5, 0.5); t.rotation = Math.PI / 2; } });
  P.WallBack.material = logs; P.WallLeft.material = logs; P.WallRight.material = logs;
  P.Floor.material = await pbr('dark_planks', { repeat: [3, 3], color: 0xd9a97a });
  if (P.Baseboard) P.Baseboard.material = std(0x5a3a22, 0.7);
  const beamM = std(0x6b4326, 0.75), darkW = std(0x4a2c18, 0.8), pine2 = std(0xb07a4a, 0.7);
  // ceiling boards + exposed beams + corner posts
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(5, 5), await pbr('dark_planks', { repeat: [2, 2], color: 0xc89466 }));
  ceil.rotation.x = Math.PI / 2; ceil.position.set(0, 3.0, 0); g.add(ceil);
  for (const z of [-1.6, -0.2, 1.2]) box(g, [5, 0.2, 0.18], [0, 2.9, z], beamM);
  box(g, [0.18, 0.2, 5], [0, 2.78, 0], beamM);
  for (const [x, z] of [[-2.42, -2.42], [2.42, -2.42]]) box(g, [0.18, 3, 0.18], [x, 1.5, z], beamM);
  box(g, [5, 0.12, 0.08], [0, 0.95, -2.44], darkW);                      // chair rail along the back wall
  // window trim + sill with a candle
  box(g, [1.6, 0.08, 0.22], [-0.3, 1.0, -2.36], pine2); box(g, [1.7, 0.1, 0.1], [-0.3, 2.55, -2.44], pine2);
  const candleM = new THREE.MeshStandardMaterial({ color: 0xfff2d8, emissive: 0xffb050, emissiveIntensity: 0.6 });
  const cnd = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.14, 12), candleM); cnd.position.set(0.2, 1.11, -2.34); g.add(cnd);
  // bookshelf on the right wall with books
  const shelf = new THREE.Group(); shelf.position.set(2.3, 0, -0.6); shelf.rotation.y = -Math.PI / 2; g.add(shelf);
  box(shelf, [1.1, 1.7, 0.32], [0, 0.85, 0], darkW);
  const bookCols = [0xb23a3a, 0x2f5d9e, 0xe0b040, 0x3f8a4f, 0x8a4fa0, 0xd8743a];
  for (let r = 0; r < 4; r++) { box(shelf, [1.0, 0.03, 0.3], [0, 0.2 + r * 0.4, 0.02], pine2); let x = -0.45;
    while (x < 0.42) { const w = 0.04 + ((x * 97 + r) % 0.05 + 0.05) * 0.6, h = 0.22 + ((x * 31 + r * 7) % 0.1);
      box(shelf, [w, h, 0.22], [x + w / 2, 0.215 + r * 0.4 + h / 2, 0.04], std(bookCols[Math.abs(Math.round(x * 40 + r)) % 6], 0.7)); x += w + 0.008; } }
  // little Christmas tree with lights in the front-right corner
  const tree = new THREE.Group(); tree.position.set(-1.95, 0, 1.75); g.add(tree);
  box(tree, [0.36, 0.3, 0.36], [0, 0.15, 0], std(0xb23a3a, 0.6));
  const needle = std(0x245a34, 0.9);
  for (let i = 0; i < 4; i++) { const c = new THREE.Mesh(new THREE.ConeGeometry(0.62 - i * 0.12, 0.55, 18), needle); c.position.y = 0.55 + i * 0.32; c.castShadow = true; tree.add(c); }
  const star = new THREE.Mesh(new THREE.OctahedronGeometry(0.09), new THREE.MeshStandardMaterial({ color: 0xffd860, emissive: 0xffc030, emissiveIntensity: 1.2 })); star.position.y = 1.78; tree.add(star);
  const bulbCols = [0xff4040, 0x40c0ff, 0xffd040, 0x60ff80];
  for (let i = 0; i < 26; i++) { const a = i * 2.39, y = 0.45 + (i / 26) * 1.2, r = 0.5 - (i / 26) * 0.38;
    const b = new THREE.Mesh(new THREE.SphereGeometry(0.03, 8, 6), new THREE.MeshStandardMaterial({ color: bulbCols[i % 4], emissive: bulbCols[i % 4], emissiveIntensity: 1.4 }));
    b.position.set(Math.sin(a) * r, y, Math.cos(a) * r); tree.add(b); }
  const treeGlow = new THREE.PointLight(0xffc890, 1.6, 3.5, 1.8); treeGlow.position.set(-1.7, 1.0, 1.5); g.add(treeGlow);
  // presents under the tree
  [[-1.45, 2.05, 0x2f5d9e], [-2.15, 1.15, 0xe0b040], [-1.4, 1.4, 0x3f8a4f]].forEach(([x, z, c]) => box(g, [0.26, 0.2, 0.26], [x, 0.1, z], std(c, 0.6)));
  // stockings + framed drawings on the left wall, round braided rug
  [[-2.44, 1.75, -0.6, 0xc0262b], [-2.44, 1.75, -0.1, 0x3f8a4f]].forEach(([x, y, z, c]) => { box(g, [0.04, 0.32, 0.14], [x + 0.03, y, z], std(c, 0.9)); box(g, [0.04, 0.08, 0.16], [x + 0.03, y + 0.17, z], std(0xf3f0ea, 0.9)); });
  const frameTex = (col) => new THREE.MeshStandardMaterial({ color: col, roughness: 0.8 });
  [[-2.46, 1.9, 0.9, 0x9ed0f0], [-2.46, 1.55, 1.4, 0xf0c0d8]].forEach(([x, y, z, c]) => { box(g, [0.04, 0.42, 0.34], [x, y, z], darkW); box(g, [0.02, 0.34, 0.26], [x + 0.025, y, z], frameTex(c)); });
  const rug = new THREE.Mesh(new THREE.CircleGeometry(0.95, 40), std(0x9c4a3a, 1)); rug.rotation.x = -Math.PI / 2; rug.position.set(0.35, 0.012, 0.35); rug.receiveShadow = true; g.add(rug);
  const rug2 = new THREE.Mesh(new THREE.RingGeometry(0.55, 0.7, 40), std(0xe0b070, 1)); rug2.rotation.x = -Math.PI / 2; rug2.position.set(0.35, 0.014, 0.35); g.add(rug2);
  if (P.Rug) P.Rug.visible = false;
  // any remaining painted (lilac) wall from the Short #1 room becomes log wall too
  g.traverse(o => { if (o.isMesh && o.material && o.material.map && o.material.color && /beige_wall/.test(o.material.map.image?.src || '')) o.material = logs; });
  // toy blocks + a wooden rocking horse-ish stool
  [[0.9, -0.5, 0xe04a4a], [1.05, -0.4, 0x4a8ae0], [0.97, -0.45, 0xf0c040]].forEach(([x, z, c], i) => box(g, [0.12, 0.12, 0.12], [x, 0.06 + (i === 2 ? 0.12 : 0), z], std(c, 0.6)));
  // heater under the window with a dial
  const heater = new THREE.Group(); heater.position.set(0.75, 0, -2.3); g.add(heater);
  box(heater, [0.9, 0.55, 0.16], [0, 0.4, 0], std(0xe8e4dc, 0.5, { metalness: 0.2 }));
  for (let i = 0; i < 7; i++) box(heater, [0.06, 0.45, 0.02], [-0.36 + i * 0.12, 0.4, 0.09], std(0xcfcac0, 0.5));
  const dialTex = canvasTex(128, 128, (c) => {
    c.fillStyle = '#222'; c.beginPath(); c.arc(64, 64, 60, 0, 7); c.fill();
    c.fillStyle = '#fff'; c.font = '26px Lilita One'; c.textAlign = 'center'; c.fillText('MIN', 40, 110); c.fillStyle = '#ff3b2f'; c.fillText('MAX', 92, 110);
    c.strokeStyle = '#ff3b2f'; c.lineWidth = 9; c.beginPath(); c.moveTo(64, 64); c.lineTo(108, 30); c.stroke();
  });
  const dial = new THREE.Mesh(new THREE.CircleGeometry(0.07, 24), new THREE.MeshBasicMaterial({ map: dialTex }));
  dial.position.set(0.34, 0.6, 0.092); heater.add(dial);
  // window drops (water running down the inside of the glass)
  const drops = new THREE.Group(); drops.position.set(-0.3, 1.68, -2.33); g.add(drops); drops.visible = false;
  const dropM = new THREE.MeshStandardMaterial({ color: 0xbfd6ff, roughness: 0.05, metalness: 0.1, transparent: true, opacity: 0.8 });
  for (let i = 0; i < 26; i++) { const d = new THREE.Mesh(new THREE.CapsuleGeometry(0.008, 0.06 + rnd() * 0.12, 4, 8), dropM); d.position.set(-0.6 + rnd() * 1.2, -0.6 + rnd() * 1.2, 0.01); drops.add(d); }
  // Harish (v3 notes 53/54): a real bedroom door (ajar, panelled) and a wooden cupboard in view of the creature's corner
  if (R.door) R.door.visible = false;
  { const dm = std(0x7a4e2c, 0.65), dk = std(0x4a2c18, 0.7), brass = std(0xc9a24a, 0.3, { metalness: 0.8 });
    const hinge = new THREE.Group(); hinge.position.set(2.43, 0, 1.2); hinge.rotation.y = 0.6; g.add(hinge);
    box(hinge, [0.045, 1.99, 0.85], [-0.03, 1.0, -0.455], dm);   // v9: gaps off the jamb + lintel (joint flicker, shot 44)
    for (const [y, h] of [[1.5, 0.7], [0.55, 0.7]]) box(hinge, [0.06, h, 0.6], [-0.03, y, -0.44], dk);
    const kb = new THREE.Mesh(new THREE.SphereGeometry(0.035, 10, 8), brass); kb.position.set(-0.08, 1.0, -0.8); hinge.add(kb);
    const cup = new THREE.Group(); cup.position.set(-0.55, 0, 2.18); g.add(cup);
    box(cup, [1.0, 2.05, 0.55], [0, 1.025, 0], dm); box(cup, [1.06, 0.08, 0.6], [0, 2.08, 0], dk); box(cup, [1.02, 0.1, 0.57], [0, 0.05, 0], dk);
    for (const sx of [-0.245, 0.245]) { box(cup, [0.46, 1.8, 0.03], [sx, 1.08, -0.285], std(0x8a5a34, 0.6)); box(cup, [0.34, 1.2, 0.02], [sx, 1.2, -0.302], dk);
      const k2 = new THREE.Mesh(new THREE.SphereGeometry(0.025, 8, 6), brass); k2.position.set(sx * 0.2, 1.1, -0.31); cup.add(k2); } }
  // realistic melt (Harish note 40): a frost sheet on the glass that thaws from the middle out, drops that bead,
  // grow and run down leaving wet streaks, and a puddle spreading on the sill.
  const frostCv = document.createElement('canvas'); frostCv.width = 256; frostCv.height = 320;
  { const c = frostCv.getContext('2d'); c.fillStyle = 'rgba(235,244,255,0.75)'; c.fillRect(0, 0, 256, 320);
    c.strokeStyle = 'rgba(255,255,255,0.9)'; c.lineWidth = 1.2;
    for (let i = 0; i < 140; i++) { let x = rnd() * 256, y = rnd() * 320, a = rnd() * 6.28; c.beginPath(); c.moveTo(x, y);
      for (let j = 0; j < 6; j++) { x += Math.cos(a) * 9; y += Math.sin(a) * 9; a += (rnd() - 0.5) * 1.2; c.lineTo(x, y); } c.stroke(); } }
  const frostTex = new THREE.CanvasTexture(frostCv); frostTex.colorSpace = THREE.SRGBColorSpace;
  const frostMat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { map: { value: frostTex }, k: { value: 0 } },
    vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }',
    fragmentShader: `uniform sampler2D map; uniform float k; varying vec2 vUv;
      float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233))) * 43758.5453); }
      float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x), mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x), f.y); }
      void main(){ vec4 c = texture2D(map, vUv); float d = length((vUv - vec2(0.5, 0.45)) * vec2(1., 0.8));
        float edge = d + 0.18 * n(vUv * 9.) + 0.08 * n(vUv * 31.); float melt = k * 0.95;
        float a = smoothstep(melt - 0.05, melt + 0.05, edge); float rim = smoothstep(0.09, 0., abs(edge - melt)) * step(0.01, k);
        gl_FragColor = vec4(mix(c.rgb, vec3(0.75,0.85,1.), rim), c.a * a + rim * 0.35); }` });
  const frost = new THREE.Mesh(new THREE.PlaneGeometry(1.22, 1.45), frostMat); frost.position.set(-0.3, 1.68, -2.335); frost.renderOrder = 2; g.add(frost); frost.visible = false;
  const runM = new THREE.MeshStandardMaterial({ color: 0xd8e8ff, roughness: 0.02, metalness: 0.2, transparent: true, opacity: 0.55, depthWrite: false });
  const runs = new THREE.Group(); runs.position.set(-0.3, 1.68, -2.325); g.add(runs); runs.visible = false;
  const RUN = [];
  for (let i = 0; i < 34; i++) {
    const bead = new THREE.Mesh(new THREE.SphereGeometry(0.011 + rnd() * 0.008, 10, 8), dropM); bead.scale.z = 0.5;
    const trail = new THREE.Mesh(new THREE.PlaneGeometry(0.012, 1), runM);
    runs.add(bead, trail); RUN.push({ bead, trail, x: -0.56 + rnd() * 1.12, y0: -0.2 + rnd() * 0.85, t0: rnd() * 0.7, sp: 0.25 + rnd() * 0.6, wob: rnd() * 6 });
  }
  const puddle = new THREE.Mesh(new THREE.CircleGeometry(0.5, 24), runM); puddle.rotation.x = -Math.PI / 2; puddle.scale.set(1.4, 0.25, 1); puddle.position.set(-0.3, 1.056, -2.3); g.add(puddle); puddle.visible = false;
  const melt = (k, t) => {           // k: 0..1 melt progress; t: seconds (for running drops)
    frost.visible = runs.visible = puddle.visible = true; frostMat.uniforms.k.value = k;
    for (const r of RUN) {
      const a = Math.max(0, k - r.t0 * 0.5) * 2.2;            // when this drop starts running
      const y = r.y0 - a * r.sp * (0.6 + 0.4 * Math.abs(Math.sin(t * 3 + r.wob))), yy = Math.max(-0.7, y);
      const x = r.x + 0.01 * Math.sin(yy * 25 + r.wob);
      r.bead.visible = r.trail.visible = k > r.t0 * 0.5; r.bead.position.set(x, yy, 0.004); r.bead.scale.y = 1 + Math.min(1, a) * 0.8;
      const L = Math.max(0.001, r.y0 - yy); r.trail.scale.y = L; r.trail.position.set(x, yy + L / 2, 0.002);
    }
    puddle.scale.set(1.4 * (0.2 + 0.8 * k), 0.25 * (0.3 + 0.7 * k), 1);
  };
  const meltOff = () => { frost.visible = runs.visible = puddle.visible = false; };
  // long thin wet footprints from the window to the door
  const prints = new THREE.Group(); g.add(prints); prints.visible = false;
  const pm = new THREE.MeshStandardMaterial({ color: 0x1a1410, roughness: 0.15, transparent: true, opacity: 0.55, depthWrite: false });
  for (let i = 0; i < 9; i++) {
    const p = new THREE.Mesh(new THREE.PlaneGeometry(0.11, 0.42), pm); p.rotation.x = -Math.PI / 2;
    const t = i / 8, x = -0.2 + t * 2.4 + (i % 2 ? 0.12 : -0.12), z = -1.6 + t * 2.3;
    p.position.set(x, 0.012 + i * 0.0005, z); p.rotation.z = -Math.atan2(2.4, 2.3); prints.add(p);
  }
  // snow drift (morning after)
  const drift = new THREE.Group(); g.add(drift); drift.visible = false;
  const sm = SNOW();
  for (const [x, z, r, h] of [[-0.4, -1.9, 1.0, 0.35], [0.6, -1.6, 0.8, 0.25], [-1.85, -0.9, 0.7, 0.3], [0.2, -0.6, 1.1, 0.18], [1.4, 0.4, 0.9, 0.2]]) mound(drift, x, z, r, h, sm);
  const snowOnBed = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), sm);
  snowOnBed.material = sm.clone(); snowOnBed.material.polygonOffset = true; snowOnBed.material.polygonOffsetFactor = -2; snowOnBed.material.polygonOffsetUnits = -2;
  snowOnBed.scale.set(0.5, 0.07, 0.7); snowOnBed.position.set(-1.85, 0.9, -0.95);   // not added: the quilt itself turns to snow (snowQuilt, v9 note 81)
  return { ...R, heater, drops, prints, drift, melt, meltOff };
}

// ---------------------------------------------------------------- props
export function makeShovel() {
  const g = new THREE.Group();
  const wood = std(0x7a5232, 0.7), metal = std(0x9aa0a8, 0.35, { metalness: 0.8 });
  const h = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, 1.2, 10), wood); h.position.y = 0.6; g.add(h);
  const grip = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.04, 0.04), std(0x222222, 0.6)); grip.position.y = 1.2; g.add(grip);
  const blade = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.4, 0.03), metal); blade.position.y = -0.18; g.add(blade);
  g.traverse(o => { if (o.isMesh) o.castShadow = true; });
  return g;   // origin at the handle bottom / blade top; +Y up the handle
}
export function makeTorch() {
  const g = new THREE.Group();
  const h = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.035, 0.7, 8), std(0x5a3a22, 0.8)); h.position.y = 0.35; g.add(h);
  const rag = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.045, 0.12, 8), std(0x3a2a1a, 0.9)); rag.position.y = 0.72; g.add(rag);
  const flame = new THREE.Mesh(new THREE.ConeGeometry(0.07, 0.24, 10), new THREE.MeshBasicMaterial({ color: 0xffa030 })); flame.position.y = 0.9; g.add(flame);
  const core = new THREE.Mesh(new THREE.ConeGeometry(0.035, 0.13, 8), new THREE.MeshBasicMaterial({ color: 0xffef9a })); core.position.y = 0.86; g.add(core);
  return { group: g, flame: [flame, core] };
}
export function makeScarf() {
  const g = new THREE.Group(), m = std(0xc0262b, 0.95);
  const a = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.025, 0.16), m); a.rotation.y = 0.4; g.add(a);
  const b = new THREE.Mesh(new THREE.BoxGeometry(0.6, 0.025, 0.15), m); b.position.set(0.3, 0.01, 0.25); b.rotation.y = -0.9; g.add(b);
  g.traverse(o => { if (o.isMesh) o.receiveShadow = o.castShadow = true; });
  return g;
}
export function makeCoal(r = 0.045) { const m = new THREE.Mesh(new THREE.DodecahedronGeometry(r, 0), std(0x0d0d10, 0.9)); m.castShadow = true; return m; }
export function makeCarrot() {
  const m = new THREE.Mesh(new THREE.ConeGeometry(0.035, 0.22, 10), std(0xf07a1a, 0.6)); m.rotation.z = Math.PI / 2; m.castShadow = true; return m;
}
export function snowChunks(n = 14, s = 5) {
  const g = new THREE.Group(), m = SNOW(); let k = s;
  const r = () => (k = (k * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < n; i++) { const c = new THREE.Mesh(new THREE.DodecahedronGeometry(0.08 + r() * 0.14, 1), m); c.position.set((r() - 0.5) * 1.6, 0.06 + r() * 0.05, (r() - 0.5) * 1.6); c.castShadow = true; g.add(c); }
  const red = std(0xd81b20, 0.35);
  for (let i = 0; i < 5; i++) { const b = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.015, 12), red); b.position.set((r() - 0.5) * 1.8, 0.01, (r() - 0.5) * 1.8); g.add(b); }
  return g;
}
export function tracks(n = 12) {
  const g = new THREE.Group(), dark = std(0xaab4c4, 0.9);
  for (let i = 0; i < n; i++) {
    const roundHole = new THREE.Mesh(new THREE.CircleGeometry(0.22, 20), dark); roundHole.rotation.x = -Math.PI / 2; roundHole.position.set(-0.5, 0.012, -i * 0.9); g.add(roundHole);
    const long = new THREE.Mesh(new THREE.PlaneGeometry(0.12, 0.55), dark); long.rotation.x = -Math.PI / 2; long.position.set(0.6 + (i % 2 ? 0.15 : -0.15), 0.012, -i * 1.3); g.add(long);
  }
  return g;
}
