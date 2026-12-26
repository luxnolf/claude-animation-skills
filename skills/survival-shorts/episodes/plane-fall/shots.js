import * as THREE from 'three';
import { cam, place, shake, kf, easeIn, easeInOut } from './anim.js';
import { glowSprite, sparks } from './props.js';
import { agent, flail, ARCH, DIVE, STAND, skyColors, noGround, cloud, rush, plane, pine, forest, branch, water, burst, arrow3, pop, mesh, mat, rng, V, lerp, clamp, range, smooth, easeOut } from './world.js';
import { lerpPose } from './human.js';

export const HOOK = [[0, 2.75, 'No parachute.\n60 seconds.'], [50.1, 99, 'Lake or\nforest?']];
export const HOT = /sixty|lake|forest|hundred|twenty|flat|faster|isn't|seventy|nobody|1944|parachute|snow|sprained/i;
const YEL = '#ffd21f', RED = '#ff4b3a', GRN = '#5fe07a', BLU = '#6fd0ff';
const feet = n => Math.max(0, Math.round(n / 10) * 10).toLocaleString('en-US') + ' FT';
const alt = (n, bar, color = '#fff') => ({ label: 'ALTITUDE', value: feet(n), bar, color });
const mph = (n, color) => ({ label: 'SPEED', value: Math.round(n) + ' MPH', bar: Math.min(1, n / 180), color });
const FALL = [Math.PI / 2 - .12, 0, 0];

function sky(makeStage, opt = {}) { const s = makeStage({ shadowSize: 4, ...opt }); noGround(s); skyColors(s, 0x1668c9, 0x4d9fee, 0xa9d8fa, 0x86bfe9); return s; }
function clouds(scene, list) { const c = list.map(([x, y, z, s], i) => { const o = cloud(i + 3, s); o.position.set(x, y, z); scene.add(o); return o; }); return c; }
// the ground far below: lake on the left, forest on the right
function land(scene, y = -60) {
  const g = new THREE.Group(); g.position.y = y; scene.add(g);
  g.add(mesh(new THREE.PlaneGeometry(260, 260), mat(0x86b65a, { roughness: 1 }), [0, -.3, 0], [-Math.PI / 2, 0, 0]));
  const r = rng(8);
  for (let i = 0; i < 26; i++) g.add(mesh(new THREE.PlaneGeometry(12 + r() * 16, 10 + r() * 14), mat([0xa9c765, 0xc9bd62, 0x74a84e, 0x9dbd58][i % 4], { roughness: 1 }), [(r() - .5) * 190, -.2 + i * .004, (r() - .5) * 190], [-Math.PI / 2, 0, r() * .5]));
  const sh = new THREE.Shape(); for (let i = 0; i <= 48; i++) { const a = i / 48 * 6.2832, d = 15.5 + 2.4 * Math.sin(a * 3 + 1) + 1.3 * Math.sin(a * 5); sh[i ? 'lineTo' : 'moveTo'](Math.cos(a) * d * .8, Math.sin(a) * d * 1.45); }
  const geo = new THREE.ShapeGeometry(sh, 40);
  g.add(mesh(geo, mat(0xe6d79c, { roughness: 1 }), [-14.5, .02, 0], [-Math.PI / 2, 0, 0], [1.1, 1.06, 1]), mesh(geo, new THREE.MeshPhysicalMaterial({ color: 0x1d83d4, roughness: .15, clearcoat: 1 }), [-14.5, .1, 0], [-Math.PI / 2, 0, 0]));
  g.add(forest(620, r => { const a = r() * 6.283, d = Math.sqrt(r()); return [15.5 + Math.cos(a) * d * 13, Math.sin(a) * d * 24]; }));
  return g;
}

