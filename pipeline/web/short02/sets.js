// Sets for Short #2 "The Ice Cream Truck Only Comes At Midnight".
//   bedroom  at the origin   (Short #1's kids' room: Mia's bed, digital clock, window with Mom's coin taped on)
//   kitchen  at x = -20      (fridge with the three rules)
//   street   at z = -150     (Sam's house on the north side, Leo's house across the road, controllable streetlights)
import * as THREE from 'three';
import { pbr, foliage, propKit } from '../lib/look.js';
import { windowTexture } from '../lib/fx.js';
import { buildBedroom } from '../short01/sets.js';

export const KX = -20, SZ = -150;
// Street layout (street-local x, z; add SZ to z for world): road along X, centre line z = 0.
export const SAM_HOUSE = [-2, -12], LEO_HOUSE = [8, 12];
export const LANE_E = 1.8, LANE_W = -1.8;           // truck lanes: heading +X (window faces Leo's side), heading -X (window faces Sam's)

function box(g, size, pos, mat, { rotY = 0, cast = true, receive = true } = {}) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(...size), mat);
  m.position.set(...pos); m.rotation.y = rotY; m.castShadow = cast; m.receiveShadow = receive;
  g.add(m); return m;
}
const std = (color, roughness = 0.8, extra = {}) => new THREE.MeshStandardMaterial({ color, roughness, ...extra });
function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
}
const FONT = 'Lilita One';

// ---------------------------------------------------------------- bedroom
export async function buildRoom(scene) {
  const R = await buildBedroom(scene);
  R.SM.visible = false;                       // no magic mirror in this story (and it saves a render pass)
  R.standMirror.visible = false;
  // Mom's gold coin, taped to the window glass
  const coin = new THREE.Group();
  const disc = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.045, 0.006, 32),
    new THREE.MeshStandardMaterial({ color: 0xffc83a, metalness: 0.6, roughness: 0.3, emissive: 0x8a5a00, emissiveIntensity: 0.9 }));
  disc.rotation.x = Math.PI / 2; coin.add(disc);
  const star = new THREE.Mesh(new THREE.CircleGeometry(0.028, 5), new THREE.MeshStandardMaterial({ color: 0xd99a10, metalness: 1, roughness: 0.4 }));
  star.position.z = 0.0035; coin.add(star);
  const tapeM = new THREE.MeshStandardMaterial({ color: 0xf4efd8, roughness: 0.6, transparent: true, opacity: 0.75 });
  const tapes = [];
  for (const [r, y] of [[0.5, 0.02], [-0.5, -0.02]]) { const t = new THREE.Mesh(new THREE.PlaneGeometry(0.11, 0.03), tapeM); t.rotation.z = r; t.position.set(0, y, 0.005); coin.add(t); tapes.push(t); }
  coin.position.set(-0.3, 1.55, -2.34); R.group.add(coin);
  const coinLight = new THREE.PointLight(0xffd27a, 0.04, 1.2, 2); coinLight.position.set(-0.3, 1.6, -1.7); R.group.add(coinLight);
  // Sam's bed along the right side of the room (simple, so the room reads as shared)
  const frame = std(0x5a3c28, 0.6);
  box(R.group, [1.0, 0.35, 2.0], [1.8, 0.25, -1.3], frame);
  box(R.group, [0.95, 0.16, 1.95], [1.8, 0.5, -1.3], std(0xeee8de, 0.9));
  box(R.group, [0.98, 0.1, 1.3], [1.8, 0.62, -0.95], std(0x3f6fb0, 0.95));
  box(R.group, [0.6, 0.12, 0.35], [1.8, 0.64, -2.05], std(0xffffff, 0.9));
  box(R.group, [1.0, 0.9, 0.08], [1.8, 0.55, -2.32], frame);
  return { ...R, coin, coinTape: tapes, coinLight };
}

