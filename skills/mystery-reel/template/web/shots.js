// ---------- characters ----------
const SCI1 = { cols: ['#d6632a', '#d6632a'], hat: 'none' };
const SCI2 = { cols: ['#2f63c9', '#f6f1e8'], hat: 'none' };
const C = (base, extra) => Object.assign({}, base, extra);
const handheld = (t, a = 4) => shake(t * .35, a, 1, 2);
function sci(ctx, o, col) { const s = o.s || 400; drawHood(ctx, o.x, o.y - .765 * s, .19 * s, col); drawStick(ctx, o); }

const SHOTS = [];

// 1 — wide: drilling rig on the ice, 2041
SHOTS.push({ start: 0, end: 3.6, tr: 'whip', draw(ctx, lt, t) {
  const hh = handheld(t, 3);
  const cam = { x: 540 + hh[0], y: 900 + hh[1], z: 1 + lt * .04, r: 0 };
  applyCam(ctx, cam, .1); iceSky(ctx, t, .22, .3);
  applyCam(ctx, cam, .35); windStreak(ctx, t, 5, [-200, 500]);
  applyCam(ctx, cam, .55); iceGround(ctx, 760, t);
  applyCam(ctx, cam, 1);
  drawRig(ctx, 760, 1360, 1.05, t);
  drawBorehole(ctx, 760, 1480, 170, 60, 0);
  sci(ctx, C(SCI1, { x: 300, y: 1560, s: 460, face: { eyes: 'normal', mouth: 'flat', look: [.3, 0] } }), '#d6632a');
  sci(ctx, C(SCI2, { x: 460, y: 1600, s: 500, face: { eyes: 'normal', mouth: 'smile', look: [.2, 0] } }), '#2f63c9');
  breathPuff(ctx, 300 + 60, 1560 - 460 * .85, t, 1, .8);
  breathPuff(ctx, 460 + 70, 1600 - 500 * .85, t, 2, .8);
} });

// 2 — the discovery that changed everything
SHOTS.push({ start: 3.6, end: 7.6, tr: 'cut', draw(ctx, lt, t) {
  const hh = handheld(t, 3);
  const cam = { x: 620 + hh[0], y: 1180 + hh[1], z: kf(lt, [[0, 1.15], [4, 1.4]]), r: 0 };
  applyCam(ctx, cam, .1); iceSky(ctx, t, .18, .25);
  applyCam(ctx, cam, .55); iceGround(ctx, 760, t);
  applyCam(ctx, cam, 1);
  const glow = kf(lt, [[1.5, 0], [3.9, .45]]);
  drawBorehole(ctx, 700, 1500, 180, 65, glow);
  drawRig(ctx, 1000, 1300, .9, t);
  sci(ctx, C(SCI1, { x: 380, y: 1560, s: 480, face: { eyes: 'wide', mouth: lt > 2.2 ? 'o' : 'flat', browUp: lt > 2.2 ? 1 : 0, look: [.4, .1] } }), '#d6632a');
  ctx.save(); ctx.translate(560, 1430); ctx.rotate(-.1);
  drawMonitor(ctx, 0, 0, 220, 150, (c, x, y, w, h) => waveform(c, x, y, w, h, t, 1 + glow * 2, '#5ff0d0'));
  ctx.restore();
} });

// 3 — two miles down: the sphere
SHOTS.push({ start: 7.6, end: 12.32, tr: 'whip', draw(ctx, lt, t) {
  const hh = handheld(t, 3);
  const cam = { x: 540 + hh[0], y: 1000 + hh[1], z: kf(lt, [[0, 1.3], [4.7, 1.0]]), r: 0 };
  applyCam(ctx, cam, 1);
  caveWalls(ctx, 260, 1900, 0);
  const sweep = Math.sin(t * 1.3) * .5;
  headlampBeam(ctx, 300, 1500, -.3 + sweep, 700, .34, .8);
  headlampBeam(ctx, 820, 1560, -2.6 - sweep * .5, 650, .3, .7);
  const reveal = kf(lt, [[1.2, 0], [3.2, 1]]);
  drawSphere(ctx, 540, 1250, 60 + reveal * 230, t, 0);
  sci(ctx, C(SCI1, { x: 200, y: 1700, s: 320, face: { eyes: 'wide', mouth: 'o', look: [.5, -.1] } }), '#d6632a');
  sci(ctx, C(SCI2, { x: 920, y: 1720, s: 340, flip: -1, face: { eyes: 'wide', mouth: 'teeth', browUp: 1, look: [-.5, -.1] } }), '#2f63c9');
  if (reveal > .4) { const sa = clamp((lt - 2.6) * 2); sparkle(ctx, 540 - 60, 1250 - 260, 60 * sa, sa); }
} });

