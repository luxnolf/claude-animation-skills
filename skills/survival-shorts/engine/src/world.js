// The survival channel's own cast, places and props. Everything is a function of time t: no state between frames.
import * as THREE from 'three';
import { makeHuman } from './human.js';
import { materials } from './materials.js';
import { V, lerp, clamp, range, smooth, easeOut } from './anim.js';

export const rng = (s = 1) => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
export const mat = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.75, ...o });
export function mesh(geo, m, pos = [0, 0, 0], rot = [0, 0, 0], scl = [1, 1, 1], sh = true) {
  const o = new THREE.Mesh(geo, m); o.position.set(...pos); o.rotation.set(...rot); o.scale.set(...scl); o.castShadow = o.receiveShadow = sh; return o;
}
const box = (x, y, z) => new THREE.BoxGeometry(x, y, z), ball = (r, s = 24) => new THREE.SphereGeometry(r, s, Math.round(s * .7)), cyl = (a, b, h, s = 20) => new THREE.CylinderGeometry(a, b, h, s);

// ---------- cast ----------
// Agent 07: orange suit, white helmet with an orange stripe, grey boots. `tilt` pivots the whole body at the hips.
export function agent({ suit = 0xff6a1a, helmet = 0xf4f4f0, stripe = 0xff6a1a, boots = 0x30343d, skin = 0xd99b7a, cap = false } = {}) {
  const M = materials();
  M.skin.color.set(skin); M.beard.color.set(skin); M.lip.color.set(0xa85e52);
  const h = makeHuman('hero');
  const own = new Map();
  h.root.traverse(o => {
    if (!o.isMesh) return;
    const swap = o.material === M.cloth ? suit : null;
    if (swap != null) { if (!own.has(swap)) { const c = M.cloth.clone(); c.color.set(swap); c.roughness = 0.7; own.set(swap, c); } o.material = own.get(swap); }
  });
  const B = mat(boots, { roughness: 0.5 }), Hm = new THREE.MeshPhysicalMaterial({ color: helmet, roughness: 0.3, clearcoat: 0.6 }), St = mat(stripe);
  for (const k of ['l', 'r']) {
    h.j[k + 'An'].add(mesh(ball(0.062), B, [0, -0.03, 0.05], [0, 0, 0], [1, 0.8, 2.1]), mesh(cyl(0.064, 0.064, 0.13), B, [0, 0.04, 0]));
    h.j[k + 'Wr'].add(mesh(ball(0.054), B, [0, -0.06, 0.004], [0, 0, 0], [0.95, 1.15, 0.85]));
  }
  const hd = h.j.head, brows = [];
  hd.traverse(o => { if (o.material === M.hair) { if (o.geometry.type === 'CapsuleGeometry') brows.push(o); else o.visible = false; } });
  for (const k of ['l', 'r']) h.j[k + 'Wr'].traverse(o => { if (o.isMesh) o.material = B; });
  hd.add(mesh(new THREE.SphereGeometry(0.128, 40, 20, 0, Math.PI * 2, 0, 1.5), cap ? mat(helmet, { roughness: 0.9 }) : Hm, [0, 0.112, -0.012], [-0.24, 0, 0], [0.95, 1.05, 1.05]));
  if (!cap) hd.add(mesh(new THREE.TorusGeometry(0.132, 0.011, 8, 40, Math.PI), St, [0, 0.112, -0.012], [0, Math.PI / 2, 0], [1.05, 1.05, 1.6]));
  hd.scale.setScalar(1.42);
  // bigger cartoon eyes
  const W = M.eyeWhite, K = mat(0x15161a, { roughness: 0.2 });
  h.pupils = [];
  for (const s of [-1, 1]) {
    hd.add(mesh(ball(0.027), W, [s * 0.036, 0.108, 0.082], [0, 0, 0], [1, 1.15, 0.62]));
    const p = mesh(ball(0.011), K, [s * 0.034, 0.108, 0.0985], [0, 0, 0], [1, 1.1, 0.5]); hd.add(p); h.pupils.push([p, s]);
  }
  h.look = (x = 0, y = 0, s = 1) => h.pupils.forEach(([p, k]) => { p.position.set(k * 0.034 + x * 0.011, 0.108 + y * 0.012, 0.0985); p.scale.set(s, 1.1 * s, 0.5); });
  const mouth0 = h.setMouth;   // brows go up in the middle when scared, not down
  h.setMouth = v => { mouth0(v); brows.forEach(b => { const s = Math.sign(b.position.x); b.position.y = 0.147 + v * 0.008; b.position.z = 0.1; b.rotation.z = Math.PI / 2 - s * (0.1 + v * 0.4); b.scale.set(1.5, 1.2, 1); }); };
  h.tilt = new THREE.Group(); h.root.position.y = -0.95; h.tilt.add(h.root);
  return h;
}
// arms and legs flailing while falling
export function flail(h, t, k = 1, sp = 9) {
  const a = Math.sin(t * sp), b = Math.cos(t * sp * 1.13), c = Math.sin(t * sp * .87 + 1);
  h.setPose({
    lSh: [-0.5 * a * k, 0, 1.9 + 0.45 * b * k], rSh: [0.5 * b * k, 0, -1.9 - 0.45 * a * k], lEl: [-0.5 - 0.35 * b * k, 0, 0], rEl: [-0.5 - 0.35 * a * k, 0, 0],
    lHip: [-0.35 - 0.4 * a * k, 0, 0.28], rHip: [-0.35 + 0.4 * a * k, 0, -0.28], lKn: [0.7 + 0.35 * b * k, 0, 0], rKn: [0.7 - 0.35 * b * k, 0, 0],
    neck: [-0.15, 0.1 * c, 0], head: [-0.15, 0.12 * c, 0], spine: [-0.15, 0.08 * a, 0],
  });
}
// flat skydiving arch
export const ARCH = { lSh: [-0.35, 0, 1.5], rSh: [-0.35, 0, -1.5], lEl: [-0.9, 0, 0.2], rEl: [-0.9, 0, -0.2], lHip: [0.2, 0, 0.35], rHip: [0.2, 0, -0.35], lKn: [0.75, 0, 0], rKn: [0.75, 0, 0], neck: [-0.4, 0, 0], head: [-0.35, 0, 0], spine: [-0.15, 0, 0], chest: [-0.1, 0, 0] };
export const DIVE = { lSh: [0.25, 0, 0.12], rSh: [0.25, 0, -0.12], neck: [-0.15, 0, 0], head: [-0.2, 0, 0] };
export const STAND = { lSh: [0.05, 0, 0.16], rSh: [0.05, 0, -0.16], lEl: [-0.25, 0, 0], rEl: [-0.25, 0, 0], lHip: [0, 0, 0.07], rHip: [0, 0, -0.07] };

