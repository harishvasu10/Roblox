// Short #5 realism kit (Harish 14:04 UTC 2026-12-15: "this isn't real ... more texture ... real snow, not dirt ... handles aren't
// real ... realistic, not luxury"). Shared pieces any Short can import: real fresh snow, steel grab bars, a modern ordinary
// front door, a white interior door, light fir trees wearing snow.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

const ASSET = (p) => new URL('../../assets/' + p, import.meta.url).href;
const tl = new THREE.TextureLoader();
const tex = (p, srgb) => new Promise((ok, bad) => tl.load(ASSET(p), t => { if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; ok(t); }, undefined, bad));

// FRESH SNOW: near-white powder (no grey "dirt" map), fine grain normal at two scales, soft blue-grey drifts at large
// scale, and tiny sparkles that catch the light (real snow glints). World-space UVs, so any mesh size tiles evenly.
const SNOWTEX = {};
async function snowTex() { if (SNOWTEX.n) return SNOWTEX;
  [SNOWTEX.n, SNOWTEX.r, SNOWTEX.d] = await Promise.all([tex('tex/snow_floor_nor_gl_2k.jpg'), tex('tex/snow_floor_rough_2k.jpg'), tex('tex/snow_02_diff_2k.jpg', true)]); return SNOWTEX; }
