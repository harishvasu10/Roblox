// Short #6 realism kit (Harish v2 notes, 2026-12-15): shader fire, the special gift box with real paper tearing,
// the Gift Taker's cracked-charcoal skin, a real starry night sky (equirect, moves with the camera), detailed snowy roofs.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

// Poly Haven models (assets/ph/<name>/<name>.gltf, tools/get_polyhaven_model.py): one load per name, a fresh clone per call
const _ph = {};
export async function loadPH(name, scale = 1) { if (!_ph[name]) _ph[name] = await new GLTFLoader().loadAsync(new URL(`../assets/ph/${name}/${name}.gltf`, location.href).href);
  const o = _ph[name].scene.clone(true); o.scale.setScalar(scale); o.traverse(m => { if (m.isMesh) { m.castShadow = m.receiveShadow = true; } }); return o; }

const rndS = (i, k) => { const s = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return s - Math.floor(s); };
function canvasTex(w, h, draw, srgb = true) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }

// ---------------------------------------------------------------------------------------------------------------------
// FIRE: camera-facing planes with a noise-driven flame shader (teardrop body, licking tongues, white-yellow core ->
// orange -> deep red edges, flicker), plus rising embers and a flickering light. Crisp, no bloom.
const FIRE_VS = `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`;
const FIRE_FS = `
uniform float uTime, uSeed, uK, uOpacity; uniform vec3 uCore, uMid, uEdge; varying vec2 vUv;
float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7))) * 43758.5453); }
float noise(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.0-2.0*f);
  return mix(mix(hash(i), hash(i+vec2(1,0)), f.x), mix(hash(i+vec2(0,1)), hash(i+vec2(1,1)), f.x), f.y); }
float fbm(vec2 p){ float v = 0.0, a = 0.5; for (int i = 0; i < 5; i++){ v += a*noise(p); p *= 2.03; a *= 0.5; } return v; }
void main(){
  vec2 uv = vUv; float t = uTime;
  float n1 = fbm(vec2(uv.x*3.0 + uSeed, uv.y*2.2 - t*2.4));
  float n2 = fbm(vec2(uv.x*7.0 - uSeed*1.7, uv.y*5.5 - t*4.1));
  float x = uv.x - 0.5; x += (n1 - 0.5) * 0.45 * pow(uv.y, 1.2);
  float w = mix(0.36, 0.015, pow(uv.y, 0.75)) * (0.75 + 0.5*n2);
  float body = 1.0 - smoothstep(w*0.35, w, abs(x));
  float top = 1.0 - smoothstep(0.35, 0.95, uv.y + (n2 - 0.5)*0.55);
  float base = smoothstep(0.0, 0.07, uv.y);
  float heat = body * top * base * uK;
  heat *= 0.55 + 0.75*n2;
  if (heat < 0.04) discard;
  vec3 col = mix(uEdge, uMid, smoothstep(0.08, 0.45, heat));
  col = mix(col, uCore, smoothstep(0.5, 0.95, heat));
  float a = smoothstep(0.04, 0.32, heat) * uOpacity;
  gl_FragColor = vec4(col, a);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;
const FIRE_COLS = { fire: [0xfff4d6, 0xffa12a, 0xb8280a], gold: [0xfffbea, 0xffd66a, 0xd98a1a], blue: [0xe8f4ff, 0x7ab8ff, 0x2a4ac8], green: [0xeaffea, 0x6aff8a, 0x13a83a], ice: [0xffffff, 0x8fe8ff, 0x1a9ad8], purple: [0xf6eaff, 0xc48aff, 0x6a2ad8] };   // v10: ending powers
export function makeFire({ w = 0.4, h = 0.6, layers = 3, kind = 'fire', embers = 24, light = 2.2, lightDist = 3.5, opacity = 1 } = {}) {
  const g = new THREE.Group(), cols = FIRE_COLS[kind] || FIRE_COLS.fire, planes = [];
  for (let i = 0; i < layers; i++) {
    const s = i === 0 ? 1 : 0.55 + 0.35 * rndS(i, 9), m = new THREE.ShaderMaterial({ vertexShader: FIRE_VS, fragmentShader: FIRE_FS, transparent: true, depthWrite: false, side: THREE.DoubleSide,
      uniforms: { uTime: { value: 0 }, uSeed: { value: i * 3.7 + 1.3 }, uK: { value: 1 }, uOpacity: { value: (i === 0 ? 0.92 : 1) * opacity },
        uCore: { value: new THREE.Color(cols[0]) }, uMid: { value: new THREE.Color(cols[1]) }, uEdge: { value: new THREE.Color(cols[2]) } } });
    const geo = new THREE.PlaneGeometry(w * s, h * s); geo.translate(0, h * s / 2, 0);
    const p = new THREE.Mesh(geo, m); p.position.set((rndS(i, 3) - 0.5) * w * 0.35, 0, (rndS(i, 4) - 0.5) * w * 0.2); p.renderOrder = 5 + i; p.frustumCulled = false; g.add(p); planes.push(p); }
  const eg = new THREE.BufferGeometry(); eg.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(embers * 3), 3));
  const em = new THREE.Points(eg, new THREE.PointsMaterial({ color: kind === 'gold' ? 0xffe08a : kind === 'blue' ? 0x9ad0ff : 0xffa040, size: 0.012 * Math.max(1, w / 0.3), transparent: true, opacity: 0.9, depthWrite: false }));
  em.frustumCulled = false; g.add(em);
  const L = new THREE.PointLight(kind === 'gold' ? 0xffc860 : kind === 'blue' ? 0x6aa8ff : 0xff8a30, 0, lightDist, 1.6); L.position.y = h * 0.35; g.add(L);
  const _q = new THREE.Quaternion(), _p = new THREE.Vector3(), _c = new THREE.Vector3(), _e = new THREE.Euler();
  g.userData.light = L;
  g.update = (t, camera, k = 1) => {
    g.visible = k > 0.01; if (!g.visible) { L.intensity = 0; return; }
    g.updateMatrixWorld(true); g.getWorldQuaternion(_q).invert(); camera.getWorldPosition(_c);
    for (const p of planes) { p.material.uniforms.uTime.value = t; p.material.uniforms.uK.value = Math.min(1, k * 1.15);
      p.getWorldPosition(_p); const yaw = Math.atan2(_c.x - _p.x, _c.z - _p.z); _e.set(0, yaw, 0); p.quaternion.setFromEuler(_e).premultiply(_q); }
    const a = em.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const s = (rndS(i, 1) + t * (0.5 + rndS(i, 2) * 0.6)) % 1;
      a.setXYZ(i, (rndS(i, 3) - 0.5) * w * (0.4 + s) + Math.sin(t * 3 + i) * 0.02 * s, h * (0.25 + s * 1.3), (rndS(i, 5) - 0.5) * w * 0.4); }
    a.needsUpdate = true; em.material.opacity = 0.9 * Math.min(1, k);
    L.intensity = light * k * (0.96 + 0.04 * Math.sin(t * 9.3)); };
  return g;
}

// ---------------------------------------------------------------------------------------------------------------------
// THE SPECIAL GIFT: foil wrapping paper with gold stars + satin ribbon and bow; under it a midnight-blue box with gold
// filigree, gold corner caps, a hinged lid and a velvet inside; magic gold fire + sparkles rise out when it opens.
const paperTexCache = {};
function paperTex(kind) { if (paperTexCache[kind]) return paperTexCache[kind];
  const base = { red: ['#7d0c14', '#b0141f'], green: ['#0d3b22', '#17603a'], blue: ['#0c2350', '#18408a'], purple: ['#3a1050', '#62208a'] }[kind] || ['#7d0c14', '#b0141f'];
  return paperTexCache[kind] = canvasTex(1024, 1024, (c, w, h) => {
    const g = c.createLinearGradient(0, 0, w, h); g.addColorStop(0, base[0]); g.addColorStop(0.5, base[1]); g.addColorStop(1, base[0]); c.fillStyle = g; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 9000; i++) { c.fillStyle = `rgba(${rndS(i, 1) > 0.5 ? '255,255,255' : '0,0,0'},${0.03 + rndS(i, 2) * 0.04})`; c.fillRect(rndS(i, 3) * w, rndS(i, 4) * h, 2, 2); }
    c.strokeStyle = 'rgba(255,215,120,0.9)'; c.fillStyle = 'rgba(240,195,90,0.95)'; c.lineWidth = 3;
    for (let r = 0; r < 6; r++) for (let k = 0; k < 6; k++) { const x = (k + (r % 2) * 0.5) * w / 6 + w / 12, y = r * h / 6 + h / 12;
      if ((r + k) % 2) { c.save(); c.translate(x, y); for (let a = 0; a < 6; a++) { c.rotate(Math.PI / 3); c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -42); c.stroke();
          c.beginPath(); c.moveTo(0, -26); c.lineTo(-10, -36); c.moveTo(0, -26); c.lineTo(10, -36); c.stroke(); } c.restore(); }
      else { c.beginPath(); for (let a = 0; a < 10; a++) { const rr = a % 2 ? 12 : 30, an = a * Math.PI / 5 - Math.PI / 2; c.lineTo(x + Math.cos(an) * rr, y + Math.sin(an) * rr); } c.closePath(); c.fill(); } }
    for (let i = 0; i < 400; i++) { c.fillStyle = `rgba(255,225,140,${0.4 + rndS(i, 7) * 0.5})`; c.beginPath(); c.arc(rndS(i, 5) * w, rndS(i, 6) * h, 1.5 + rndS(i, 8) * 2, 0, 7); c.fill(); } }); }
let woodInT = null;
// dark brown wood grain for the inside of the box
function woodInTex() { return woodInT || (woodInT = canvasTex(512, 512, (c, w, h) => { c.fillStyle = '#3a2416'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 140; i++) { const y = rndS(i, 1) * h, a = 0.08 + rndS(i, 2) * 0.14; c.strokeStyle = rndS(i, 3) > 0.5 ? `rgba(20,10,4,${a})` : `rgba(110,72,44,${a})`; c.lineWidth = 1 + rndS(i, 4) * 3;
    c.beginPath(); for (let x = 0; x <= w; x += 16) c.lineTo(x, y + Math.sin(x * 0.02 + i) * 4 + Math.sin(x * 0.005 + i * 2) * 9); c.stroke(); }
  for (let i = 0; i < 6; i++) { const x = rndS(i, 5) * w, y = rndS(i, 6) * h; c.fillStyle = 'rgba(20,10,4,0.45)'; c.beginPath(); c.ellipse(x, y, 9, 5, 0, 0, 7); c.fill(); } })); }
let filigreeT = null;
function filigreeTex() { return filigreeT || (filigreeT = canvasTex(1024, 1024, (c, w, h) => {
  const g = c.createRadialGradient(w / 2, h / 2, 50, w / 2, h / 2, w * 0.75); g.addColorStop(0, '#1c2f6a'); g.addColorStop(1, '#0a1434'); c.fillStyle = g; c.fillRect(0, 0, w, h);
  c.strokeStyle = 'rgba(232,190,90,0.95)'; c.lineWidth = 5; c.strokeRect(28, 28, w - 56, h - 56); c.lineWidth = 2; c.strokeRect(46, 46, w - 92, h - 92);
  c.lineWidth = 3; for (let q = 0; q < 4; q++) { c.save(); c.translate(w / 2, h / 2); c.rotate(q * Math.PI / 2);
    for (let s = 0; s < 3; s++) { c.beginPath(); for (let a = 0; a < 7.5; a += 0.05) { const r = 20 + a * 26 + s * 14; c.lineTo(Math.cos(a + s) * r * 0.9, Math.sin(a + s) * r * 0.55 - 120); } c.stroke(); } c.restore(); }
  c.fillStyle = 'rgba(240,200,100,0.95)'; c.beginPath(); for (let a = 0; a < 10; a++) { const rr = a % 2 ? 34 : 86, an = a * Math.PI / 5 - Math.PI / 2; c.lineTo(w / 2 + Math.cos(an) * rr, h / 2 + Math.sin(an) * rr); } c.closePath(); c.fill();
  for (let i = 0; i < 6000; i++) { c.fillStyle = `rgba(255,255,255,${rndS(i, 2) * 0.03})`; c.fillRect(rndS(i, 3) * w, rndS(i, 4) * h, 2, 2); } })); }
function bentPlane(w, h, bend) { const g = new THREE.PlaneGeometry(w, h, 8, 4), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i) / w, y = p.getY(i) / h; p.setZ(i, bend * (x * x * 1.2 + y * y * 0.6) * Math.max(w, h)); } g.computeVertexNormals(); return g; }

export function makeGift(scene, { w = 0.8, h = 0.5, d = 0.55, paper = 'red', wrapped = true, magic = 'gold' } = {}) {
  const root = new THREE.Group(); scene.add(root); root.visible = false;
  const pt = paperTex(paper), paperM = new THREE.MeshStandardMaterial({ map: pt, roughness: 0.32, metalness: 0.18 });
  const satin = new THREE.MeshStandardMaterial({ color: 0xe6b84a, roughness: 0.28, metalness: 0.55 });
  const blueM = new THREE.MeshStandardMaterial({ map: filigreeTex(), roughness: 0.45, metalness: 0.12 }), goldM = new THREE.MeshStandardMaterial({ color: 0xd8a83a, roughness: 0.25, metalness: 0.85 });
  const velvet = new THREE.MeshStandardMaterial({ map: woodInTex(), color: 0x6a4a34, roughness: 0.7, side: THREE.BackSide });   // v7 (Harish): the inside is dark brown wood, clearly hollow
  const add = (par, geo, m, pos, rot) => { const o = new THREE.Mesh(geo, m); o.position.set(...pos); if (rot) o.rotation.set(...rot); o.castShadow = o.receiveShadow = true; par.add(o); return o; };
  const bh = h * 0.8, lh = h * 0.22, t = 0.022;
  // the box body (open top), corner caps
  const body = new THREE.Group(); root.add(body);
  add(body, new THREE.BoxGeometry(w - 2 * t - 0.002, t, d - 2 * t - 0.002), blueM, [0, t / 2, 0]);   // v10: floor inset between the walls (its edges were coplanar with the wall faces: the F1100 flicker line)
  for (const s of [-1, 1]) { add(body, new THREE.BoxGeometry(w, bh, t), blueM, [0, bh / 2, s * (d / 2 - t / 2)]); add(body, new THREE.BoxGeometry(t, bh, d), blueM, [s * (w / 2 - t / 2), bh / 2, 0]); }
  add(body, new THREE.BoxGeometry(w - 2 * t - 0.012, bh - 0.03, d - 2 * t - 0.012), velvet, [0, bh / 2 + 0.008, 0]);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) add(body, new THREE.BoxGeometry(0.05, bh - 0.004, 0.05), goldM, [sx * (w / 2 - 0.02), (bh - 0.004) / 2, sz * (d / 2 - 0.02)]);   /* v11 F228: post tops sit 7 mm under the rim tops */
  for (const s of [-1, 1]) { add(body, new THREE.BoxGeometry(w - 0.004, 0.03, 0.035), goldM, [0, bh - 0.012, s * (d / 2 - 0.0145)]); add(body, new THREE.BoxGeometry(0.035, 0.03, d + 0.002), goldM, [s * (w / 2 - 0.0145), bh - 0.0115, 0]); }   // v10: rim tops 3 mm above the wall tops (no coplanar flicker), the two rim bars differ by 0.5 mm; v8: a gold rim FRAME (the old solid slab covered the opening)
  // the lid on a hinge at the back top edge; gold rim + a satin bow
  const hinge = new THREE.Group(); hinge.position.set(0, bh, -d / 2 - 0.012); root.add(hinge);
  const lid = new THREE.Group(); lid.position.set(0, 0, d / 2 + 0.012); hinge.add(lid);
  add(lid, new THREE.BoxGeometry(w + 0.03, lh * 0.35, d + 0.03), blueM, [0, lh * 0.35 / 2 + 0.002, 0]);
  for (const sz of [-1, 1]) add(lid, new THREE.BoxGeometry(w + 0.004, 0.028, 0.03), goldM, [0, 0.016, sz * (d / 2 + 0.002)]);   /* v11 F228 (lid ends flickered): the corner bars no longer share end faces; each bar end tucks inside its neighbour */
  for (const sx of [-1, 1]) add(lid, new THREE.BoxGeometry(0.03, 0.0285, d + 0.030), goldM, [sx * (w / 2 + 0.002), 0.016, 0]);
  add(lid, new THREE.BoxGeometry(w - 0.01, 0.004, d - 0.01), new THREE.MeshStandardMaterial({ map: woodInTex(), color: 0x6a4a34, roughness: 0.7 }), [0, -0.006, 0]);
  const bow = (par, y, m) => { const b = new THREE.Group(); b.position.y = y; par.add(b);
    for (const s of [-1, 1]) { const loop = add(b, new THREE.TorusGeometry(0.07 * w / 0.8, 0.022 * w / 0.8, 12, 24), m, [s * 0.075 * w / 0.8, 0.05 * w / 0.8, 0], [0, Math.PI / 2, 0]); loop.scale.set(1, 0.75, 1.6); loop.rotation.z = s * 0.5;
      const tail = add(b, new THREE.BoxGeometry(0.05 * w / 0.8, 0.008, 0.16 * w / 0.8), m, [s * 0.05 * w / 0.8, 0.004, 0.1 * w / 0.8], [0, s * 0.5, 0]); }
    add(b, new THREE.SphereGeometry(0.035 * w / 0.8, 16, 12), m, [0, 0.03 * w / 0.8, 0]); return b; };
  bow(lid, lh * 0.35 + 0.004, satin);
  // wrapping: paper shell over the whole closed gift + ribbon bands + a big bow
  const wrap = new THREE.Group(); root.add(wrap);
  const W2 = w + 0.04, H2 = bh + lh * 0.35 + 0.03, D2 = d + 0.04;
  add(wrap, new THREE.BoxGeometry(W2, H2, D2), paperM, [0, H2 / 2, 0]);
  add(wrap, new THREE.BoxGeometry(W2 + 0.006, H2 + 0.006, 0.07), satin, [0, H2 / 2, 0]); add(wrap, new THREE.BoxGeometry(0.07, H2 + 0.006, D2 + 0.006), satin, [0, H2 / 2, 0]);
  bow(wrap, H2, satin);
  wrap.visible = wrapped;
  // magic inside
  const fire = makeFire({ w: w * 0.85, h: h * 2.1, kind: magic, layers: 5, embers: 40, light: 3.0, lightDist: 3.2 }); fire.position.y = t + 0.01; root.add(fire);   // the fire burns INSIDE the hollow box
  fire.userData.light.position.y = bh + 0.12 - t;   // v7: its light sits above the rim, so it lights the inside and the faces, never glows through the box front
  // torn paper pieces (world space): bent paper with the same print, tumble off and settle on the floor
  const pieces = []; for (let i = 0; i < 14; i++) { const pw = 0.14 + rndS(i, 1) * 0.16, ph = 0.1 + rndS(i, 2) * 0.12;
    const m = new THREE.MeshStandardMaterial({ map: pt.clone(), roughness: 0.35, metalness: 0.15, side: THREE.DoubleSide }); m.map.needsUpdate = true; m.map.repeat.set(pw / W2 * 0.8, ph / H2 * 0.8); m.map.offset.set(rndS(i, 3), rndS(i, 4));
    const o = new THREE.Mesh(bentPlane(pw, ph, 0.25 + rndS(i, 5) * 0.4), m); o.castShadow = true; o.visible = false; scene.add(o); pieces.push(o); }
  const api = { group: root, wrap, lid, hinge, body, fire, pieces, w, h, d, H: H2,
    open(k) { hinge.rotation.x = -1.95 * k; lid.visible = true; lid.position.set(0, 0, d / 2 + 0.012); lid.rotation.set(0, 0, 0); },
    liftOff(k) { hinge.rotation.x = 0; lid.visible = k < 1; lid.position.set(w * 0.9 * k, 0.35 * Math.sin(Math.min(1, k) * Math.PI) * h + 0.02 * k, d / 2 + 0.012); lid.rotation.set(0, 0, -1.3 * k); },
    magic(k, tt, camera) { fire.update(tt, camera, k); },
    // k: 0 = wrapped, 1 = paper all off and on the floor. floorY in world.
    tear(k, floorY = 0) { wrap.visible = k <= 0.02; root.updateMatrixWorld(true);
      pieces.forEach((o, i) => { o.visible = k > 0.02; if (!o.visible) return; const s = Math.max(0, k * 1.6 - rndS(i, 6) * 0.5);
        const face = i % 4, a = rndS(i, 7) - 0.5, b = rndS(i, 8);
        const loc = face === 0 ? new THREE.Vector3(a * W2, b * H2, D2 / 2 + 0.01) : face === 1 ? new THREE.Vector3(W2 / 2 + 0.01, b * H2, a * D2) : face === 2 ? new THREE.Vector3(-W2 / 2 - 0.01, b * H2, a * D2) : new THREE.Vector3(a * W2, H2 + 0.01, b * D2 - D2 / 2);
        const p0 = root.localToWorld(loc.clone()), out = root.localToWorld(loc.clone().multiplyScalar(1.6)).sub(p0).setY(0).normalize();
        const v = 1.2 + rndS(i, 9) * 1.3, vy = 0.8 + rndS(i, 10) * 1.2, tt = s * 0.9;
        const y = Math.max(floorY + 0.004 + i * 0.0015, p0.y + vy * tt - 4.9 * tt * tt), landed = y <= floorY + 0.004 + i * 0.0015 + 1e-4 && tt > 0.1;
        o.position.copy(p0).addScaledVector(out, v * Math.min(tt, landed ? tt : tt) * 0.55); o.position.y = y;
        if (landed) o.rotation.set(-Math.PI / 2 + (rndS(i, 11) - 0.5) * 0.3, rndS(i, 12) * 6, 0); else o.rotation.set(tt * 6 * rndS(i, 13), tt * 5 * rndS(i, 14) + (face === 1 ? Math.PI / 2 : face === 2 ? -Math.PI / 2 : 0), tt * 4); }); },
    hidePieces() { pieces.forEach(o => o.visible = false); },
    // sit the gift between a character's hands: hands touch the sides, mid-height
    hold(c, handPos, armW = 0.42, drop = 0.06) { const L = handPos(c, 'Left'), R = handPos(c, 'Right'), mid = L.clone().add(R).multiplyScalar(0.5);
      const s = Math.max(0.3, (L.distanceTo(R) - armW) / W2); root.scale.setScalar(s); root.position.copy(mid); root.position.y -= H2 * s * 0.5 + drop * s;
      root.rotation.set(0, Math.atan2(R.x - L.x, R.z - L.z) - Math.PI / 2 + Math.PI, 0); root.visible = true; return s; } };
  return api;
}

// ---------------------------------------------------------------------------------------------------------------------
// THE GIFT TAKER'S SKIN: cracked charcoal with faint ember light in the cracks, ash-grey dust on the raised parts.
export function charcoalSkin(root) {
  const cracks = [];
  const col = canvasTex(1024, 1024, (c, w, h) => { c.fillStyle = '#121010'; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 26000; i++) { const v = rndS(i, 1); c.fillStyle = v > 0.6 ? `rgba(90,86,82,${0.1 + rndS(i, 2) * 0.25})` : `rgba(0,0,0,${0.2 + rndS(i, 2) * 0.3})`; c.fillRect(rndS(i, 3) * w, rndS(i, 4) * h, 1 + rndS(i, 5) * 4, 1 + rndS(i, 6) * 4); }
    for (let k = 0; k < 70; k++) { let x = rndS(k, 7) * w, y = rndS(k, 8) * h, a = rndS(k, 9) * 6.28; const seg = []; for (let s = 0; s < 22; s++) { a += (rndS(k * 31 + s, 10) - 0.5) * 1.3; x += Math.cos(a) * 9; y += Math.sin(a) * 9; seg.push([x, y]); } cracks.push(seg);
      c.strokeStyle = 'rgba(0,0,0,0.9)'; c.lineWidth = 3.5; c.beginPath(); seg.forEach(([px, py]) => c.lineTo(px, py)); c.stroke(); } });
  const emi = canvasTex(1024, 1024, (c, w, h) => { c.fillStyle = '#000'; c.fillRect(0, 0, w, h); cracks.forEach((seg, k) => { if (k % 3) return;
      c.strokeStyle = '#ff5a12'; c.lineWidth = 1.6; c.beginPath(); seg.forEach(([px, py]) => c.lineTo(px, py)); c.stroke(); }); });
  const rough = canvasTex(256, 256, (c, w, h) => { c.fillStyle = '#e6e6e6'; c.fillRect(0, 0, w, h); for (let i = 0; i < 3000; i++) { c.fillStyle = `rgba(80,80,80,${rndS(i, 1) * 0.5})`; c.fillRect(rndS(i, 2) * w, rndS(i, 3) * h, 2, 2); } }, false);
  const bump = canvasTex(1024, 1024, (c, w, h) => { c.fillStyle = '#808080'; c.fillRect(0, 0, w, h); for (let i = 0; i < 20000; i++) { c.fillStyle = `rgba(${rndS(i, 1) > 0.5 ? 255 : 0},${rndS(i, 1) > 0.5 ? 255 : 0},${rndS(i, 1) > 0.5 ? 255 : 0},0.25)`; c.fillRect(rndS(i, 3) * w, rndS(i, 4) * h, 3, 3); }
    cracks.forEach(seg => { c.strokeStyle = '#000'; c.lineWidth = 4; c.beginPath(); seg.forEach(([px, py]) => c.lineTo(px, py)); c.stroke(); }); }, false);
  const mat = new THREE.MeshStandardMaterial({ map: col, emissive: 0xff6a20, emissiveMap: emi, emissiveIntensity: 0.55, roughness: 0.95, roughnessMap: rough, bumpMap: bump, bumpScale: 2.2, metalness: 0 });
  root.traverse(o => { if (!o.isMesh || !o.material) return; const m = o.material, hex = m.color ? m.color.getHex() : 0, lum = m.color ? (m.color.r + m.color.g + m.color.b) / 3 : 1;
    if (/Mask|Bell|Claw|Eye|Face/i.test(o.name) || m.metalness > 0.5 || lum > 0.2) return;
    o.material = mat; const g = o.geometry; if (g && !g.attributes.uv) return; });
  return mat;
}

// ---------------------------------------------------------------------------------------------------------------------
// NIGHT SKY: equirectangular so the stars move with the camera; thousands of stars with real colours and sizes, a faint
// Milky Way band, thin moonlit cloud streaks and a dark-blue horizon. Plus a cratered moon texture.
export function starSky() {
  const t = canvasTex(4096, 2048, (c, w, h) => {
    const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#02040b'); g.addColorStop(0.3, '#050a1a'); g.addColorStop(0.46, '#0d1a36'); g.addColorStop(0.5, '#1d2a48'); g.addColorStop(0.56, '#0b1020'); g.addColorStop(1, '#05070c');
    c.fillStyle = g; c.fillRect(0, 0, w, h);
    // Milky Way: a soft tilted band of faint light + dust lanes
    c.save(); c.translate(w / 2, h * 0.26); c.rotate(-0.22);
    for (let i = 0; i < 2600; i++) { const x = (rndS(i, 1) - 0.5) * w * 1.1, y = (rndS(i, 2) + rndS(i, 3) + rndS(i, 4) - 1.5) * 150, r = 20 + rndS(i, 5) * 70;
      const gg = c.createRadialGradient(x, y, 0, x, y, r); gg.addColorStop(0, `rgba(170,180,215,${0.018 + rndS(i, 6) * 0.02})`); gg.addColorStop(1, 'rgba(170,180,215,0)'); c.fillStyle = gg; c.fillRect(x - r, y - r, 2 * r, 2 * r); }
    for (let i = 0; i < 700; i++) { const x = (rndS(i, 7) - 0.5) * w * 1.1, y = (rndS(i, 8) - 0.5) * 60, r = 10 + rndS(i, 9) * 40; c.fillStyle = `rgba(2,4,10,${0.05 + rndS(i, 10) * 0.08})`; c.beginPath(); c.ellipse(x, y, r * 2, r * 0.6, 0, 0, 7); c.fill(); }
    for (let i = 0; i < 9000; i++) { const x = (rndS(i, 11) - 0.5) * w * 1.1, y = (rndS(i, 12) + rndS(i, 13) - 1) * 130; c.fillStyle = `rgba(230,235,255,${0.25 + rndS(i, 14) * 0.5})`; c.fillRect(x, y, 1.2, 1.2); }
    c.restore();
    // stars: mostly tiny, some bright with real tints (blue-white, white, yellow, orange)
    const tints = ['255,255,255', '200,215,255', '255,244,220', '255,214,170', '185,205,255'];
    for (let i = 0; i < 14000; i++) { const y = Math.pow(rndS(i, 20), 1.25) * h * 0.5, x = rndS(i, 21) * w, b = Math.pow(rndS(i, 22), 3);
      const s = 0.7 + b * 2.6, a = 0.25 + b * 0.75; c.fillStyle = `rgba(${tints[i % 5]},${a})`; c.beginPath(); c.arc(x, y, s, 0, 7); c.fill();
      if (b > 0.75) { const gg = c.createRadialGradient(x, y, 0, x, y, s * 3.2); gg.addColorStop(0, `rgba(${tints[i % 5]},0.35)`); gg.addColorStop(1, `rgba(${tints[i % 5]},0)`); c.fillStyle = gg; c.fillRect(x - s * 4, y - s * 4, s * 8, s * 8); } }
    // thin moonlit cloud streaks low in the sky
    for (let i = 0; i < 160; i++) { const x = rndS(i, 30) * w, y = h * (0.33 + rndS(i, 31) * 0.14), rx = 120 + rndS(i, 32) * 380, ry = 8 + rndS(i, 33) * 22;
      const gg = c.createRadialGradient(x, y, 0, x, y, rx); gg.addColorStop(0, `rgba(120,135,170,${0.05 + rndS(i, 34) * 0.06})`); gg.addColorStop(1, 'rgba(120,135,170,0)');
      c.save(); c.translate(x, y); c.scale(1, ry / rx); c.translate(-x, -y); c.fillStyle = gg; c.beginPath(); c.arc(x, y, rx, 0, 7); c.fill(); c.restore(); }
    // a faint town glow on the horizon
    const hz = c.createLinearGradient(0, h * 0.44, 0, h * 0.52); hz.addColorStop(0, 'rgba(60,70,110,0)'); hz.addColorStop(1, 'rgba(70,72,105,0.35)'); c.fillStyle = hz; c.fillRect(0, h * 0.44, w, h * 0.08); });
  t.mapping = THREE.EquirectangularReflectionMapping; return t;
}
export function moonTex() { return canvasTex(512, 512, (c, w, h) => { c.fillStyle = '#e9ebf2'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 14; i++) { c.fillStyle = `rgba(150,156,172,${0.25 + rndS(i, 1) * 0.3})`; c.beginPath(); c.ellipse(rndS(i, 2) * w, rndS(i, 3) * h, 30 + rndS(i, 4) * 90, 25 + rndS(i, 5) * 70, rndS(i, 6) * 3, 0, 7); c.fill(); }
  for (let i = 0; i < 160; i++) { const x = rndS(i, 7) * w, y = rndS(i, 8) * h, r = 3 + rndS(i, 9) * 14; c.strokeStyle = 'rgba(120,124,140,0.35)'; c.lineWidth = 1.5; c.beginPath(); c.arc(x, y, r, 0, 7); c.stroke(); c.fillStyle = 'rgba(255,255,255,0.15)'; c.beginPath(); c.arc(x - r * 0.2, y - r * 0.2, r * 0.6, 0, 7); c.fill(); } }); }

// ---------------------------------------------------------------------------------------------------------------------
// ROOFS: real shingles under a snow blanket with a soft rounded overhang lip, fascia boards, brick chimneys with snow caps.
export function roofDetail(ST, snowM) {
  const shingle = canvasTex(512, 512, (c, w, h) => { c.fillStyle = '#2a2d33'; c.fillRect(0, 0, w, h);
    for (let r = 0; r < 16; r++) for (let k = 0; k < 10; k++) { const x = k * w / 10 + (r % 2) * w / 20, y = r * h / 16, v = 30 + rndS(r * 10 + k, 1) * 30;
      c.fillStyle = `rgb(${v},${v + 3},${v + 8})`; c.fillRect(x + 1, y + 1, w / 10 - 2, h / 16 - 2); c.fillStyle = 'rgba(0,0,0,0.5)'; c.fillRect(x, y + h / 16 - 3, w / 10, 3); } });
  shingle.wrapS = shingle.wrapT = THREE.RepeatWrapping; shingle.repeat.set(3, 2);
  const brick = canvasTex(256, 256, (c, w, h) => { c.fillStyle = '#5a5048'; c.fillRect(0, 0, w, h); for (let r = 0; r < 12; r++) for (let k = 0; k < 5; k++) { const v = rndS(r * 5 + k, 2);
      c.fillStyle = `rgb(${110 + v * 50},${50 + v * 25},${38 + v * 15})`; c.fillRect(k * 52 + (r % 2) * 26 - 26 + 2, r * 21.3 + 2, 48, 17); } });
  brick.wrapS = brick.wrapT = THREE.RepeatWrapping;
  const roofM = new THREE.MeshStandardMaterial({ map: shingle, roughness: 0.85 }), brickM = new THREE.MeshStandardMaterial({ map: brick, roughness: 0.9 }), fascia = new THREE.MeshStandardMaterial({ color: 0xe8e4da, roughness: 0.7 });
  let n = 0;
  ST.group.children.forEach(hg => { if (!hg.isGroup) return; const roof = hg.children.find(o => o.isMesh && o.geometry.type === 'ExtrudeGeometry' && o.material !== snowM && o.material.color && o.material.color.getHex() === 0x4a4f5a);
    if (!roof) return; n++; roof.material = roofM;
    const sroof = hg.children.find(o => o.isMesh && o.geometry.type === 'ExtrudeGeometry' && o !== roof);
    roof.geometry.computeBoundingBox(); const bb = roof.geometry.boundingBox, wR = bb.max.x - bb.min.x, dR = bb.max.z - bb.min.z, y0 = roof.position.y, hR = bb.max.y - bb.min.y;
    // fascia + gutter along both eaves
    for (const s of [-1, 1]) { const f = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.2, dR + 0.1), fascia); f.position.set(s * (wR / 2 + 0.02), y0 - 0.02, (bb.max.z + bb.min.z) / 2); f.castShadow = true; hg.add(f);
      // the soft snow lip curling over the eave
      const lip = new THREE.Mesh(new THREE.CapsuleGeometry(0.11, dR + 0.4, 6, 14), snowM); lip.rotation.x = Math.PI / 2; lip.scale.set(1.25, 1, 0.8); lip.position.set(s * (wR / 2 + 0.08), y0 + 0.13, (bb.max.z + bb.min.z) / 2); lip.castShadow = true; hg.add(lip); }
    // snow blanket: replace the flat prism with two soft, lumpy slopes (dense mesh, displaced) + a ridge drift
    if (sroof) { sroof.visible = false; const run = wR / 2 + 0.06, rise = hR * (run / (wR / 2)), L = Math.hypot(run, rise), ang = Math.atan2(hR, wR / 2), zc = (bb.max.z + bb.min.z) / 2;
      for (const s of [-1, 1]) { const geo = new THREE.PlaneGeometry(L, dR + 0.7, 48, 40), pp = geo.attributes.position;
        for (let i = 0; i < pp.count; i++) { const x = pp.getX(i), y = pp.getY(i), u = x / L + 0.5;
          const bump = 0.05 * Math.sin(x * 3.1 + y * 1.7 + s) * Math.sin(y * 2.3 - x * 1.1) + 0.025 * Math.sin(x * 9.7 + y * 7.3) + 0.012 * Math.sin(x * 23 + y * 19);
          const e = s < 0 ? u : 1 - u; pp.setZ(i, 0.12 + bump - 0.08 * Math.pow(1 - e, 8)); }
        geo.computeVertexNormals(); const m = new THREE.Mesh(geo, snowM); m.receiveShadow = m.castShadow = true;
        m.rotation.set(-Math.PI / 2, 0, 0); m.rotateOnWorldAxis(new THREE.Vector3(0, 0, 1), -s * ang); m.position.set(s * (wR / 2 - run / 2), y0 + hR - rise / 2, zc); hg.add(m); } }
    // snow blanket: lift it a little and soften it with drifts along the ridge
    if (sroof) { const ridge = new THREE.Mesh(new THREE.CapsuleGeometry(0.16, dR + 0.3, 6, 14), snowM); ridge.rotation.x = Math.PI / 2; ridge.scale.set(1.6, 1, 0.7); ridge.position.set(0, y0 + hR + 0.08, (bb.max.z + bb.min.z) / 2); hg.add(ridge); }
    // chimney: brick texture + stone crown + snow cap
    const ch = hg.children.find(o => o.isMesh && o.geometry.type === 'BoxGeometry' && o.geometry.parameters.height === 1.6 && o.geometry.parameters.width === 0.6);
    if (ch) { ch.material = brickM; const crown = new THREE.Mesh(new THREE.BoxGeometry(0.74, 0.1, 0.74), new THREE.MeshStandardMaterial({ color: 0x77736c, roughness: 0.9 })); crown.position.set(ch.position.x, ch.position.y + 0.85, ch.position.z); crown.castShadow = true; hg.add(crown);
      const cap = new THREE.Mesh(new THREE.CapsuleGeometry(0.3, 0.12, 4, 10), snowM); cap.rotation.z = Math.PI / 2; cap.scale.set(0.45, 1.05, 1.2); cap.position.set(ch.position.x, ch.position.y + 0.94, ch.position.z); hg.add(cap);
      const flue = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.1, 0.25, 14, 1, true), new THREE.MeshStandardMaterial({ color: 0x4a3a32, roughness: 0.8, side: THREE.DoubleSide })); flue.position.set(ch.position.x, ch.position.y + 1.05, ch.position.z); hg.add(flue); } });
  return n;
}

// ---------------------------------------------------------------------------------------------------------------------
// BLACK MERCURY (Harish 2026-12-15): the Gift Taker is made of a black, glossy, liquid-metal substance. It rains from the
// clouds in many drops that swirl and stream down into the chimney; the same material covers his whole body.
export function mercuryMat() {
  const bump = canvasTex(512, 512, (c, w, h) => { c.fillStyle = '#808080'; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 260; i++) { const x = rndS(i, 1) * w, y = rndS(i, 2) * h, r = 8 + rndS(i, 3) * 40, g = c.createRadialGradient(x, y, 0, x, y, r);
      g.addColorStop(0, 'rgba(255,255,255,0.35)'); g.addColorStop(1, 'rgba(128,128,128,0)'); c.fillStyle = g; c.fillRect(x - r, y - r, 2 * r, 2 * r); } }, false);
  bump.wrapS = bump.wrapT = THREE.RepeatWrapping;
  return new THREE.MeshPhysicalMaterial({ color: 0x050506, metalness: 0.92, roughness: 0.07, clearcoat: 1, clearcoatRoughness: 0.04, bumpMap: bump, bumpScale: 0.6, envMapIntensity: 3.2 });
}
export function mercurySkin(root) { const m = mercuryMat();
  root.traverse(o => { if (!o.isMesh || !o.material) return; const mm = o.material, lum = mm.color ? (mm.color.r + mm.color.g + mm.color.b) / 3 : 1;
    if (/Mask|Bell|Claw|Eye|Face/i.test(o.name) || (mm.metalness > 0.5 && mm !== m && lum > 0.2) || lum > 0.2) return; o.material = m; }); return m; }
// n glossy drops streaming from the sky down to `to` (world), swirling into a funnel; update(t, k)
export function mercuryRain(scene, { n = 420, size = 0.05 } = {}) {
  const geo = new THREE.SphereGeometry(1, 12, 10), mat = mercuryMat(); mat.bumpMap = null;
  const im = new THREE.InstancedMesh(geo, mat, n); im.frustumCulled = false; im.visible = false; im.castShadow = false; scene.add(im);
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), p = new THREE.Vector3(), sc = new THREE.Vector3(), p2 = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0), dir = new THREE.Vector3();
  const pos = (i, s, to, H, R) => { const a0 = rndS(i, 1) * 6.283, r0 = R * (0.35 + rndS(i, 2) * 0.65), e = Math.pow(1 - s, 1.6);
    const a = a0 + s * (2.2 + rndS(i, 3) * 1.5); return new THREE.Vector3(to.x + Math.cos(a) * r0 * e, to.y + H * Math.pow(1 - s, 1.15) + (rndS(i, 4) - 0.5) * 0.6 * e, to.z + Math.sin(a) * r0 * e); };
  im.update = (t, to, { k = 1, H = 14, R = 7, speed = 0.32 } = {}) => { im.visible = k > 0.01; if (!im.visible) return;
    for (let i = 0; i < n; i++) { const s = (rndS(i, 5) + t * speed * (0.7 + rndS(i, 6) * 0.6)) % 1, live = rndS(i, 7) < k;
      p.copy(pos(i, s, to, H, R)); p2.copy(pos(i, Math.min(0.999, s + 0.01), to, H, R)); dir.subVectors(p2, p).normalize(); q.setFromUnitVectors(up, dir);
      const z = live ? size * (0.6 + rndS(i, 8) * 0.9) * (s > 0.97 ? (1 - s) / 0.03 : 1) : 0; sc.set(z, z * (1.5 + 1.2 * s), z); m4.compose(p, q, sc); im.setMatrixAt(i, m4); }
    im.instanceMatrix.needsUpdate = true; };
  return im;
}


// ---------------------------------------------------------------------------------------------------------------------
// v7 GRAND CHRISTMAS TREE (Harish: "it just looks like a branch, it should be grand"): a dense nursery-grown fir made of
// thousands of drooping fir fronds (alpha cards with drawn needles, many greens) in whorls around a bark trunk, warm
// fairy lights, glass baubles, a gold star. Cheap to render (instanced) and full like a real Christmas tree.
export function makeXmasTree({ h = 3.1, r = 1.15, seed = 1 } = {}) {
  const g = new THREE.Group();
  const frond = canvasTex(256, 512, (c, w, hh) => { c.clearRect(0, 0, w, hh); const greens = ['#18341d', '#1f4226', '#26502d', '#2e5c34', '#3b6b3c', '#1b3a22'];
    const stem = (x0, y0, x1, y1, len, side) => { c.strokeStyle = '#3a2a1a'; c.lineWidth = 2.2; c.beginPath(); c.moveTo(x0, y0); c.lineTo(x1, y1); c.stroke();
      const n = 34, dx = (x1 - x0) / n, dy = (y1 - y0) / n, L = Math.hypot(dx, dy) || 1;
      for (let k = 0; k < n; k++) { const x = x0 + dx * k, y = y0 + dy * k, nx = -dy / L, ny = dx / L, ll = len * (0.55 + 0.45 * Math.sin(Math.PI * (k + 2) / (n + 2)));
        for (const sgn of [-1, 1]) { c.strokeStyle = greens[(k * 7 + (sgn > 0 ? 3 : 0) + side) % greens.length]; c.lineWidth = 2.4;
          c.beginPath(); c.moveTo(x, y); c.lineTo(x + nx * ll * sgn + dx * 0.9, y + ny * ll * sgn + dy * 0.9); c.stroke(); } } };
    stem(w / 2, hh - 4, w / 2, 10, 46, 0);
    for (let k = 0; k < 7; k++) { const y = hh - 60 - k * 62, s = k % 2 ? 1 : -1, len = 70 - k * 6; stem(w / 2, y, w / 2 + s * len * 1.1, y - len * 1.3, 26, k); }
    c.fillStyle = 'rgba(160,200,120,0.25)'; for (let i = 0; i < 40; i++) { c.beginPath(); c.arc(w / 2 + (rndS(i, 1) - 0.5) * 160, rndS(i, 2) * 120 + 8, 3, 0, 7); c.fill(); } });
  const mat = new THREE.MeshStandardMaterial({ map: frond, alphaTest: 0.45, side: THREE.DoubleSide, roughness: 0.82, color: 0xd8e8d0 });
  const geo = new THREE.PlaneGeometry(0.34, 0.62); geo.translate(0, 0.31, 0);
  const list = [], dummy = new THREE.Object3D();
  const R = (y) => r * Math.pow(Math.max(0, 1 - (y - 0.35) / (h - 0.35)), 0.92) + 0.04;
  const layers = 64;
  for (let k = 0; k < layers; k++) { const u = k / layers, y = 0.4 + u * (h - 0.55), rr = R(y), n = Math.round(8 + 30 * (1 - u));
    for (let i = 0; i < n; i++) { const a = (i / n) * 6.283 + rndS(k * 61 + i, seed) * 0.6 + k * 0.37;
      for (const fill of [0, 1]) { if (fill && rndS(k * 61 + i, seed + 5) > 0.55) continue; const len = (fill ? 0.6 : 1.0) * rr * (0.95 + rndS(k * 61 + i, seed + 2) * 0.2);
        dummy.position.set(Math.cos(a) * 0.05, y + (fill ? 0.04 : 0), Math.sin(a) * 0.05);
        const dir = new THREE.Vector3(Math.cos(a), -0.32 + 0.25 * u + (rndS(k * 61 + i, seed + 3) - 0.5) * 0.15, Math.sin(a)).normalize();
        dummy.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir); dummy.rotateY((rndS(k * 61 + i, seed + 4) - 0.5) * 0.9 + Math.PI / 2 * 0.85);
        const sc = Math.max(0.25, len / 0.62); dummy.scale.set(sc * (0.9 + rndS(i, k) * 0.4), sc, 1); dummy.updateMatrix(); list.push(dummy.matrix.clone()); } } }
  // top leader
  for (let i = 0; i < 6; i++) { dummy.position.set(0, h - 0.25, 0); dummy.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(Math.cos(i) * 0.25, 1, Math.sin(i) * 0.25).normalize()); dummy.rotateY(i); dummy.scale.set(0.6, 0.55, 1); dummy.updateMatrix(); list.push(dummy.matrix.clone()); }
  const im = new THREE.InstancedMesh(geo, mat, list.length); list.forEach((m, i) => im.setMatrixAt(i, m)); im.castShadow = true; im.receiveShadow = true; g.add(im);
  // a slightly darker inner cone so you never see through to the wall
  const core = new THREE.Mesh(new THREE.ConeGeometry(r * 0.72, h - 0.45, 24, 1, true), new THREE.MeshStandardMaterial({ color: 0x0f2414, roughness: 1, side: THREE.DoubleSide })); core.position.y = 0.4 + (h - 0.45) / 2; g.add(core);
  const trunk = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.08, 0.6, 12), new THREE.MeshStandardMaterial({ color: 0x4a3222, roughness: 0.95 })); trunk.position.y = 0.3; g.add(trunk);
  // warm fairy lights spiralling round, glass baubles, ribbon-free classic look, a gold star
  const bulbM = new THREE.MeshStandardMaterial({ color: 0xfff0c8, emissive: 0xffc870, emissiveIntensity: 2.2, roughness: 0.3 }), bulbG = new THREE.SphereGeometry(0.018, 8, 6);
  const lights = []; for (let i = 0; i < 260; i++) { const u = i / 260, y = 0.5 + u * (h - 0.8), a = u * 6.283 * 9 + rndS(i, 9) * 0.5, rr = R(y) * 0.93;
    const b = new THREE.Mesh(bulbG, bulbM); b.position.set(Math.cos(a) * rr, y + (rndS(i, 8) - 0.5) * 0.06, Math.sin(a) * rr); g.add(b); lights.push(b); }
  const cols = [0xa8161c, 0xc8a040, 0xd8dce4, 0x1f3f7a, 0x7a1020, 0xc8a040];
  for (let i = 0; i < 80; i++) { const y = 0.6 + rndS(i, 11) * (h - 1.1), a = rndS(i, 12) * 6.283, rr = R(y) * 0.9, sz = 0.045 + rndS(i, 13) * 0.035;
    const b = new THREE.Mesh(new THREE.SphereGeometry(sz, 18, 12), new THREE.MeshPhysicalMaterial({ color: cols[i % cols.length], metalness: 0.85, roughness: 0.12, clearcoat: 1 }));
    b.position.set(Math.cos(a) * rr, y - sz, Math.sin(a) * rr); b.castShadow = true; g.add(b);
    const cap = new THREE.Mesh(new THREE.CylinderGeometry(sz * 0.3, sz * 0.3, sz * 0.35, 10), new THREE.MeshStandardMaterial({ color: 0xc8a040, metalness: 0.9, roughness: 0.3 })); cap.position.copy(b.position).add(new THREE.Vector3(0, sz * 1.05, 0)); g.add(cap); }
  const starShape = new THREE.Shape(); for (let i = 0; i < 10; i++) { const rr = i % 2 ? 0.07 : 0.17, a = i / 10 * 6.283 + Math.PI / 2; i ? starShape.lineTo(Math.cos(a) * rr, Math.sin(a) * rr) : starShape.moveTo(Math.cos(a) * rr, Math.sin(a) * rr); }
  const star = new THREE.Mesh(new THREE.ExtrudeGeometry(starShape, { depth: 0.04, bevelEnabled: true, bevelSize: 0.012, bevelThickness: 0.012, bevelSegments: 2 }), new THREE.MeshStandardMaterial({ color: 0xe8c060, metalness: 0.9, roughness: 0.2, emissive: 0x8a6010, emissiveIntensity: 0.5 }));
  star.position.set(0, h + 0.08, -0.02); g.add(star);
  g.userData.R = R; return g;
}