// 4 — not random: exactly at the South Pole
SHOTS.push({ start: 12.32, end: 16.56, tr: 'cut', draw(ctx, lt, t) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#07101a'; ctx.fillRect(0, 0, W, H);
  const hh = handheld(t, 2);
  const cam = { x: 540 + hh[0], y: 960 + hh[1], z: kf(lt, [[0, 1.1], [4.2, 1.0]]), r: Math.sin(t * .4) * .02 };
  applyCam(ctx, cam, 1);
  drawGlobe(ctx, 540, 850, 360, t, kf(lt, [[.3, 0], [1.6, 1]]), kf(lt, [[2.0, 0], [2.6, 1, backOut]]));
  const labelA = kf(lt, [[2.6, 0], [3.0, 1]]);
  if (labelA > 0) { ctx.save(); ctx.globalAlpha = labelA; text(ctx, 'EXACTLY AT THE POLE', 540, 1470, 58, '#ffe17a', ICE_INK, 10, 'Poppins', 700); ctx.restore(); }
} });

// 5 — power connected: the sphere activates
SHOTS.push({ start: 16.56, end: 20.4, tr: 'whip', draw(ctx, lt, t) {
  const hh = handheld(t, 3);
  const cam = { x: 540 + hh[0], y: 1080 + hh[1], z: kf(lt, [[0, 1.0], [3.84, 1.15]]), r: 0 };
  applyCam(ctx, cam, 1);
  caveWalls(ctx, 260, 1900, 0);
  const glow = kf(lt, [[2.3, 0], [3.0, 1, backOut]]);
  if (glow > .25) signalRings(ctx, 540, 1200, t, (t * .6) % 1, 3, 420, '#ffce63');
  drawSphere(ctx, 540, 1200, 260, t, glow);
  const plugPt = [722, 1372], handPt = [780, 1620];
  sci(ctx, C(SCI1, { x: 800, y: 1740, s: 370, arms: { L: [.4, -.2], R: { ik: [(handPt[0] - 800) / 370, (handPt[1] - 1740) / 370], bend: -1 } }, face: { eyes: lt > 2.3 ? 'wide' : 'normal', mouth: lt > 2.3 ? 'o' : 'flat', browUp: lt > 2.3 ? 1 : 0, look: [-.4, -.2] } }), '#d6632a');
  ctx.save(); ctx.strokeStyle = '#e8c04a'; ctx.lineWidth = 9; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(handPt[0], handPt[1]); ctx.quadraticCurveTo(820, 1480, plugPt[0], plugPt[1]); ctx.stroke(); ctx.restore();
  circle(ctx, plugPt[0], plugPt[1], 22); fillStroke(ctx, glow > .2 ? '#ffe17a' : '#3a4350', 6);
  if (glow > .5) { const fa = clamp((lt - 2.95) * 6) * clamp((3.3 - lt) * 6); ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(255,235,190,${fa * .4})`; ctx.fillRect(0, 0, W, H); ctx.restore(); }
} });

// 6 — terrifying: reaction close-up
SHOTS.push({ start: 20.4, end: 22.4, tr: 'cut', draw(ctx, lt, t) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#060b12'; ctx.fillRect(0, 0, W, H);
  const hh = handheld(t, 4);
  const cam = { x: 540 + hh[0], y: 960 + hh[1], z: 1.4 + lt * .05, r: 0 };
  applyCam(ctx, cam, 1);
  const g = ctx.createRadialGradient(540, 1700, 80, 540, 1700, 1400); g.addColorStop(0, 'rgba(255,200,110,.35)'); g.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
  sci(ctx, C(SCI1, { x: 540, y: 1550, s: 900, face: { eyes: 'wide', mouth: 'o', browUp: 1, look: [0, .2] } }), '#d6632a');
} });

// 7 — transmitting a signal
SHOTS.push({ start: 22.4, end: 24.16, tr: 'whip', draw(ctx, lt, t) {
  const hh = handheld(t, 3);
  const cam = { x: 540 + hh[0], y: 1100 + hh[1], z: kf(lt, [[0, 1.2], [1.76, 1.35]]), r: 0 };
  applyCam(ctx, cam, 1);
  caveWalls(ctx, 260, 1900, .1);
  drawSphere(ctx, 540, 1250, 260, t, 1);
  signalRings(ctx, 540, 1250, t, (t * .7) % 1, 4, 560, '#ffce63');
} });

// 8 — decoded: a map of Earth
SHOTS.push({ start: 24.16, end: 28.4, tr: 'cut', draw(ctx, lt, t) {
  const hh = handheld(t, 3);
  const cam = { x: 540 + hh[0], y: 1000 + hh[1], z: kf(lt, [[0, 1.1], [4.24, 1.0]]), r: 0 };
  applyCam(ctx, cam, 1);
  controlRoomBG(ctx, 0);
  drawDesk(ctx, 1550, 200);
  const formed = kf(lt, [[2.0, 0], [3.6, 1]]);
  drawMonitor(ctx, 540, 1000, 760, 760, (c, x, y, w, h) => {
    if (formed < 1) waveform(c, x, y, w, h, t, 2, '#ff5a8a');
    if (formed > 0) { c.save(); c.globalAlpha = formed; worldMapHolo(c, x, y, 1.0, t, 0); c.restore(); }
  });
  sci(ctx, C(SCI2, { x: 220, y: 1600, s: 480, face: { eyes: 'wide', mouth: 'o', browUp: 1, look: [.6, -.2] } }), '#2f63c9');
  sci(ctx, C(SCI1, { x: 900, y: 1600, s: 480, flip: -1, face: { eyes: 'wide', mouth: 'teeth', browUp: 1, look: [-.6, -.2] } }), '#d6632a');
} });

// 9 — not modern Earth: 12,000 years in the future
SHOTS.push({ start: 28.4, end: 31.84, tr: 'whip', draw(ctx, lt, t) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#020507'; ctx.fillRect(0, 0, W, H);
  const hh = handheld(t, 3);
  const cam = { x: 540 + hh[0], y: 960 + hh[1], z: kf(lt, [[0, 1.0], [3.44, 1.5]]), r: 0 };
  applyCam(ctx, cam, 1);
  worldMapHolo(ctx, 540, 900, 1.3, t, 0);
  const future = lt > 1.2;
  const glitch = future ? clamp(Math.sin(t * 20)) : 0;
  digitCounter(ctx, 540, 1480, kf(lt, [[1.2, 1], [2.0, 1.3, backOut]]), future ? '+12,000 YRS' : 'YEAR: 2041', t, glitch * .6);
} });

// 10 — one final detail: shut it down
SHOTS.push({ start: 31.84, end: 36.32, tr: 'cut', draw(ctx, lt, t) {
  const hh = handheld(t, 5);
  const sk = shake(t * 2, 10, 2);
  const cam = { x: 540 + hh[0] + sk[0], y: 1000 + hh[1] + sk[1], z: kf(lt, [[0, 1.05], [4.48, 1.2]]), r: 0 };
  applyCam(ctx, cam, 1);
  controlRoomBG(ctx, .2);
  drawDesk(ctx, 1550, 200);
  alarmBeacon(ctx, 240, 500, t, 1.3);
  alarmBeacon(ctx, 840, 520, t + .5, 1.3);
  const press = kf(lt, [[3.0, 0], [3.3, 1, backOut]]);
  bigRedButton(ctx, 540, 1480, 1.6, press);
  sci(ctx, C(SCI1, { x: 760, y: 1600, s: 500, arms: press > 0 ? { L: [.4, -.2], R: [2.7, -.3] } : { L: [.4, -.2], R: [2.4, -.3] }, face: { eyes: 'wide', mouth: 'teeth', browAng: -.3, browUp: 1, look: [-.3, -.1] } }), '#d6632a');
  if (press > .5) { const fa = clamp((lt - 3.3) * 5) * clamp((3.7 - lt) * 5); ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(255,80,60,${fa * .35})`; ctx.fillRect(0, 0, W, H); ctx.restore(); }
} });

