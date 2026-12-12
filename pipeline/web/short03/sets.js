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
    return { group: hg, door, porchLight: pl, porchL, panes: ps, w, h, d, x, z };
  }
  for (let i = -5; i <= 5; i++) {
    if (i === 0 || i === 1) continue;
    house(i * 12, -12, { w: 6.4 + rnd() * 1.5, h: 4.3 + rnd() * 1.0 });
  }
  homes.ours = house(OURS[0], OURS[1], { w: 7.5, h: 4.8, color: 0x9bb5c9 });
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
  snowOnBed.scale.set(0.65, 0.12, 0.8); snowOnBed.position.set(-1.85, 0.86, -0.9); drift.add(snowOnBed);
  return { ...R, heater, drops, prints, drift };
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