export async function realSnow({ scale = 1.6, normal = 1.35, tint = 0xf7f9fc, sparkle = 1, drift = 1, key = '' } = {}) {
  const { n, r, d } = await snowTex();
  const m = new THREE.MeshStandardMaterial({ color: tint, roughness: 0.72, normalMap: n, roughnessMap: r, normalScale: new THREE.Vector2(normal, normal) });
  m.onBeforeCompile = sh => {
    sh.uniforms.uSc = { value: 1 / scale }; sh.uniforms.uPhoto = { value: d };
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vSW; varying vec3 vSWN;')
      .replace('#include <worldpos_vertex>', '#include <worldpos_vertex>\nvSW = (modelMatrix * vec4(transformed, 1.0)).xyz; vSWN = normalize(mat3(modelMatrix) * objectNormal);');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
      varying vec3 vSW; varying vec3 vSWN; uniform float uSc; uniform sampler2D uPhoto;
      float sh21(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float sn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.0-2.0*f);
        return mix(mix(sh21(i), sh21(i+vec2(1,0)), f.x), mix(sh21(i+vec2(0,1)), sh21(i+vec2(1,1)), f.x), f.y); }
      vec2 snowUV(){ vec3 a = abs(vSWN); return (a.y > 0.6 ? vSW.xz : (a.x > a.z ? vSW.zy : vSW.xy)) * uSc; }`)
      // the grain maps use world-space UVs
      .replace('#include <normal_fragment_maps>', `
        { vec2 su = snowUV(); vec3 n1 = texture2D(normalMap, su).xyz * 2.0 - 1.0; vec3 n2 = texture2D(normalMap, su * 0.23 + 0.37).xyz * 2.0 - 1.0;
          vec3 n3 = texture2D(normalMap, su * 0.055 + 0.71).xyz * 2.0 - 1.0; vec3 mapN = normalize(vec3((n1.xy * 0.6 + n2.xy * 0.7 + n3.xy * 0.9) * normalScale, n1.z));   /* v3: a third, wind-ripple scale so the snow reads at a distance */
          normal = normalize(tbn * mapN); }`)
      .replace('#include <roughnessmap_fragment>', `float roughnessFactor = roughness * (0.75 + 0.5 * texture2D(roughnessMap, snowUV()).g);`)
      .replace('#include <map_fragment>', `#include <map_fragment>
        { float d = sn(vSW.xz * 0.12) * 0.6 + sn(vSW.xz * 0.45) * 0.4;
          diffuseColor.rgb *= mix(vec3(1.0), vec3(0.8, 0.86, 0.96), smoothstep(0.3, 0.9, d) * ${(0.75 * drift).toFixed(2)});
          vec3 ph = texture2D(uPhoto, snowUV() * 0.5).rgb; float pl = dot(ph, vec3(0.333)); diffuseColor.rgb *= mix(1.0, clamp(pl * 1.25, 0.7, 1.08), 0.45); }   /* v3: real photo snow grain mixed in */`)
      .replace('#include <dithering_fragment>', `#include <dithering_fragment>
        { vec3 cell = floor(vSW * 140.0); float h = sh21(cell.xz + cell.y * 7.13);
          float tw = step(0.994, h) * smoothstep(0.2, 0.9, dot(normalize(vViewPosition), vec3(0.0, 0.0, 1.0))) * smoothstep(12.0, 3.0, length(vViewPosition));   // no sub-pixel glints far away = no shimmer
          gl_FragColor.rgb += vec3(0.9, 0.95, 1.0) * tw * ${(1.2 * sparkle).toFixed(2)}; }`);
    // tbn is only declared for USE_TANGENT-less normal maps through this name in three r16x:
    sh.fragmentShader = sh.fragmentShader.replace('normal = normalize(tbn * mapN); }', 'normal = normalize(tbn * mapN); }');
  };
  m.customProgramCacheKey = () => 'realSnow' + scale + normal + sparkle + drift + key;
  return m;
}

// SNOW-DUSTED: real snow resting on the up-facing surfaces of any prop (soft edge, not a white flat paint)
export function dustSnow(root, amount = 0.95) {
  root.traverse(o => { if (!o.isMesh || !o.material) return; const mats = Array.isArray(o.material) ? o.material : [o.material];
    const out = mats.map(m0 => { const m = m0.clone();
      m.onBeforeCompile = sh => {
        sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vDN; varying vec3 vDW;').replace('#include <worldpos_vertex>', '#include <worldpos_vertex>\nvDN = normalize(mat3(modelMatrix) * objectNormal); vDW = (modelMatrix * vec4(transformed,1.0)).xyz;');
        sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vDN; varying vec3 vDW;\nfloat dh(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }')
          .replace('#include <map_fragment>', `#include <map_fragment>
            float dK = smoothstep(0.35 + 0.25 * dh(floor(vDW.xz * 30.0)), 0.75, vDN.y) * ${amount.toFixed(2)};
            diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.94, 0.96, 1.0), dK);`)
          .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor = mix(roughnessFactor, 0.7, dK);');
      };
      m.customProgramCacheKey = () => 'dust' + amount + (m0.customProgramCacheKey ? m0.customProgramCacheKey() : ''); return m; });
    o.material = Array.isArray(o.material) ? out : out[0]; });
  return root;
}

// GRAB BAR: a real powder-coated steel safety rail (bent tube, round wall flanges with 3 screws each, chipped paint,
// a line of snow on top). Built along +x, mounted on a wall facing +z. len = centre-to-centre of the flanges.
export function grabBar({ len = 0.6, color = 0xb3261e, snow = true, snowM } = {}) {
  const g = new THREE.Group(), off = 0.085, r = 0.019;
  const paint = new THREE.MeshPhysicalMaterial({ color, roughness: 0.42, metalness: 0.25, clearcoat: 0.6, clearcoatRoughness: 0.35 });
  const steel = new THREE.MeshStandardMaterial({ color: 0xb9bcc0, roughness: 0.3, metalness: 1 });
  const pts = [], R = 0.05;
  pts.push(new THREE.Vector3(-len / 2, 0, 0));
  for (let i = 0; i <= 8; i++) { const a = Math.PI - i / 8 * Math.PI / 2; pts.push(new THREE.Vector3(-len / 2 + R + Math.cos(a) * R, 0, off - R + Math.sin(a) * R)); }
  for (let i = 0; i <= 8; i++) { const a = Math.PI / 2 - i / 8 * Math.PI / 2; pts.push(new THREE.Vector3(len / 2 - R + Math.cos(a) * R, 0, off - R + Math.sin(a) * R)); }
  pts.push(new THREE.Vector3(len / 2, 0, 0));
  const tube = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, false, 'centripetal'), 64, r, 16, false), paint); tube.castShadow = true; g.add(tube);
  for (const s of [-1, 1]) {
    const fl = new THREE.Mesh(new THREE.CylinderGeometry(0.038, 0.042, 0.012, 28), paint); fl.rotation.x = Math.PI / 2; fl.position.set(s * len / 2, 0, 0.006); fl.castShadow = true; g.add(fl);
    for (let k = 0; k < 3; k++) { const a = k / 3 * Math.PI * 2 + 0.5, sc = new THREE.Mesh(new THREE.SphereGeometry(0.0055, 10, 6), steel);
      sc.scale.z = 0.5; sc.position.set(s * len / 2 + Math.cos(a) * 0.028, Math.sin(a) * 0.028, 0.0125); g.add(sc); }
  }
  for (let i = 0; i < 7; i++) {   // worn spots where hands grab: bare steel showing through
    const c = new THREE.Mesh(new THREE.SphereGeometry(0.0195, 10, 8, 0, Math.PI * 2, 0, Math.PI / 2.6), steel);
    c.position.set(-len / 2 + R + 0.06 + i * (len - 2 * R - 0.12) / 6, 0.003, off); c.rotation.x = (i % 2 ? 1 : -1) * 0.5 + Math.PI / 2; c.scale.set(1, 0.4, 1); g.add(c); }
  if (snow && snowM) { const sb = new THREE.Mesh(new THREE.CapsuleGeometry(0.014, len - 2 * R - 0.02, 4, 10), snowM); sb.rotation.z = Math.PI / 2; sb.scale.set(0.7, 1, 1.1); sb.position.set(0, r + 0.006, off); g.add(sb); }
  return g;
}

// MODERN ORDINARY FRONT DOOR (US suburb, not antique): steel door painted, 2 tall recessed panels, a narrow glass light,
// brushed lever handle + deadbolt, white casing, a metal kick plate, a weather strip. Faces +z, bottom at y 0.
export function frontDoor({ color = 0x2b3a4a, w = 0.95, h = 2.1, glass = true } = {}) {
  const g = new THREE.Group();
  const paint = new THREE.MeshPhysicalMaterial({ color, roughness: 0.38, clearcoat: 0.5, clearcoatRoughness: 0.3 });
  const trim = new THREE.MeshStandardMaterial({ color: 0xf1efe9, roughness: 0.55 });
  const nickel = new THREE.MeshStandardMaterial({ color: 0xc9c7c2, roughness: 0.25, metalness: 1 });
  const add = (geo, mat, p, cast = true) => { const m = new THREE.Mesh(geo, mat); m.position.set(...p); m.castShadow = cast; m.receiveShadow = true; g.add(m); return m; };
  add(new THREE.BoxGeometry(w, h, 0.05), paint, [0, h / 2, 0.025]);
  // recessed panels: a raised frame around each (4 thin bevels)
  const panels = glass ? [[0, h * 0.73, w * 0.5, h * 0.36, true], [0, h * 0.3, w * 0.62, h * 0.36, false]] : [[0, h * 0.72, w * 0.62, h * 0.36], [0, h * 0.3, w * 0.62, h * 0.36]];
  for (const [px, py, pw, ph, gl] of panels) {
    if (gl) { add(new THREE.BoxGeometry(pw, ph, 0.012), new THREE.MeshPhysicalMaterial({ color: 0x3a4652, roughness: 0.05, metalness: 0.1, clearcoat: 1, transparent: true, opacity: 0.85 }), [px, py, 0.052]);
      for (const [gx, gy, gw, gh] of [[0, 0, 0.02, ph], [0, 0, pw, 0.02]]) add(new THREE.BoxGeometry(gw, gh, 0.02), trim, [px + gx, py + gy, 0.058], false); }
    for (const [bx, by, bw, bh] of [[0, ph / 2, pw + 0.04, 0.03], [0, -ph / 2, pw + 0.04, 0.03], [pw / 2, 0, 0.03, ph], [-pw / 2, 0, 0.03, ph]])
      add(new RoundedBoxGeometry(bw, bh, 0.022, 2, 0.008), paint, [px + bx, py + by, 0.058], false);
  }
  add(new THREE.BoxGeometry(w * 0.92, 0.22, 0.008), nickel, [0, 0.13, 0.054], false);   // kick plate
  // lever + rose + deadbolt
  const hx = w / 2 - 0.09;
  add(new THREE.CylinderGeometry(0.03, 0.03, 0.02, 24), nickel, [hx, 1.0, 0.06]).rotation.x = Math.PI / 2;
  const lev = add(new RoundedBoxGeometry(0.13, 0.022, 0.022, 2, 0.008), nickel, [hx - 0.06, 1.0, 0.085]);
  add(new THREE.CylinderGeometry(0.012, 0.012, 0.04, 12), nickel, [hx, 1.0, 0.075]).rotation.x = Math.PI / 2;
  add(new THREE.CylinderGeometry(0.028, 0.028, 0.018, 24), nickel, [hx, 1.17, 0.06]).rotation.x = Math.PI / 2;
  // casing (white trim) and a threshold
  for (const [cx, cy, cw, ch] of [[-w / 2 - 0.06, h / 2, 0.12, h + 0.12], [w / 2 + 0.06, h / 2, 0.12, h + 0.12], [0, h + 0.06, w + 0.24, 0.12]])
    add(new THREE.BoxGeometry(cw, ch, 0.04), trim, [cx, cy, 0.06]);
  add(new THREE.BoxGeometry(w + 0.1, 0.025, 0.12), nickel, [0, 0.012, 0.06], false);
  g.userData.lever = lev;
  return g;
}

// WHITE INTERIOR DOOR (ordinary modern house): smooth white 2-panel shaker door, square casing, round satin knob, hinges.
export function interiorDoor({ w = 0.82, h = 2.03, color = 0xf3f1ec } = {}) {
  const g = new THREE.Group();
  const paint = new THREE.MeshStandardMaterial({ color, roughness: 0.45 });
  const nickel = new THREE.MeshStandardMaterial({ color: 0xc8c6c0, roughness: 0.3, metalness: 1 });
  const add = (geo, mat, p) => { const m = new THREE.Mesh(geo, mat); m.position.set(...p); m.castShadow = m.receiveShadow = true; g.add(m); return m; };
  add(new THREE.BoxGeometry(w, h, 0.04), paint, [0, h / 2, 0.02]);
  for (const [py, ph] of [[h * 0.71, h * 0.42], [h * 0.25, h * 0.3]]) {
    const pw = w - 0.24;
    for (const [bx, by, bw, bh] of [[0, ph / 2, pw + 0.03, 0.025], [0, -ph / 2, pw + 0.03, 0.025], [pw / 2, 0, 0.025, ph], [-pw / 2, 0, 0.025, ph]])
      add(new THREE.BoxGeometry(bw, bh, 0.012), paint, [bx, py + by, 0.044]);
  }
  add(new THREE.SphereGeometry(0.03, 20, 14), nickel, [w / 2 - 0.07, 0.95, 0.08]);
  add(new THREE.CylinderGeometry(0.028, 0.028, 0.012, 20), nickel, [w / 2 - 0.07, 0.95, 0.046]).rotation.x = Math.PI / 2;
  add(new THREE.CylinderGeometry(0.008, 0.008, 0.04, 8), nickel, [w / 2 - 0.07, 0.95, 0.06]).rotation.x = Math.PI / 2;
  for (const hy of [0.25, h - 0.25]) add(new THREE.BoxGeometry(0.02, 0.09, 0.03), nickel, [-w / 2 + 0.005, hy, 0.03]);
  for (const [cx, cy, cw, ch] of [[-w / 2 - 0.045, h / 2, 0.07, h + 0.07], [w / 2 + 0.045, h / 2, 0.07, h + 0.07], [0, h + 0.035, w + 0.16, 0.07]])
    add(new THREE.BoxGeometry(cw, ch, 0.02), paint, [cx, cy, 0.03]);
  return g;
}

// FIR TREE: Poly Haven fir_tree_01 decimated to 4% (assets/ph/fir_tree_lo), snow resting on its branches
const FIRS = {};
export async function firTree(scale = 1, { snow = 0.85, mini = false } = {}) {
  const n = mini ? 'fir_tree_mini' : 'fir_tree_lo';   // mini = a lighter copy for small/far trees (assets/ph/fir_tree_mini)
  if (!FIRS[n]) FIRS[n] = (await new GLTFLoader().loadAsync(ASSET(`ph/${n}/${n}.gltf`))).scene;
  const t = FIRS[n].clone(true); t.scale.setScalar(scale);
  t.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; const m = o.material; if (m && m.map) { m.alphaTest = Math.max(m.alphaTest || 0, 0.4); m.transparent = false; m.side = THREE.DoubleSide; } } });
  if (snow) dustSnow(t, snow);
  return t;
}