// ---------------------------------------------------------------- kitchen
export async function buildKitchen(scene) {
  const g = new THREE.Group(); g.name = 'kitchen'; g.position.x = KX; scene.add(g);
  const floor = await pbr('wood_floor', { repeat: [3, 3], color: 0xb8a88f });
  const wall = await pbr('beige_wall_001', { repeat: [2.5, 1.5], color: 0xc9d8c4 });
  box(g, [6, 0.05, 6], [0, -0.025, 0], floor);
  box(g, [6, 3, 0.1], [0, 1.5, -2.5], wall); box(g, [0.1, 3, 6], [-2.5, 1.5, 0], wall); box(g, [6, 0.1, 6], [0, 3.02, 0], std(0x3a3a40, 0.9));
  // fridge: retro cream, rounded
  const fr = new THREE.Group(); fr.position.set(0.2, 0, -2.1); g.add(fr);
  const cream = new THREE.MeshPhysicalMaterial({ color: 0xece4cf, roughness: 0.3, clearcoat: 0.6 });
  const body = new THREE.Mesh(new THREE.BoxGeometry(0.9, 1.9, 0.75), cream); body.position.y = 0.95; body.castShadow = body.receiveShadow = true; fr.add(body);
  box(fr, [0.86, 0.02, 0.02], [0, 1.3, 0.38], std(0x8a8478, 0.5));
  box(fr, [0.05, 0.45, 0.06], [0.36, 1.6, 0.41], std(0xc0c4c8, 0.2, { metalness: 1 }));
  box(fr, [0.05, 0.55, 0.06], [0.36, 0.85, 0.41], std(0xc0c4c8, 0.2, { metalness: 1 }));
  // the rules note
  const note = canvasTex(512, 640, (c, w, h) => {
    c.fillStyle = '#fbf6e6'; c.fillRect(0, 0, w, h);
    c.strokeStyle = 'rgba(80,120,200,0.35)'; c.lineWidth = 3; for (let y = 120; y < h; y += 70) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); }
    c.strokeStyle = 'rgba(220,60,60,0.5)'; c.beginPath(); c.moveTo(70, 0); c.lineTo(70, h); c.stroke();
    c.fillStyle = '#b01e1e'; c.font = `68px "${FONT}"`; c.textAlign = 'center'; c.fillText('MIDNIGHT RULES', w / 2, 92);
    c.textAlign = 'left'; c.fillStyle = '#1c2340'; c.font = `46px "${FONT}"`;
    ['1. KEEP A COIN', '    BY YOUR BED', '2. NO FREE SAMPLES', '3. NEVER LOOK IN', '    THE FREEZER'].forEach((l, i) => c.fillText(l, 84, 178 + i * 70 + (i > 1 ? 30 : 0) + (i > 2 ? 30 : 0)));
  });
  const noteM = new THREE.Mesh(new THREE.PlaneGeometry(0.34, 0.425), new THREE.MeshStandardMaterial({ map: note, roughness: 0.8 }));
  noteM.position.set(-0.05, 1.55, 0.381); noteM.rotation.z = -0.04; fr.add(noteM);
  // red marker strikes over each rule (drawn one by one; only the strokes, no pen)
  const sc = document.createElement('canvas'); sc.width = 512; sc.height = 640; const sctx = sc.getContext('2d');
  const strikeTex = new THREE.CanvasTexture(sc); strikeTex.colorSpace = THREE.SRGBColorSpace;
  const strikeM = new THREE.Mesh(new THREE.PlaneGeometry(0.34, 0.425), new THREE.MeshBasicMaterial({ map: strikeTex, transparent: true, depthWrite: false, toneMapped: false }));
  strikeM.position.set(-0.05, 1.55, 0.3825); strikeM.rotation.z = -0.04; fr.add(strikeM);
  const RULE_LINES = [[[178, 380], [248, 330]], [[348, 470]], [[448, 420], [518, 360]]];   // [baseline y, text width] per line
  let lastKey = '';
  const setStrikes = (ps) => {
    const key = ps.map(v => Math.round(Math.max(0, Math.min(1, v)) * 40)).join(',');
    if (key === lastKey) return; lastKey = key;
    sctx.clearRect(0, 0, 512, 640);
    sctx.strokeStyle = 'rgba(214,22,28,0.92)'; sctx.lineCap = 'round'; sctx.lineJoin = 'round'; sctx.lineWidth = 13;
    ps.forEach((pr, r) => {
      pr = Math.max(0, Math.min(1, pr)); if (pr <= 0) return;
      const lines = RULE_LINES[r], tot = lines.reduce((a, l) => a + l[1], 0);
      let left = pr * tot;
      lines.forEach(([y, wdt], li) => {
        if (left <= 0) return; const len = Math.min(wdt, left); left -= len;
        const x0 = 78, yy = y - 15, seed = r * 7 + li * 3;
        sctx.beginPath(); sctx.moveTo(x0, yy + 3);
        for (let x = 0; x <= len; x += 12) sctx.lineTo(x0 + x, yy + 3 - 6 * (x / wdt) + 1.6 * Math.sin(x * 0.07 + seed));
        sctx.stroke();
      });
    });
    strikeTex.needsUpdate = true;
  };
  setStrikes([0, 0, 0]);
  const magCols = [0xff4f6b, 0x4fc3ff, 0xffd84f, 0x7ddc6a];
  [[-0.17, 1.75], [0.08, 1.76], [-0.2, 1.36], [0.1, 1.34]].forEach(([x, y], i) => {
    const m = new THREE.Mesh(new THREE.SphereGeometry(0.03, 12, 8), std(magCols[i], 0.4)); m.scale.z = 0.5; m.position.set(x, y, 0.39); fr.add(m);
  });
  // drawings + an ice cream magnet
  const draw = canvasTex(256, 256, (c) => { c.fillStyle = '#fff'; c.fillRect(0, 0, 256, 256); c.fillStyle = '#ffb3c6'; c.beginPath(); c.arc(128, 90, 50, 0, 7); c.fill(); c.fillStyle = '#d9a35c'; c.beginPath(); c.moveTo(80, 120); c.lineTo(176, 120); c.lineTo(128, 240); c.fill(); });
  const dm = new THREE.Mesh(new THREE.PlaneGeometry(0.22, 0.22), new THREE.MeshStandardMaterial({ map: draw, roughness: 0.8 })); dm.position.set(0.22, 0.9, 0.381); dm.rotation.z = 0.08; fr.add(dm);
  // counters + cabinets + a window with the dark street
  const cab = std(0x6f8f7a, 0.6), top = std(0xd9d4c8, 0.35);
  box(g, [2.2, 0.9, 0.62], [-1.5, 0.45, -2.15], cab); box(g, [2.25, 0.05, 0.66], [-1.5, 0.92, -2.15], top);
  box(g, [2.2, 0.7, 0.36], [-1.5, 2.25, -2.3], cab);
  box(g, [1.6, 0.9, 0.62], [1.6, 0.45, -2.15], cab); box(g, [1.65, 0.05, 0.66], [1.6, 0.92, -2.15], top);
  const win = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 0.8), new THREE.MeshStandardMaterial({ color: 0x0b1020, roughness: 0.1, metalness: 0.4 })); win.position.set(1.6, 1.6, -2.44); g.add(win);
  box(g, [1.2, 0.06, 0.08], [1.6, 1.2, -2.42], std(0xf0ece4, 0.5)); box(g, [1.2, 0.06, 0.08], [1.6, 2.0, -2.42], std(0xf0ece4, 0.5));
  // lights: warm pendant over the counter, cold moon from the window
  const pend = new THREE.PointLight(0xffb36b, 6, 6, 1.6); pend.position.set(-0.8, 2.5, -1.0); pend.castShadow = true; pend.shadow.bias = -0.002; g.add(pend);
  const shade = new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.2, 24, 1, true), std(0x2f4a3c, 0.5, { side: THREE.DoubleSide })); shade.position.set(-0.8, 2.62, -1.0); g.add(shade);
  const moon = new THREE.SpotLight(0x8aa6ff, 8, 8, 0.6, 0.6, 1.2); moon.position.set(1.6, 1.8, -2.3); moon.target.position.set(0.5, 0, 0.5); g.add(moon, moon.target);
  g.add(new THREE.HemisphereLight(0x6070a8, 0x201a18, 0.5));
  return { group: g, fridge: fr, pend, setStrikes, noteMesh: noteM };
}