// 11 — every major city underwater. Except one.
SHOTS.push({ start: 36.32, end: 39.68, tr: 'whip', draw(ctx, lt, t) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#020810'; ctx.fillRect(0, 0, W, H);
  const hh = handheld(t, 3);
  const cam = { x: 540 + hh[0], y: 960 + hh[1], z: kf(lt, [[0, 1.15], [3.36, 1.0]]), r: 0 };
  applyCam(ctx, cam, 1);
  const flood = kf(lt, [[.4, 0], [2.2, 1]]);
  const dead = CITY_MARKERS.map((_, i) => i).filter(i => i !== 4 && lt > .6 + i * .3);
  worldMapHolo(ctx, 540, 900, 1.5, t, flood, 4, dead);
  if (lt > 2.4) { const a = clamp((lt - 2.4) * 2); ctx.save(); ctx.globalAlpha = a; text(ctx, 'EXCEPT ONE', 540, 1460, 72, '#ffe17a', ICE_INK, 12, 'Poppins', 700); ctx.restore(); }
} });

// 12 — a city that doesn't exist yet
SHOTS.push({ start: 39.68, end: 41.184, tr: 'cut', draw(ctx, lt, t) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#02060b'; ctx.fillRect(0, 0, W, H);
  const hh = handheld(t, 2);
  const cam = { x: 540 + hh[0], y: 1000 + hh[1], z: kf(lt, [[0, 1.0], [1.5, 1.25]]), r: 0 };
  applyCam(ctx, cam, 1);
  const fog = kf(lt, [[0, 1], [1.2, .4]]);
  const lit = kf(lt, [[.3, 0], [1.3, .6]]);
  citySilhouette(ctx, 540, 1250, 1.3, t, fog, lit);
  const g = ctx.createRadialGradient(540, 900, 60, 540, 900, 900); g.addColorStop(0, 'rgba(255,225,150,.18)'); g.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
} });