// ---------- sky ----------
export function skyColors(scene, top, mid, horizon, floor = horizon) {
  const u = scene.userData.sky.material.uniforms; u.top.value.set(top); u.mid.value.set(mid); u.horizon.value.set(horizon); u.floorC.value.set(floor);
}
export const noGround = scene => scene.children.filter(o => o.material?.isShadowMaterial).forEach(o => { o.visible = false; });
export function cloud(seed = 1, s = 1, color = 0xffffff) {
  const r = rng(seed), g = new THREE.Group(), m = mat(color, { roughness: 1, emissive: color, emissiveIntensity: 0.22 });
  for (let i = 0; i < 9; i++) g.add(mesh(ball(1, 20), m, [(r() - .5) * 3.4, (r() - .4) * .8, (r() - .5) * 1.5], [0, 0, 0], [.6 + r() * .6, .45 + r() * .4, .6 + r() * .5], false));
  g.scale.setScalar(s); return g;
}
// things rushing upward past a falling body: wraps by time, so any frame can be drawn on its own
export function rush(n = 60, { R = 4, H = 16, len = 0.9, color = 0xffffff, op = 0.55, seed = 4, inner = 0.9, w = 0.008 } = {}) {
  const r = rng(seed), g = new THREE.Group(), it = [], m = new THREE.MeshBasicMaterial({ color, transparent: true, opacity: op, depthWrite: false });
  for (let i = 0; i < n; i++) { const a = r() * 6.283, d = inner + r() * R, o = mesh(box(w, len, w), m, [Math.cos(a) * d, 0, Math.min(.7, Math.sin(a) * d)], [0, 0, 0], [1, .5 + r(), 1], false); g.add(o); it.push([o, r() * H, .8 + r() * .4]); }
  g.update = (t, v = 14, o = op) => { m.opacity = o; for (const [q, y0, k] of it) q.position.y = ((y0 + t * v * k) % H + H) % H - H / 2; };
  return g;
}