// 1  out of the plane, frame one is already mid-scream
function out({ makeStage }) {
  const scene = sky(makeStage), a = agent(), p = plane({ props: 2 }); scene.add(a.tilt, p); const ru = rush(46, { R: 3 }); scene.add(ru);
  clouds(scene, [[-9, 7, -22, 2.6], [9, 12, -26, 3], [3, -6, -20, 2.4]]); const c = cam(46);
  return { scene, camera: c, update(t) {
    p.position.set(.4 - t * .5, 4.6 + t * 1.7, -5.2 - t * .4); p.rotation.set(-.12, 1.15, .1); p.spin.forEach(s => { s.rotation.z = t * 40; });
    flail(a, t + .4, 1.1, 11); a.setMouth(1); a.look(0, -.3, .7);
    a.tilt.position.set(.05, .1 - t * .2, 0); a.tilt.rotation.set(-.5 + t * .5, .25, .35 - t * .45); ru.update(t, 11, .5);
    const s = shake(t * 3, 5); place(c, [s[0] - .2, -1.05 + s[1], 3.15], [0, .55, 0], .06);
    return { hud: alt(10000 - t * 176, 1) };
  } };
}
// 2  looking down past him: it is a very long way
function down({ makeStage }) {
  const scene = sky(makeStage), a = agent(); scene.add(a.tilt); const L = land(scene, -58), ru = rush(50, { R: 3 }); scene.add(ru); clouds(scene, [[-7, -24, 5, 2], [9, -30, -9, 2.4]]); const c = cam(52);
  return { scene, camera: c, update(t) {
    flail(a, t * 1.1, 1, 10); a.setMouth(.9); a.look(0, .6, .75);
    a.tilt.position.set(0, -.5 - t * .35, 0); a.tilt.rotation.set(-Math.PI / 2 + .55, .25 * Math.sin(t * 2), t * .5); L.position.y = -58 + t * 2; ru.update(t, 15, .45);
    const s = shake(t * 3, 4, 2); place(c, [s[0], 2.5 + s[1], .5], [0, -3, -.1]); return { hud: alt(9750 - t * 176, .97) };
  } };
}
// 3  face, with the clock on it
function face({ makeStage }) {
  const scene = sky(makeStage), a = agent(); scene.add(a.tilt); const ru = rush(50, { R: 2.4, w: .006, inner: .7 }); scene.add(ru); clouds(scene, [[-6, 1, -15, 2], [7, -3, -17, 2.2]]); const c = cam(34);
  return { scene, camera: c, update(t) {
    flail(a, t + 2, .8, 10); a.setMouth(.55 + .4 * Math.sin(t * 19) ** 2); a.look(Math.sin(t * 7), -.5, .8);
    a.tilt.position.set(0, -.55, 0); a.tilt.rotation.set(.28, .1 * Math.sin(t * 5), .12 * Math.sin(t * 4)); ru.update(t, 17, .5);
    const s = shake(t * 4, 4, 5); place(c, [.1 + s[0], .1 + s[1], 2.5 - t * .28], [0, .22, 0]);
    return { hud: { label: 'TIME LEFT', value: Math.ceil(60 - t * 1.4) + ' SEC', bar: 1 - t * .02, color: YEL } };
  } };
}
// 4  pick one
function pick({ makeStage }) {
  const scene = sky(makeStage), a = agent(); scene.add(a.tilt); const L = land(scene, -46), ru = rush(36, { R: 3 }); scene.add(ru); const c = cam(56);
  return { scene, camera: c, update(t, T) {
    a.setPose(lerpPose(ARCH, { ...ARCH, lSh: [-.2, 0, 1.9] }, .5 + .5 * Math.sin(t * 6))); a.tilt.position.set(0, -.8, .85); a.tilt.rotation.set(FALL[0], 0, Math.PI, 'YXZ'); a.tilt.rotation.y = .3 * Math.sin(t * 1.6);
    L.position.y = -46 + t * 2.2; ru.update(t, 15, .35); const s = shake(t * 2, 3, 3); place(c, [s[0], 3.4, .05 + s[1]], [0, -10, 0]);
    const l = pop(T, 5.5), f = pop(T, 6.2);
    return { hud: alt(9200 - t * 176, .9), labels: [{ text: 'LAKE', x: 170, y: 560, k: l, size: 74, color: BLU, rot: -5 }, { text: 'FOREST', x: 535, y: 560, k: f, size: 66, color: GRN, rot: 5 }, { text: 'OR', x: 345, y: 690, k: pop(T, 5.85), size: 44 }] };
  } };
}
// 5 & 6  speeding up to 120, then no more
function fast(level) { return ({ makeStage }) => {
  const scene = sky(makeStage), a = agent(); scene.add(a.tilt); const ru = rush(90, { R: 3.4, len: 1.5 }); scene.add(ru); const cl = clouds(scene, [[-4, 0, -9, 1.3], [5, -9, -11, 1.6], [-5, -18, -10, 1.5], [4, -27, -9, 1.3]]); const c = cam(40);
  return { scene, camera: c, update(t) {
    const v = level ? 120 : 120 * Math.tanh((t + .25) * .85), u = level ? smooth(range(t, .6, 1.2)) : 0;
    if (level) a.setPose(lerpPose(ARCH, { ...ARCH, rSh: [-1.9, 0, -.5], rEl: [-1.9, 0, 0] }, u)); else flail(a, t, 1 - .5 * range(t, 2, 4), 9);
    a.setMouth(level ? .12 : .75); a.look(level ? Math.sin(t * 2.4) * .8 : 0, level ? .5 : -.5, level ? 1.15 : .8);
    a.tilt.position.set(0, .05, 0); a.tilt.rotation.set(level ? .75 : .55 + .15 * Math.sin(t * 3), -.65 + t * .12, .1 * Math.sin(t * 2.2));
    cl.forEach((o, i) => { o.position.y = ((i * 9 + t * v * .11) % 36) - 18; }); ru.update(t * (level ? 1 : .4 + t * .16), 19, .2 + v / 300);
    const s = shake(t * 4, 1 + v / 40, 4), z = level ? 3.5 - t * .25 : 3.9 - t * .2; place(c, [s[0] + .25, .1 + s[1], z], [0, .12, 0], .05 * Math.sin(t));
    return { hud: mph(v, level ? YEL : v > 110 ? RED : '#fff'), labels: level ? [{ text: '120', x: 360, y: 725, k: pop(t, 1.85) * (1 + .03 * Math.sin(t * 18)), size: 150, color: YEL }, { text: 'AND THAT\'S IT', x: 360, y: 825, k: pop(t, 2.1), size: 48 }] : [] };
  } };
}; }
// 7  air up, gravity down
function forces({ makeStage }) {
  const scene = sky(makeStage), a = agent(); scene.add(a.tilt); const c = cam(40), ru = rush(50, { R: 3 }); scene.add(ru);
  const up = [-.62, 0, .62].map(x => { const o = arrow3(0x35b6ff, .75); o.position.x = x; scene.add(o); return o; }), dn = [-.62, 0, .62].map(x => { const o = arrow3(0xff4a36, .75); o.rotation.x = Math.PI; o.position.x = x; scene.add(o); return o; });
  return { scene, camera: c, update(t) {
    a.setPose(ARCH); a.setMouth(.1); a.look(0, .2); a.tilt.position.set(0, 0, 0); a.tilt.rotation.set(1.3, 0, .05 * Math.sin(t * 3)); ru.update(t, 17, .3);
    const k = pop(t, .1), g = pop(t, 1.45), w = .05 * Math.sin(t * 9); up.forEach(o => { o.scale.setScalar(k + .001); o.position.y = -1.6 + w; }); dn.forEach(o => { o.scale.setScalar(g + .001); o.position.y = 1.65 - w; });
    const s = shake(t * 2, 1.5, 6); place(c, [Math.sin(.35 - t * .1) * 4.6 + s[0], .15 + s[1], Math.cos(.35 - t * .1) * 4.6], [0, 0, 0]);
    return { hud: mph(120, YEL), labels: [{ text: 'AIR', x: 360, y: 850, k, size: 62, color: BLU }, { text: 'GRAVITY', x: 360, y: 290, k: g, size: 62, color: RED }] };
  } };
}
// 8  flat is slow, headfirst is fast
function flat({ makeStage }) {
  const scene = sky(makeStage), a = agent(); scene.add(a.tilt); const c = cam(42), ru = rush(110, { R: 3, len: 1.6 }); scene.add(ru); const cl = clouds(scene, [[-5, 0, -11, 1.4], [5, -12, -12, 1.6], [0, -24, -13, 1.5]]);
  return { scene, camera: c, update(t) {
    const k = easeInOut(range(t, 1.3, 1.95)); a.setPose(lerpPose(ARCH, DIVE, k)); a.setMouth(k * .85); a.look(0, -.2, 1 - .3 * k);
    a.tilt.rotation.set(lerp(1.35, Math.PI - .12, k), lerp(.5, .35, k), 0, 'YXZ'); a.tilt.position.set(0, .1 - k * .3 + .04 * Math.sin(t * 8), 0);
    const v = lerp(120, 170, smooth(range(t, 1.5, 3.4))); cl.forEach((o, i) => { o.position.y = ((i * 12 + t * (13 + k * 14)) % 36) - 18; }); ru.update(t, 17 + 9 * k, .3 + .45 * k);
    const s = shake(t * 4, 2 + 4 * k, 7); place(c, [s[0], .15 + s[1], 4.1 - k * .3], [0, .05, 0]);
    return { hud: mph(v, k > .5 ? RED : GRN), labels: [{ text: 'SLOWER', x: 360, y: 300, k: pop(t, .5) * (1 - k), size: 78, color: GRN }, { text: 'WAY FASTER', x: 360, y: 285, k: pop(t, 2.5), size: 72, color: RED }] };
  } };
}
// 9  the soft-looking lake
function lake({ makeStage }) {
  const scene = makeStage({ shadowSize: 6 }); noGround(scene); skyColors(scene, 0x1668c9, 0x5fb0f2, 0xc6e8fb); const w = water(46, 90, 0x1b86cf); scene.add(w);
  const r = rng(5); for (let i = 0; i < 26; i++) { const p = pine(3 + r() * 2.5, i); p.position.set(-15 + i * 1.2, 0, -18 - r() * 4); scene.add(p); }
  scene.add(mesh(new THREE.SphereGeometry(14, 30, 16), mat(0x5f9b52, { roughness: 1 }), [-12, -11, -30]), mesh(new THREE.SphereGeometry(16, 30, 16), mat(0x6da65a, { roughness: 1 }), [13, -13, -34]));
  const duck = new THREE.Group(), Y = mat(0xffd21f, { roughness: .3 }); duck.add(mesh(new THREE.SphereGeometry(.34, 24, 18), Y, [0, .2, 0], [0, 0, 0], [1.25, .8, 1]), mesh(new THREE.SphereGeometry(.22, 24, 18), Y, [.28, .56, 0]), mesh(new THREE.ConeGeometry(.09, .2, 12), mat(0xff7a1a), [.53, .54, 0], [0, 0, -Math.PI / 2]), mesh(new THREE.SphereGeometry(.035, 10, 8), mat(0x111111), [.42, .63, .13]), mesh(new THREE.SphereGeometry(.035, 10, 8), mat(0x111111), [.42, .63, -.13]), mesh(new THREE.ConeGeometry(.12, .3, 12), Y, [-.43, .35, 0], [0, 0, 1])); scene.add(duck);
  const rock = mesh(new THREE.IcosahedronGeometry(.45, 1), mat(0x8c919b, { roughness: .9, flatShading: true })); scene.add(rock); const b = burst(90, 0xe4f6ff, { speed: 5.5, up: 1.5, size: .1 }); scene.add(b); const c = cam(40), TI = 1.72;
  return { scene, camera: c, update(t) {
    const k = t - TI; w.update(t, .05, { x: 0, z: 0, t: k, amp: .45 }); rock.position.set(0, k < 0 ? -k * 34 : -2, 0); rock.visible = k < 0; b.update(k, -.1);
    const bob = k > 0 ? Math.min(k * 5, 2.4) - 4.2 * k * k * .4 : 0; duck.position.set(k > 0 ? -.55 - k * 1.6 : -.55, .02 + .04 * Math.sin(t * 3) + Math.max(0, bob), .9); duck.rotation.set(0, .3 + (k > 0 ? k * 7 : 0), k > 0 ? k * 5 : .05 * Math.sin(t * 2.4));
    const s = shake(t * (k > 0 ? 8 : 1), k > 0 ? 9 * Math.exp(-k * 3) + 1 : 1, 2); place(c, [.4 + s[0], 1.35 + s[1], 5.8 - t * .35], [0, .75, 0]);
    return { flash: k > 0 ? .55 * Math.exp(-k * 14) : 0, labels: [{ text: 'NOPE', x: 360, y: 350, k: pop(t, TI + .06), size: 130, color: RED, rot: -6 }] };
  } };
}
// 10  how fast is too fast: two columns out of the lake
function limit({ makeStage }) {
  const scene = makeStage({ shadowSize: 5 }); noGround(scene); skyColors(scene, 0x0f3f86, 0x2f78c4, 0x86c0ea); const w = water(46, 80, 0x1766a8); scene.add(w); const c = cam(40);
  const G = mesh(new THREE.CylinderGeometry(.55, .55, 1, 36), mat(0x3fce63, { roughness: .35 })), R = mesh(new THREE.CylinderGeometry(.55, .55, 1, 36), mat(0xff4030, { roughness: .35 })); scene.add(G, R);
  const a = agent(); scene.add(a.tilt); const lim = mesh(new THREE.BoxGeometry(4.2, .05, .05), mat(0xffffff, { emissive: 0xffffff, emissiveIntensity: .6 })); scene.add(lim);
  return { scene, camera: c, update(t) {
    w.update(t, .05); const g = easeOut(range(t, .5, 2.6)) * 2.0 + .02, r = easeOut(range(t, 5.55, 6.9)) * 3.43 + .02;
    G.scale.y = g; G.position.set(-.85, g / 2 - .05, 0); R.scale.y = r; R.position.set(.85, r / 2 - .05, 0); R.visible = t > 5.5; lim.position.set(0, 1.97, .6); lim.scale.x = easeOut(range(t, 2.4, 3)) + .001;
    const sc = Math.sin(t * 5) * .04; if (t < 5.5) { flail(a, t, .35, 5); a.setMouth(.2); a.look(-.7, -.3); a.tilt.position.set(.85, 1.55 + sc, 0); a.tilt.rotation.set(0, -.35, 0); } else { a.setPose({ ...STAND, lSh: [-2.7, 0, .3], rSh: [-2.7, 0, -.3], lEl: [-.9, 0, 0], rEl: [-.9, 0, 0] }); a.setMouth(.9); a.look(0, -.6, .7); a.tilt.position.set(.85, r + .93, 0); a.tilt.rotation.set(0, -.15, .04 * Math.sin(t * 22)); }
    const z = lerp(7.6, 9.4, smooth(range(t, 5.3, 6.6))), y = lerp(1.6, 2.5, smooth(range(t, 5.3, 6.6))), s = shake(t * 2, 1.5); place(c, [s[0], y + .3 + s[1], z], [0, y - .1, 0]);
    return { labels: [{ text: '~70 MPH', at: V(-.85, g + .3, 0), k: pop(t, 3.7), size: 60, color: GRN }, { text: 'SURVIVAL LIMIT\nIN WATER', x: 360, y: 215, k: pop(t, 2.1), size: 44 }, { text: 'YOU', at: V(.85, r * .62, .6), k: pop(t, 5.7), size: 60 }, { text: '120', at: V(.85, r * .62 - .45, .6), k: pop(t, 6.4), size: 70, color: YEL }] };
  } };
}
// 11  the few who do: down through the branches, slower at every one
function trees({ makeStage }) {
  const scene = makeStage({ shadowSize: 5 }); noGround(scene); skyColors(scene, 0x1668c9, 0x5fb0f2, 0xcfeafa, 0x9cc9a0); const a = agent(); scene.add(a.tilt); const c = cam(46), r = rng(12);
  for (let i = 0; i < 16; i++) { const p = pine(13 + r() * 4, i, { color: i % 2 ? 0x2f7d46 : 0x3a8c50 }); p.position.set((i % 8 - 3.5) * 2.6 + r(), 0, -4 - Math.floor(i / 8) * 3 - r() * 2); scene.add(p); }
  const trunk = mesh(new THREE.CylinderGeometry(.2, .42, 26, 14), mat(0x6b4427), [-1.5, 8, -.7]); scene.add(trunk, mesh(new THREE.PlaneGeometry(60, 60), mat(0x5b8a48, { roughness: 1 }), [0, 0, 0], [-Math.PI / 2, 0, 0]));
  const H = [[2.35, 9.6], [2.95, 7.9], [3.6, 6.4], [4.3, 5.1]], V0 = [120, 88, 58, 33, 14];
  const br = H.map(([t0, y], i) => { const L = new THREE.Group(), A = branch(2.7, i + 1); L.add(A); L.position.set(-1.45, y - .75, -.35); L.rotation.y = -.12; scene.add(L); const b = burst(26, i % 2 ? 0x2f7d46 : 0x7a5230, { speed: 3, up: 1.1, size: .055, seed: 20 + i }); b.position.set(.1, y - .5, 0); scene.add(b); return { t0, L, b }; });
  const path = [[0, 24], [2.35, 9.6], [2.95, 7.9], [3.6, 6.4], [4.3, 5.1], [5.6, 4.1]];
  return { scene, camera: c, update(t) {
    const y = kf(t, path, x => x), n = H.filter(h => t >= h[0]).length, k = n ? t - H[n - 1][0] : 9, j = Math.exp(-k * 7);
    flail(a, t, n ? .8 : 1, n ? 7 : 10); a.setMouth(n ? .4 + .6 * j : .9); a.look(0, -.5, .75); a.tilt.position.set(.15, y, 0); a.tilt.rotation.set(.9 + .45 * Math.sin(n * 2.2 + k * 2), -.25, .5 * Math.sin(n * 1.9 + k * 1.5));
    br.forEach(({ t0, L, b }) => { const q = t - t0; L.rotation.z = q > 0 ? -1.5 * easeOut(q / .5) : 0; b.update(q); });
    const s = shake(t * 9, 1 + 8 * j * (n > 0), 3); place(c, [.75 + s[0], y + .35 + s[1], 4.6], [0, y - .1, 0]); const v = n ? lerp(V0[n], V0[n - 1], j) : 120;
    return { hud: mph(v, v > 80 ? RED : v > 40 ? YEL : GRN) };
  } };
}
// 12  1944
function night(makeStage, o = {}) { const s = makeStage({ sun: 1.5, sunDir: [3, 6, 3], ...o }); noGround(s); skyColors(s, 0x07112e, 0x122a58, 0x2b4d80, 0x1a3157); s.environmentIntensity = .5; const st = new THREE.Group(), r = rng(3), m = new THREE.MeshBasicMaterial({ color: 0xdfe9ff }); for (let i = 0; i < 90; i++) { const a = r() * 6.283, e = r() * 1.4; st.add(mesh(new THREE.SphereGeometry(.09 + r() * .1, 6, 5), m, [Math.cos(a) * Math.cos(e) * 60, Math.sin(e) * 60, Math.sin(a) * Math.cos(e) * 60], [0, 0, 0], [1, 1, 1], false)); } s.add(st, mesh(new THREE.SphereGeometry(3.4, 30, 20), new THREE.MeshBasicMaterial({ color: 0xfff3cf }), [-9, 21, -48], [0, 0, 0], [1, 1, 1], false)); return s; }
const airman = () => agent({ suit: 0x7a5a38, helmet: 0x4b3423, boots: 0x2a211b, cap: true });
function fire(scene, parent, pts) { const r = rng(9), f = []; pts.forEach(p => { for (let i = 0; i < 12; i++) { const g = glowSprite(i % 3 ? 0xff7a1c : 0xffc040, 1); parent.add(g); f.push([g, p, r(), .7 + r() * .6, r() * 6]); } }); return t => f.forEach(([g, p, o, s, a]) => { const k = (t * 1.5 * s + o) % 1; g.position.set(p[0] + Math.sin(a) * .22 * k, p[1] + .15 + Math.cos(a) * .25 * k, p[2] - k * 2.9); g.scale.setScalar(lerp(1.5, .3, k)); g.material.opacity = (1 - k) * .8; }); }
function bomber({ makeStage }) {
  const scene = night(makeStage, { shadowSize: 7 }), p = plane({ body: 0x55604f, accent: 0x2b3029, tail: 0x47513f, props: 4 }); scene.add(p); const fl = fire(scene, p, [[1.7, .2, 0], [.1, .55, -1.2], [-1.7, .2, 0]]); const li = new THREE.PointLight(0xff7a2a, 40, 16); scene.add(li); clouds(scene, []);
  const a = airman(); scene.add(a.tilt); const c = cam(46);
  return { scene, camera: c, update(t) {
    p.position.set(-.9 + t * .3, .9 - t * .06, -7.5); p.rotation.set(.05, .95, -.1 + .02 * Math.sin(t * 5)); p.spin.forEach(s => { s.rotation.z = t * 40; }); fl(t); li.position.set(p.position.x, 2, -6); li.intensity = 40 + 14 * Math.sin(t * 23);
    const k = t - 2.8; a.tilt.visible = k > 0; if (k > 0) { flail(a, t, .8, 8); a.setMouth(.6); a.tilt.scale.setScalar(lerp(.55, 1, range(k, 0, .7))); a.tilt.position.set(p.position.x + .4 - k * .25, .5 - k * 1.5, -3 + k * 2.1); a.tilt.rotation.set(k * 1.7, .4, k); }
    const s = shake(t * 3, 4); place(c, [.6 + s[0], .2 + s[1], 6.4 - t * .3], [0, .6, -2]); return { labels: [{ text: '1944', x: 360, y: 260, k: pop(t, .25) * (1 - range(t, 1.5, 1.7)), size: 150, color: YEL }, { text: 'NICHOLAS\nALKEMADE', x: 360, y: 270, k: pop(t, 1.7), size: 62 }] };
  } };
}
function nightFall({ makeStage }) {
  const scene = night(makeStage), a = airman(); scene.add(a.tilt); const ru = rush(60, { R: 3, color: 0x9fbbe8 }); scene.add(ru); const cl = [[-4, 0, -9, 1.2], [5, -14, -10, 1.4]].map(([x, y, z, s], i) => { const o = cloud(i + 4, s, 0x4a6796); o.position.set(x, y, z); scene.add(o); return o; }), c = cam(42);
  return { scene, camera: c, update(t) {
    a.setPose(ARCH); a.setMouth(.1); a.look(0, -.2); a.tilt.rotation.set(1.0, -.5 + t * .15, .1 * Math.sin(t * 2)); ru.update(t, 17, .4); cl.forEach((o, i) => { o.position.y = ((i * 14 + t * 14) % 30) - 15; });
    const s = shake(t * 3, 3, 4); place(c, [s[0], -.1 + s[1], 4 - t * .15], [0, .1, 0]);
    return { hud: { label: 'JUMPED FROM', value: '18,000 FT', bar: 1, color: YEL }, labels: [{ text: 'NO PARACHUTE', x: 360, y: 790, k: pop(t, 1.75), size: 70, color: RED, rot: -4 }] };
  } };
}
function pines({ makeStage }) {
  const scene = night(makeStage, { sun: 2.1, shadowSize: 5 }), a = airman(); scene.add(a.tilt); const c = cam(46), r = rng(31);
  scene.add(mesh(new THREE.SphereGeometry(40, 60, 30), mat(0xdce9fb, { roughness: 1 }), [0, -40.1, 0])); for (let i = 0; i < 16; i++) { const p = pine(8 + r() * 4, i, { snow: 1, color: 0x24583c }); p.position.set((i % 8 - 3.5) * 2.5 + r(), -.4, -3.5 - Math.floor(i / 8) * 3 - r() * 2); scene.add(p); }
  scene.add(mesh(new THREE.CylinderGeometry(.2, .4, 20, 14), mat(0x563823), [-1.5, 8, -.7])); const TI = 2.0, drift = mesh(new THREE.SphereGeometry(1.6, 40, 20), mat(0xf4f9ff, { roughness: 1 }), [.2, -.25, 0], [0, 0, 0], [1.4, .42, 1.1]); scene.add(drift);
  const H = [[.3, 7], [.85, 5.2], [1.4, 3.4]], br = H.map(([t0, y], i) => { const L = new THREE.Group(); L.add(branch(2.6, i + 5, true, 0x2a6644)); L.position.set(-1.45, y - .7, -.35); scene.add(L); const b = burst(34, i % 2 ? 0xf4f9ff : 0x2a6644, { speed: 3, up: 1.1, size: .06, seed: 40 + i }); b.position.set(.1, y - .5, 0); scene.add(b); return { t0, L, b }; });
  const puff = burst(130, 0xffffff, { speed: 5, up: 1.05, size: .11, seed: 77 }); puff.position.set(.15, .3, 0); scene.add(puff);
  return { scene, camera: c, update(t) {
    const y = kf(t, [[0, 9.4], [.3, 7], [.85, 5.2], [1.4, 3.4], [TI, .42], [9, .42]], x => x), q = t - TI, n = H.filter(h => t >= h[0]).length, k = q > 0 ? q : n ? t - H[n - 1][0] : 9, j = Math.exp(-k * 6);
    flail(a, Math.min(t, TI), .8, 8); a.setMouth(.7); a.look(0, .4, .8); a.tilt.position.set(.15, y, 0); a.tilt.rotation.set(-1.1 + .3 * Math.sin(n * 2), -.3, .5 * Math.sin(n * 1.9)); a.tilt.visible = q < .05;
    br.forEach(({ t0, L, b }) => { const e = t - t0; L.rotation.z = e > 0 ? -1.4 * easeOut(e / .5) : 0; b.update(e); }); puff.update(q, -.1);
    const s = shake(t * 9, 1 + (q > 0 ? 12 : 7) * j, 3), cy = Math.max(y, 1.1); place(c, [.7 + s[0], cy + .5 + s[1], 4.8], [.1, cy - .1, 0]); return { flash: q > 0 ? .4 * Math.exp(-q * 12) : 0 };
  } };
}
function leg({ makeStage }) {
  const scene = night(makeStage, { sun: 2.3, shadowSize: 3 }), a = airman(); scene.add(a.tilt); const c = cam(36), r = rng(31); scene.add(mesh(new THREE.SphereGeometry(40, 60, 30), mat(0xdce9fb, { roughness: 1 }), [0, -40.1, 0]), mesh(new THREE.TorusGeometry(.95, .3, 16, 40), mat(0xf4f9ff, { roughness: 1 }), [0, .02, .1], [Math.PI / 2, 0, 0], [1, 1.1, .8]));
  for (let i = 0; i < 9; i++) { const p = pine(5 + r() * 3, i, { snow: 1, color: 0x24583c }); p.position.set((i - 4) * 1.9, -.4, -5 - r() * 3); scene.add(p); }
  const bang = mesh(new THREE.TorusGeometry(.085, .022, 10, 24), mat(0xff4030, { emissive: 0xff2010, emissiveIntensity: .7 }), [0, .03, 0], [Math.PI / 2, 0, 0], [1, 1, 1], false); a.j.lAn.add(bang);
  return { scene, camera: c, update(t) {
    const k = smooth(range(t, .9, 1.35)); a.setPose({ spine: [.15 + .1 * k, 0, 0], neck: [.05, .2 * Math.sin(t * 2), 0], head: [.12 * k, 0, 0], lHip: [-1.5, 0, .22], rHip: [-1.5, 0, -.3], lKn: [.15, 0, 0], rKn: [.7, 0, 0], lSh: [-.55, 0, .3], rSh: [-.55, 0, -.3], lEl: [-.5, 0, 0], rEl: [-.5, 0, 0] });
    a.tilt.position.set(0, .22, -.15); a.tilt.rotation.set(0, .45, 0); a.look(k > .5 ? .6 : 0, k > .5 ? -.8 : .2, 1.15); a.setMouth(k > .5 ? .05 : .3); bang.scale.setScalar(k * (1 + .18 * Math.sin(t * 10)) + .001);
    const s = shake(t, 1.5); place(c, [.15 + s[0], 1.15 + s[1], 3.7 - t * .2], [.12, .5, 0]); return {};
  } };
}
// 15  back to the start
function ask({ makeStage }) {
  const p = pick({ makeStage }), a = p.update; return { ...p, update(t) { const r = a.call(p, t * .8, 0); return { labels: [{ text: 'LAKE', x: 165, y: 600, size: 74, color: BLU, rot: -5, k: pop(t, .45) }, { text: 'FOREST', x: 540, y: 600, size: 66, color: GRN, rot: 5, k: pop(t, .6) }], hud: alt(10000 - t * 176, 1) }; } };
}
const list = [[0, out], [1.5, down], [2.86, face], [4.6, pick], [7.66, fast(0)], [11.88, fast(1)], [15.0, forces], [18.2, flat], [22.18, lake], [24.54, limit], [32.2, trees], [37.68, bomber], [41.75, nightFall], [44.72, pines], [47.8, leg], [50.1, ask]];
export const SHOTS = list.map(([start, build], i) => ({ start, end: list[i + 1]?.[0] ?? 999, build }));
