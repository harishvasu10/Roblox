// Short #4 v4 (Harish 2026-12-13 22:51 IST): "the main characters are very bright, give them some shade ... give more texture
// to the props, dresses, face, hair, everything". The shiny clear-coat plastic look is replaced by a MATTE material with a
// procedural detail map per surface kind: cloth weave + grime, hair strands, mottled skin; zombies add stains and dirt.
import * as THREE from 'three';

const CACHE = new Map();
function canvasTex(key, draw, size = 256) {
  if (CACHE.has(key)) return CACHE.get(key);
  const c = document.createElement('canvas'); c.width = c.height = size; const g = c.getContext('2d'); draw(g, size);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 4;
  CACHE.set(key, t); return t;
}
function rng(seed) { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; }

// values stay light (multiplied onto the material colour): 0.78 .. 1.0, so colours keep their identity
const cloth = (dirty) => canvasTex('cloth' + dirty, (g, n) => {
  const r = rng(dirty ? 7 : 3);
  g.fillStyle = '#f2f2f2'; g.fillRect(0, 0, n, n);
  for (let y = 0; y < n; y += 2) { g.fillStyle = `rgba(0,0,0,${0.035 + r() * 0.03})`; g.fillRect(0, y, n, 1); }       // weave rows
  for (let x = 0; x < n; x += 2) { g.fillStyle = `rgba(0,0,0,${0.03 + r() * 0.025})`; g.fillRect(x, 0, 1, n); }       // weave cols
  for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(${r() < 0.5 ? 0 : 255},${r() < 0.5 ? 0 : 255},${r() < 0.5 ? 0 : 255},${0.03 + r() * 0.04})`; g.fillRect(r() * n, r() * n, 1 + r() * 2, 1 + r() * 2); }
  for (let i = 0; i < 14; i++) { g.fillStyle = `rgba(40,35,30,${0.04 + r() * 0.06})`; g.beginPath(); g.ellipse(r() * n, r() * n, 10 + r() * 30, 6 + r() * 20, r() * 3, 0, 6.3); g.fill(); }   // soft grime
  if (dirty) {
    for (let i = 0; i < 10; i++) { g.fillStyle = `rgba(${60 + r() * 30},${40 + r() * 20},${25},${0.14 + r() * 0.14})`; g.beginPath(); g.ellipse(r() * n, r() * n, 6 + r() * 22, 4 + r() * 14, r() * 3, 0, 6.3); g.fill(); }   // mud
    for (let i = 0; i < 5; i++) { g.fillStyle = `rgba(70,22,20,${0.16 + r() * 0.12})`; g.beginPath(); g.ellipse(r() * n, r() * n, 4 + r() * 10, 3 + r() * 8, r() * 3, 0, 6.3); g.fill(); }   // dark stains
    g.strokeStyle = 'rgba(20,18,16,0.35)'; g.lineWidth = 1.2;
    for (let i = 0; i < 6; i++) { const x = r() * n, y = r() * n; g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 4; k++) g.lineTo(x + (r() - 0.5) * 30, y + r() * 18 * (k + 1)); g.stroke(); }   // tears
  }
  // bottom-up darkening on each face (ambient occlusion feel)
  const gr = g.createLinearGradient(0, 0, 0, n); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,0.1)'); g.fillStyle = gr; g.fillRect(0, 0, n, n);
});
const hair = () => canvasTex('hair', (g, n) => {
  const r = rng(11); g.fillStyle = '#e6e6e6'; g.fillRect(0, 0, n, n);
  for (let i = 0; i < 520; i++) { const x = r() * n, y = r() * n, L = 20 + r() * 60, c = r() < 0.5 ? 0 : 255;
    g.strokeStyle = `rgba(${c},${c},${c},${0.06 + r() * 0.1})`; g.lineWidth = 1 + r() * 1.5; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + (r() - 0.5) * 12, y + L / 2, x + (r() - 0.5) * 8, y + L); g.stroke(); }
});
const skin = (z) => canvasTex('skin' + z, (g, n) => {
  const r = rng(z ? 17 : 13); g.fillStyle = '#f4f4f4'; g.fillRect(0, 0, n, n);
  for (let i = 0; i < 260; i++) { g.fillStyle = `rgba(${z ? 40 : 120},${z ? 50 : 60},${z ? 60 : 50},${0.025 + r() * 0.04})`; g.beginPath(); g.arc(r() * n, r() * n, 3 + r() * 14, 0, 6.3); g.fill(); }
  if (z) { for (let i = 0; i < 6; i++) { g.fillStyle = `rgba(50,40,45,${0.12 + r() * 0.1})`; g.beginPath(); g.ellipse(r() * n, r() * n, 6 + r() * 14, 3 + r() * 8, r() * 3, 0, 6.3); g.fill(); }   // bruises
    for (let i = 0; i < 3; i++) { g.strokeStyle = 'rgba(90,30,30,0.35)'; g.lineWidth = 2; const x = r() * n, y = r() * n; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 14 + r() * 10, y + (r() - 0.5) * 8); g.stroke(); } }   // scratches
});

const kindOf = (name) => /hair|bun|lock|tuft|curl|pony|mohawk|fringe/i.test(name) ? 'hair' : /skin|head|hand|rip(?!dirt)/i.test(name) ? 'skin' : 'cloth';

// matte + detail on every non-face mesh; `shade` darkens the main cast a touch (Harish: too bright)
export function matteDetail(root, { zombie = false, shade = 1, roughness = 0.82, plainSkin = false } = {}) {
  root.traverse(o => {
    if (!o.isMesh || !o.material || o.material.map) return;                 // face decals keep their maps
    const m = o.material, nm = (m.name || '') + ' ' + (o.name || ''), k = kindOf(nm);
    const map = k === 'hair' ? hair() : k === 'skin' ? (plainSkin ? null : skin(zombie)) : cloth(zombie);   // plainSkin: smooth SensBlox skin
    const col = m.color.clone().multiplyScalar(k === 'skin' && plainSkin ? 1 : shade);
    if (zombie && k === 'cloth') { const l = col.r * 0.3 + col.g * 0.55 + col.b * 0.15; col.lerp(new THREE.Color(l, l, l * 0.95), 0.3).lerp(new THREE.Color(0.56, 0.56, 0.54), 0.15); }   // v5: faded, dusty and LIGHT (Harish refs 2026-12-14)
    o.material = new THREE.MeshStandardMaterial({ color: col, map, roughness: k === 'hair' ? 0.6 : roughness, metalness: 0,
      emissive: m.emissive, emissiveIntensity: m.emissiveIntensity });
    o.material.name = m.name;
  });
}

// the same detail for set props (boxes, walls, cars): a light grime map
export function grimeProps(root, k = 1) {
  root.traverse(o => { if (!o.isMesh || !o.material || o.material.map || !o.material.isMeshStandardMaterial || o.isInstancedMesh) return;
    o.material.map = cloth(k > 1); o.material.needsUpdate = true; });
}