// ---------- vehicles ----------
export function plane({ body = 0xf2f4f7, accent = 0xff6a1a, props = 0, tail = accent } = {}) {
  const g = new THREE.Group(), B = mat(body, { roughness: .35 }), A = mat(accent, { roughness: .4 }), D = mat(0x222831, { roughness: .4 });
  g.add(mesh(new THREE.CapsuleGeometry(.62, 5.2, 10, 28), B, [0, 0, 0], [Math.PI / 2, 0, 0]));
  g.add(mesh(box(9, .13, 1.25), B, [0, .1, .3]), mesh(box(3.2, .1, .75), B, [0, .3, -2.9]), mesh(box(.12, 1.35, .95), mat(tail), [0, .95, -2.9], [-.25, 0, 0]));
  g.add(mesh(box(1.28, .16, 4.6), A, [0, -.12, 0], [0, 0, 0], [1, 1, 1]));
  g.add(mesh(ball(.42), D, [0, .3, 2.75], [0, 0, 0], [1, .6, 1]));
  for (let i = 0; i < 6; i++) for (const s of [-1, 1]) g.add(mesh(ball(.12, 12), D, [s * .6, .18, 1.8 - i * .62], [0, 0, 0], [.25, 1, 1], false));
  g.add(mesh(box(.06, .95, .62), D, [.62, -.02, -1.75]));   // the open door
  g.spin = [];
  for (const x of props ? (props > 2 ? [-3, -1.7, 1.7, 3] : [-2, 2]) : []) {
    g.add(mesh(new THREE.CapsuleGeometry(.22, .8, 6, 16), B, [x, .05, .75], [Math.PI / 2, 0, 0]));
    const p = new THREE.Group(); p.position.set(x, .05, 1.4); p.add(mesh(box(1.3, .09, .03), D), mesh(box(.09, 1.3, .03), D)); g.add(p); g.spin.push(p);
  }
  return g;
}
export function car(color = 0x2f7de1) {
  const g = new THREE.Group(), C = new THREE.MeshPhysicalMaterial({ color, roughness: .3, clearcoat: .8 }), K = mat(0x1b1e25, { roughness: .4 }), W = mat(0xdfe6ee, { roughness: .3 });
  g.add(mesh(new THREE.CapsuleGeometry(.36, 1.7, 8, 20), C, [0, .5, 0], [0, 0, Math.PI / 2], [1, 1, 1.5]), mesh(new THREE.CapsuleGeometry(.34, .6, 8, 20), K, [-.08, .88, 0], [0, 0, Math.PI / 2], [1, 1, 1.25]), mesh(box(.9, .06, .78), C, [-.08, 1.2, 0]));
  for (const x of [-.72, .72]) for (const z of [-.5, .5]) g.add(mesh(cyl(.24, .24, .16, 24), K, [x, .26, z], [Math.PI / 2, 0, 0]), mesh(cyl(.12, .12, .17, 16), W, [x, .26, z], [Math.PI / 2, 0, 0]));
  for (const z of [-.33, .33]) g.add(mesh(ball(.08, 12), mat(0xfff2b0, { emissive: 0xffe58a, emissiveIntensity: .8 }), [1.17, .52, z]));
  return g;
}

