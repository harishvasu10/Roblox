// Magic mirrors for horror shots: a real reflection (three.js Reflector) plus
//  - a ripple you can trigger where something pushes through the glass,
//  - lists of objects that only exist in the reflection (onlyInMirror) or are missing from it (hideInMirror).
// Things standing behind the glass are hidden by the glass itself, so a character walking
// through the plane looks like it is stepping out of (or back into) the mirror.
import * as THREE from 'three';
import { Reflector } from 'three/addons/objects/Reflector.js';

const MirrorShader = {
  name: 'MagicMirror',
  uniforms: {
    color: { value: null }, tDiffuse: { value: null }, textureMatrix: { value: null },
    time: { value: 0 }, ripple: { value: new THREE.Vector3(0.5, 0.5, 0) }, aspect: { value: 1 },
    dark: { value: 0 }, fog: { value: new THREE.Color(0x0a0c14) },
  },
  vertexShader: /* glsl */`
    uniform mat4 textureMatrix;
    varying vec4 vUv; varying vec2 vLocal;
    #include <common>
    #include <logdepthbuf_pars_vertex>
    void main() {
      vUv = textureMatrix * vec4(position, 1.0);
      vLocal = uv;
      gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
      #include <logdepthbuf_vertex>
    }`,
  fragmentShader: /* glsl */`
    uniform vec3 color, fog; uniform sampler2D tDiffuse; uniform float time, aspect, dark; uniform vec3 ripple;
    varying vec4 vUv; varying vec2 vLocal;
    #include <logdepthbuf_pars_fragment>
    void main() {
      #include <logdepthbuf_fragment>
      vec2 d = vLocal - ripple.xy; d.x *= aspect;
      float r = length(d);
      float wave = sin(r * 38.0 - time * 12.0) * exp(-r * 4.0) * ripple.z;
      vec4 uv = vUv;
      uv.xy += normalize(d + 1e-5) * wave * 0.014 * uv.w;
      vec3 c = texture2DProj(tDiffuse, uv).rgb * color;
      c = mix(c, fog, dark);
      c += vec3(0.55, 0.65, 0.8) * max(wave, 0.0) * 0.1;
      // old silvering: darker, slightly smoky edges
      vec2 e = abs(vLocal - 0.5) * 2.0;
      c *= mix(1.0, 0.55, smoothstep(0.75, 1.0, max(e.x, e.y)));
      gl_FragColor = vec4(c, 1.0);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }`,
};

let frameId = 0;
// Call once per frame before composer.render(): each mirror re-renders its reflection at most once a frame
// (the AO and depth-of-field passes would otherwise trigger extra reflection renders).
export function nextMirrorFrame() { frameId++; }

export function magicMirror(width, height, { res = 512, tint = 0xa8b2bd, oval = false } = {}) {
  const aspect = width / height;
  const geo = oval ? new THREE.CircleGeometry(0.5, 48).scale(width, height, 1) : new THREE.PlaneGeometry(width, height);
  const m = new Reflector(geo, {
    shader: MirrorShader, color: tint, clipBias: 0.003, multisample: 0,
    textureWidth: Math.round(res * Math.min(1, aspect)), textureHeight: Math.round(res / Math.max(1, aspect)),
  });
  m.material.uniforms.aspect.value = aspect;
  m.onlyInMirror = [];   // objects drawn only in the reflection
  m.hideInMirror = [];   // objects left out of the reflection
  const base = m.onBeforeRender;
  let last = -1;
  m.onBeforeRender = function (renderer, scene, camera) {
    if (last === frameId) return;
    last = frameId;
    const saved = [...m.onlyInMirror, ...m.hideInMirror].map(o => o.visible);
    m.onlyInMirror.forEach(o => { o.visible = true; });
    m.hideInMirror.forEach(o => { o.visible = false; });
    base.call(this, renderer, scene, camera);
    [...m.onlyInMirror, ...m.hideInMirror].forEach((o, i) => { o.visible = saved[i]; });
  };
  // ripple(u, v, strength): u,v in 0..1 across the glass; strength 0 = calm.
  m.setRipple = (u, v, strength, t) => {
    m.material.uniforms.ripple.value.set(u, v, strength);
    m.material.uniforms.time.value = t;
  };
  m.setDark = (k) => { m.material.uniforms.dark.value = k; };
  return m;
}

// A reflection double of a character: same outfit but drained of colour, glassy, mirror-flipped,
// with the glowing creepy face. Pass a freshly loaded Character.
export function makeReflectionDouble(ch, { drain = 0.45, dim = 0.55, rim = 0x1b2440 } = {}) {
  const grey = new THREE.Color(0.5, 0.5, 0.55);
  ch.root.traverse(o => {
    if (!o.isMesh || !o.material || /^Face/.test(o.name)) return;
    const src = o.material;
    o.material = new THREE.MeshPhysicalMaterial({
      color: src.color.clone().lerp(grey, drain).multiplyScalar(dim), map: src.map || null,
      roughness: 0.22, clearcoat: 1, clearcoatRoughness: 0.15, emissive: rim, emissiveIntensity: 0.6,
      transparent: src.transparent, alphaTest: src.alphaTest,
    });
  });
  ch.root.scale.x = -1;          // a reflection is a mirror image
  ch.setFace('creepy', 2.2);
  return ch;
}