// ---------------------------------------------------------------- street
export async function buildStreet(scene) {
  const g = new THREE.Group(); g.name = 'street'; g.position.z = SZ; scene.add(g);
  const grass = await pbr('leafy_grass', { repeat: [30, 30], color: 0x58644a });
  const siding = await pbr('dark_planks', { repeat: [3, 2], normalScale: 1.2 });
  const roofTex = await pbr('grey_roof_01', { repeat: [4, 3], normalScale: 1.2 });
  const bark = await pbr('bark_brown_02', { repeat: [1, 3] });
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(140, 80), grass); ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; g.add(ground);
  const asphalt = std(0x1b1d22, 0.55, { metalness: 0.1 }), walk = std(0x5e5e5a, 0.85), lineM = std(0xd8c070, 0.6), curbM = std(0x77756f, 0.8);
  box(g, [140, 0.04, 7.2], [0, 0.02, 0], asphalt, { cast: false });
  for (let i = -12; i < 12; i++) box(g, [1.6, 0.045, 0.14], [i * 6 + 3, 0.025, 0], lineM, { cast: false });
  for (const s of [-1, 1]) {
    box(g, [140, 0.14, 1.8], [0, 0.07, s * 4.5], walk, { cast: false });
    box(g, [140, 0.16, 0.14], [0, 0.08, s * 3.62], curbM, { cast: false });
  }
  // houses
  const palette = [0x8fa6c0, 0xc7a27c, 0x9bb59a, 0xc48b8b, 0xd8cfa8, 0x8b8fb8, 0xb0b0b0];
  const roofCols = [0x5a5f6b, 0x6b4a3a, 0x3f4a5a, 0x584848];
  let seed = 17; const r = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const windows = [], fences = [];
  function house(x, z, rotY, { w = 7, d = 6, h = 4.6, color = null, litAll = null } = {}) {
    const hg = new THREE.Group(); hg.position.set(x, 0, z); hg.rotation.y = rotY; g.add(hg);
    const m = siding.clone(); m.color = new THREE.Color(color ?? palette[Math.floor(r() * palette.length)]);
    box(hg, [w, h, d], [0, h / 2, 0], m);
    const shape = new THREE.Shape(); shape.moveTo(-w / 2 - 0.4, 0); shape.lineTo(w / 2 + 0.4, 0); shape.lineTo(0, h * 0.55); shape.lineTo(-w / 2 - 0.4, 0);
    const rg = new THREE.ExtrudeGeometry(shape, { depth: d + 0.6, bevelEnabled: false }); rg.translate(0, 0, -(d + 0.6) / 2);
    const rm = roofTex.clone(); rm.color = new THREE.Color(roofCols[Math.floor(r() * roofCols.length)]);
    const roof = new THREE.Mesh(rg, rm); roof.position.y = h; roof.castShadow = roof.receiveShadow = true; hg.add(roof);
    box(hg, [0.6, 1.6, 0.6], [w * 0.25, h + 1.2, -d * 0.15], std(0x5a3a2a, 0.9));
    // porch: steps, door, little roof, porch light
    const door = box(hg, [1.0, 2.1, 0.08], [w * 0.22, 1.05 + 0.2, d / 2 + 0.03], std(0x3a2418, 0.6));
    box(hg, [1.8, 0.2, 1.2], [w * 0.22, 0.1, d / 2 + 0.6], std(0x6a625a, 0.9));
    box(hg, [1.9, 0.08, 1.3], [w * 0.22, 2.7, d / 2 + 0.6], std(0x3a3430, 0.8));
    const pl = new THREE.Mesh(new THREE.SphereGeometry(0.09, 12, 8), new THREE.MeshStandardMaterial({ color: 0xffd9a0, emissive: 0xffb060, emissiveIntensity: 3 }));
    pl.position.set(w * 0.22 + 0.7, 2.25, d / 2 + 0.1); hg.add(pl);
    const porchL = new THREE.PointLight(0xffb060, color != null ? 7 : 0, 7, 1.6); porchL.position.set(w * 0.22 + 0.7, 2.1, d / 2 + 0.6); if (color != null) hg.add(porchL);
    const slots = [[-w * 0.28, 1.4], [-w * 0.28, h - 1.15], [w * 0.05, h - 1.15], [w * 0.3, h - 1.15]];
    const panes = [];
    slots.forEach(([wx, wy], i) => {
      const lit = litAll ?? r() > 0.45;
      const tex = windowTexture({ warm: true, figure: false, seed: i + Math.floor(r() * 9) });
      const mat = new THREE.MeshStandardMaterial({ map: tex, emissiveMap: tex, emissive: 0xffffff, emissiveIntensity: lit ? 1.4 : 0, color: lit ? 0xffffff : 0x161a24 });
      const pane = new THREE.Mesh(new THREE.PlaneGeometry(0.95, 1.15), mat); pane.position.set(wx, wy, d / 2 + 0.05); hg.add(pane);
      box(hg, [1.1, 1.3, 0.05], [wx, wy, d / 2 + 0.005], std(0xe8e2d6, 0.6));
      panes.push(mat); windows.push(mat);
    });
    // fence + mailbox
    const fenceM = std(0xe8e2d6, 0.7);
    for (let k = -4; k <= 4; k++) if (Math.abs(k * 0.9 - w * 0.22) > 0.8) box(hg, [0.1, 0.8, 0.06], [k * 0.9, 0.4, d / 2 + 3.6], fenceM);
    box(hg, [8, 0.08, 0.06], [0, 0.65, d / 2 + 3.6], fenceM); box(hg, [8, 0.08, 0.06], [0, 0.3, d / 2 + 3.6], fenceM);
    fences.push({ x, z: z + Math.cos(rotY) * (d / 2 + 3.6) });
    return { group: hg, door, porchLight: pl, panes };
  }
  const homes = {};
  for (let i = -4; i <= 4; i++) for (const s of [-1, 1]) {
    const x = i * 11 + (s > 0 ? 8 : -2), z = s * 12;
    if (i === 0) continue;
    house(x, z, s > 0 ? Math.PI : 0, { w: 6 + r() * 2, d: 5 + r() * 1.5, h: 4 + r() * 1.4 });
  }
  homes.sam = house(SAM_HOUSE[0], SAM_HOUSE[1], 0, { w: 7.5, d: 6, h: 4.8, color: 0x9bb5c9, litAll: false });
  homes.leo = house(LEO_HOUSE[0], LEO_HOUSE[1], Math.PI, { w: 7, d: 6, h: 4.5, color: 0xd8b98a, litAll: false });
  homes.sam.panes[2].emissiveIntensity = 1.2;   // Sam + Mia's bedroom window (upstairs, middle)
  homes.leo.panes[1].emissiveIntensity = 1.0;

  // streetlights: index from west to east, both sides. setLights(fn(i, x, side) -> 0..1)
  const poleM = std(0x222428, 0.5, { metalness: 0.6 });
  const lamps = [];
  for (let i = -6; i <= 6; i++) for (const s of [-1, 1]) {
    const x = i * 10 + (s > 0 ? 5 : 0), z = s * 4.2;
    box(g, [0.14, 5.2, 0.14], [x, 2.6, z], poleM); box(g, [0.1, 0.1, 1.1], [x, 5.15, z - s * 0.5], poleM);
    const headM = new THREE.MeshStandardMaterial({ color: 0xffe2b0, emissive: 0xffc070, emissiveIntensity: 4 });
    const hd = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.12, 0.22, 16), headM); hd.position.set(x, 4.98, z - s * 1.0); g.add(hd);
    let light = null;
    if (Math.abs(x - 3) < 16) { light = new THREE.SpotLight(0xffb870, 70, 16, 0.95, 0.6, 1.5); light.position.set(x, 4.85, z - s * 1.0); light.target.position.set(x, 0, z - s * 1.6); g.add(light, light.target); }
    const pool = new THREE.Mesh(new THREE.CircleGeometry(3.2, 32), new THREE.MeshBasicMaterial({ color: 0xffb060, transparent: true, opacity: 0.08, depthWrite: false, blending: THREE.AdditiveBlending }));
    pool.rotation.x = -Math.PI / 2; pool.position.set(x, 0.05, z - s * 1.4); g.add(pool);
    lamps.push({ x, side: s, headM, light, pool, level: 1 });
  }
  const setLights = (fn, lightScale = 1) => lamps.forEach((l, i) => {
    const k = Math.max(0, Math.min(1, fn(l, i)));
    l.level = k; l.headM.emissiveIntensity = 4 * k; l.headM.color.setScalar(0.25 + 0.75 * k);
    if (l.light) l.light.intensity = 70 * k * lightScale; l.pool.material.opacity = 0.08 * k;
  });
  // trees, bushes, parked bike, trash cans
  const treeCols = [0x1f3320, 0x2a3f22, 0x17261a, 0x33452a];
  for (let i = 0; i < 22; i++) {
    const x = -60 + i * 5.7 + (r() - 0.5) * 2, s = i % 2 ? 1 : -1, z = s * (7 + r() * 1.5);
    if (Math.abs(x - SAM_HOUSE[0]) < 3 || Math.abs(x - LEO_HOUSE[0]) < 3) continue;
    const t = new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.3, 3.2, 8), bark); t.position.set(x, 1.6, z); t.castShadow = true; g.add(t);
    foliage(g, { center: [x, 4.1, z], radii: [1.7, 1.9, 1.7], count: 520, colors: treeCols, core: 0x0c140c, seed: 60 + i, size: [0.25, 0.45] });
  }
  const prop = await propKit();
  prop(g, 'TrashCan', { at: [SAM_HOUSE[0] - 3, 0.14, -5.3] });
  prop(g, 'TrashCan', { at: [LEO_HOUSE[0] + 3.2, 0.14, 5.3] });
  // Leo's bike on his lawn
  const bikeM = std(0xd8452b, 0.4, { metalness: 0.5 });
  const bike = new THREE.Group(); bike.position.set(LEO_HOUSE[0] - 2.2, 0, 7.5); bike.rotation.set(0, 0.6, 1.35); g.add(bike);
  for (const dx of [-0.5, 0.5]) { const w = new THREE.Mesh(new THREE.TorusGeometry(0.33, 0.04, 8, 24), std(0x111111, 0.8)); w.position.set(dx, 0.35, 0); bike.add(w); }
  box(bike, [1.0, 0.06, 0.06], [0, 0.55, 0], bikeM); box(bike, [0.06, 0.4, 0.06], [0.3, 0.75, 0], bikeM);
  // moon + moonlight + sky fill
  const moonBall = new THREE.Mesh(new THREE.SphereGeometry(4, 32, 16), new THREE.MeshBasicMaterial({ color: 0xdfe8ff }));
  moonBall.position.set(-30, 45, -90); g.add(moonBall);
  const moonL = new THREE.DirectionalLight(0x8fa8ff, 0.9); moonL.position.set(-25, 40, -30); moonL.target.position.set(0, 0, 0);
  moonL.castShadow = true; moonL.shadow.mapSize.set(2048, 2048); moonL.shadow.bias = -0.001; moonL.shadow.normalBias = 0.05;
  Object.assign(moonL.shadow.camera, { left: -30, right: 30, top: 30, bottom: -30, near: 1, far: 120 });
  g.add(moonL, moonL.target);
  const hemi = new THREE.HemisphereLight(0x51608f, 0x141016, 0.45); g.add(hemi);
  // dawn version of the sky light (for "In the morning")
  const sun = new THREE.DirectionalLight(0xffd2a8, 0); sun.position.set(20, 25, -30); sun.target.position.set(0, 0, 0); g.add(sun, sun.target);
  return { group: g, homes, lamps, setLights, moonL, hemi, sun, moonBall, windows, fences };
}