// ---------- nature ----------
export function pine(h = 6, seed = 1, { snow = 0, color = 0x2f7d46 } = {}) {
  const g = new THREE.Group(), r = rng(seed), L = mat(color, { roughness: .95 }), S = mat(0xf5faff, { roughness: .9 }), T = mat(0x6b4427);
  g.add(mesh(cyl(h * .018, h * .034, h, 10), T, [0, h / 2, 0]));
  for (let i = 0; i < 6; i++) { const k = i / 5, y = h * (.24 + .7 * k), w = h * lerp(.26, .07, k); g.add(mesh(new THREE.ConeGeometry(w, h * .24, 11), L, [0, y, 0], [(r() - .5) * .08, r() * 6, (r() - .5) * .08])); if (snow) g.add(mesh(new THREE.ConeGeometry(w * .72, h * .15, 11), S, [0, y + h * .052, 0], [0, r() * 6, 0])); }
  return g;
}
// many trees in one draw call, for seeing a forest from above
export function forest(n, place, seed = 3, color = 0x2c7a43) {
  const g = new THREE.Group(), r = rng(seed), m = new THREE.Matrix4(), q = new THREE.Quaternion(), c = new THREE.Color();
  const A = new THREE.InstancedMesh(new THREE.ConeGeometry(1, 2.6, 8), mat(0xffffff, { roughness: 1 }), n);
  for (let i = 0; i < n; i++) { const [x, z] = place(r), s = .7 + r() * .8; m.compose(V(x, 1.3 * s, z), q, V(s, s, s)); A.setMatrixAt(i, m); A.setColorAt(i, c.set(color).offsetHSL(0, 0, (r() - .5) * .12)); }
  A.castShadow = A.receiveShadow = true; A.frustumCulled = false; g.add(A); return g;
}
export function branch(len = 2, seed = 1, snow = false, color = 0x2f7d46) {
  const g = new THREE.Group(), r = rng(seed), L = mat(color, { roughness: .95 }), S = mat(0xf5faff);
  g.add(mesh(cyl(.028, .055, len, 8), mat(0x6b4427), [len / 2, 0, 0], [0, 0, -Math.PI / 2 + Math.PI]));
  for (let i = 0; i < 9; i++) { const x = len * (.2 + .8 * i / 8), w = .34 * (1 - .4 * i / 8); g.add(mesh(new THREE.ConeGeometry(w * .5, w * 2.2, 7), L, [x, -.03, 0], [(i % 2 ? 1 : -1) * (1.1 + r() * .3), 0, -.7], [1, 1, .55])); if (snow) g.add(mesh(ball(.13, 10), S, [x, .07, 0], [0, 0, 0], [1.3, .5, 1])); }
  return g;
}
// water with moving waves
export function water(size = 60, seg = 70, color = 0x1f7fc4, o = {}) {
  const geo = new THREE.PlaneGeometry(size, size, seg, seg); geo.rotateX(-Math.PI / 2);
  const m = new THREE.Mesh(geo, new THREE.MeshPhysicalMaterial({ color, roughness: .32, clearcoat: .35, envMapIntensity: .4, flatShading: true, ...o })), P = geo.attributes.position; m.receiveShadow = true;
  m.update = (t, a = .06, rings = null) => {
    for (let i = 0; i < P.count; i++) { const x = P.getX(i), z = P.getZ(i); let y = a * (Math.sin(x * 1.3 + t * 1.6) + Math.cos(z * 1.7 + t * 1.2) * .7 + Math.sin((x + z) * 2.6 - t * 2) * .4);
      if (rings) { const d = Math.hypot(x - rings.x, z - rings.z), f = rings.t * 5; if (rings.t > 0) y += rings.amp * Math.sin((d - f) * 4) * Math.exp(-((d - f) ** 2) * .5) * Math.exp(-rings.t * .8); }
      P.setY(i, y); }
    P.needsUpdate = true; };
  m.update(0); return m;
}
// a burst of solid drops/clumps from a point; k = seconds since the burst
export function burst(n, color, { speed = 5, up = 1.4, size = .07, seed = 5, g = 9.8, spread = 1, dir = null } = {}) {
  const r = rng(seed), grp = new THREE.Group(), m = mat(color, { roughness: .4 }), it = [];
  for (let i = 0; i < n; i++) { const a = r() * 6.283, s = speed * (.35 + r()), o = mesh(ball(size * (.5 + r()), 10), m); const v = V(Math.cos(a) * s * .5 * spread, s * up * (.4 + r() * .7), Math.sin(a) * s * .5 * spread); if (dir) v.add(dir); it.push([o, v]); grp.add(o); }
  grp.update = (k, floor = -1e3) => { grp.visible = k > 0; if (k > 0) for (const [o, v] of it) { o.position.set(v.x * k, v.y * k - .5 * g * k * k, v.z * k); o.visible = o.position.y > floor; } };
  grp.update(-1); return grp;
}
export function arrow3(color, len = 1) {
  const g = new THREE.Group(), m = mat(color, { roughness: .4, emissive: color, emissiveIntensity: .35 });
  g.add(mesh(cyl(.075, .075, len, 16), m, [0, len / 2, 0]), mesh(new THREE.ConeGeometry(.19, .36, 20), m, [0, len + .16, 0])); return g;
}
export const pop = (t, a, d = .22) => { const k = range(t, a, a + d); return k <= 0 ? 0 : k >= 1 ? 1 : easeOut(k) * (1 + .25 * Math.sin(k * Math.PI)); };
export { V, lerp, clamp, range, smooth, easeOut };