// ---------------------------------------------------------------- fog puffs (freezer fog, ground fog)
let _puff = null;
function puffTex() {
  if (_puff) return _puff;
  const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d');
  const grd = g.createRadialGradient(64, 64, 0, 64, 64, 64); grd.addColorStop(0, 'rgba(255,255,255,0.9)'); grd.addColorStop(0.5, 'rgba(255,255,255,0.35)'); grd.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = grd; g.fillRect(0, 0, 128, 128);
  _puff = new THREE.CanvasTexture(c); return _puff;
}
// n sprites that flow from `origin` along `dir` and spread, looping. update(t, amount 0..1)
export function fogFlow(parent, { n = 60, origin = [0, 1, 0], dir = [-1, -0.2, 0], spread = 1.6, size = [0.8, 2.6], life = 3.5, color = 0xcfe6ff, opacity = 0.35, seed = 3 } = {}) {
  let s = seed; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const sprites = [];
  for (let i = 0; i < n; i++) {
    const m = new THREE.SpriteMaterial({ map: puffTex(), color, transparent: true, opacity: 0, depthWrite: false });
    const sp = new THREE.Sprite(m); parent.add(sp);
    sprites.push({ sp, ph: rnd(), dx: (rnd() - 0.5) * spread, dz: (rnd() - 0.5) * spread, sz: size[0] + rnd() * (size[1] - size[0]), rot: rnd() * 6 });
  }
  const O = new THREE.Vector3(...origin), D = new THREE.Vector3(...dir);
  return {
    sprites,
    update(t, amount = 1) {
      for (const p of sprites) {
        const a = ((t / life) + p.ph) % 1;
        const pos = O.clone().addScaledVector(D, a * life * 0.6);
        pos.x += p.dx * a; pos.z += p.dz * a; pos.y = Math.max(0.15, pos.y + 0.1 * Math.sin(t + p.rot));
        p.sp.position.copy(pos);
        const k = p.sz * (0.4 + a);
        p.sp.scale.set(k, k * 0.7, 1);
        p.sp.material.opacity = opacity * amount * Math.sin(Math.PI * a);
        p.sp.material.rotation = p.rot + t * 0.1;
        p.sp.visible = amount > 0.001;
      }
    },
  };
}
