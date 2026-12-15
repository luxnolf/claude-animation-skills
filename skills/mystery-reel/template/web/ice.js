// ---------- Antarctica / mystery-sphere props ----------
const ICE_INK = '#15202b';

function iceSky(ctx, t, aurora = 0, stars = 0) {
  drawSky(ctx, '#0e2340', '#5f8fae', -500, 1200);
  if (stars > 0) {
    const R = rng(81);
    ctx.save(); ctx.globalAlpha = stars;
    for (let i = 0; i < 70; i++) { const x = R() * 3000 - 1000, y = -400 + R() * 900; circle(ctx, x, y, 1.5 + R() * 2); ctx.fillStyle = '#eaf4ff'; ctx.fill(); }
    ctx.restore();
  }
  if (aurora > 0) {
    ctx.save(); ctx.globalAlpha = aurora; ctx.globalCompositeOperation = 'lighter';
    const bands = [['#35e0a0', -350, 420], ['#7a5bdc', -150, 380], ['#39c4dc', 50, 460]];
    bands.forEach(([col, y0, h], i) => {
      ctx.beginPath(); ctx.moveTo(-300, y0);
      for (let x = -300; x <= 1400; x += 60) ctx.lineTo(x, y0 + Math.sin(x * .006 + t * .5 + i * 2) * 70 + Math.sin(x * .002 - t * .3) * 40);
      for (let x = 1400; x >= -300; x -= 60) ctx.lineTo(x, y0 + h + Math.sin(x * .005 + t * .4 + i) * 60);
      ctx.closePath();
      const g = ctx.createLinearGradient(0, y0 - 50, 0, y0 + h + 50); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(.5, col + 'aa'); g.addColorStop(1, 'rgba(0,0,0,0)');
      ctx.fillStyle = g; ctx.fill();
    });
    ctx.restore();
  }
}
function iceGround(ctx, horizon, t, tint = '#dff1fb') {
  const g = ctx.createLinearGradient(0, horizon, 0, horizon + 1400);
  g.addColorStop(0, tint); g.addColorStop(.4, mix(tint, '#9fc3dd', .55)); g.addColorStop(1, mix(tint, '#5f85a8', .65));
  ctx.fillStyle = g; ctx.fillRect(-2000, horizon, 5080, 1500);
  const R = rng(23); ctx.strokeStyle = 'rgba(120,160,190,.4)'; ctx.lineCap = 'round';
  for (let i = 0; i < 26; i++) {
    const d = R(); const y = horizon + 20 + d * d * 1300; const sc = .4 + d * 2.2;
    const x = ((R() * 2600) % 2600) - 800;
    ctx.lineWidth = 2 + sc * 2.5; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + 50 * sc, y - 4 * sc, x + 110 * sc, y + 3 * sc); ctx.stroke();
  }
  ctx.fillStyle = 'rgba(255,255,255,.4)'; ctx.fillRect(-2000, horizon - 2, 5080, 5);
}
function windStreak(ctx, t, seed, band = [-400, 1600]) {
  const R = rng(seed); ctx.save(); ctx.strokeStyle = 'rgba(255,255,255,.55)'; ctx.lineCap = 'round';
  for (let i = 0; i < 16; i++) {
    const y = band[0] + R() * (band[1] - band[0]); const sp = 400 + R() * 500;
    const x = ((R() * 2600 + t * sp) % 2900) - 900;
    ctx.lineWidth = 1.5 + R() * 2; ctx.globalAlpha = .25 + R() * .3;
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + 60 + R() * 50, y + 6); ctx.stroke();
  }
  ctx.restore();
}
function drawRig(ctx, x, y, s, t = 0) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  // legs
  for (const lx of [-90, 90]) { line(ctx, lx, 0, lx * .35, -620, 10, '#9aa6ad'); }
  for (let i = 1; i <= 7; i++) { const yy = -i * 85; line(ctx, -90 + (90 - 90 * .35) * i / 7.4, yy, 90 - (90 - 90 * .35) * i / 7.4, yy, 6, '#8993a0'); }
  for (let i = 0; i < 7; i++) { const y0 = -i * 85, y1 = -(i + 1) * 85; const x0 = -90 + (90 - 90 * .35) * i / 7.4, x1 = 90 - (90 - 90 * .35) * i / 7.4; const x0b = -90 + (90 - 90 * .35) * (i + 1) / 7.4, x1b = 90 - (90 - 90 * .35) * (i + 1) / 7.4; line(ctx, x0, y0, x1b, y1, 5, '#7b8692'); line(ctx, x1, y0, x0b, y1, 5, '#7b8692'); }
  // crown + winch
  rrect(ctx, -46, -680, 92, 60, 8); fillStroke(ctx, '#5a6a78', 6);
  line(ctx, 0, -650, 0, 140, 10, '#3a444e');
  rrect(ctx, -16, 120, 32, 60, 6); fillStroke(ctx, '#2a3038', 5);
  // warning light
  ctx.save(); ctx.translate(0, -690); const bl = .6 + Math.sin(t * 6) * .4;
  circle(ctx, 0, 0, 14); ctx.fillStyle = `rgba(255,70,60,${.6 + bl * .4})`; ctx.fill(); ctx.restore();
  // platform
  rrect(ctx, -140, 110, 280, 34, 8); fillStroke(ctx, '#56626d', 6);
  ctx.restore();
}
function drawBorehole(ctx, cx, cy, rx, ry, glow = 0) {
  ellipse(ctx, cx, cy, rx * 1.12, ry * 1.12); ctx.fillStyle = '#c7deec'; ctx.fill();
  ellipse(ctx, cx, cy, rx, ry); const g = ctx.createRadialGradient(cx, cy, 2, cx, cy, rx);
  g.addColorStop(0, mix('#0a1118', '#ffcf7a', glow * .6)); g.addColorStop(1, '#1c2d3a'); ctx.fillStyle = g; ctx.fill();
  if (glow > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ellipse(ctx, cx, cy, rx * .5, ry * .5); const gg = ctx.createRadialGradient(cx, cy, 0, cx, cy, rx * .7); gg.addColorStop(0, `rgba(255,200,110,${.6 * glow})`); gg.addColorStop(1, 'rgba(255,200,110,0)'); ctx.fillStyle = gg; ctx.fill(); ctx.restore(); }
  ellipse(ctx, cx, cy, rx, ry); ctx.lineWidth = 6; ctx.strokeStyle = ICE_INK; ctx.stroke();
}
function drawHood(ctx, hx, hy, hr, col = '#d6632a') {
  ctx.save();
  ellipse(ctx, hx, hy + hr * .08, hr * 1.42, hr * 1.3); ctx.fillStyle = col; ctx.fill();
  ctx.save(); ellipse(ctx, hx, hy + hr * .08, hr * 1.42, hr * 1.3); ctx.clip();
  ctx.fillStyle = 'rgba(0,0,0,.18)'; ctx.fillRect(hx, hy - hr * 1.5, hr * 1.6, hr * 3);
  ctx.restore();
  ellipse(ctx, hx, hy + hr * .08, hr * 1.42, hr * 1.3); ctx.lineWidth = 7; ctx.strokeStyle = ICE_INK; ctx.stroke();
  // fur trim
  const R = rng(14); ctx.fillStyle = '#f6f2ea';
  for (let a = -2.5; a < -.4; a += .14) { const fx = hx + Math.cos(a) * hr * 1.4, fy = hy + hr * .08 + Math.sin(a) * hr * 1.28; circle(ctx, fx, fy, hr * (.17 + R() * .05)); ctx.fill(); }
  ctx.restore();
}
function breathPuff(ctx, x, y, t, seed, a = 1) { if (Math.sin(t * 2 + seed) > .55) puff(ctx, x, y - 40 * Math.max(0, Math.sin(t * 2 + seed) - .55) * 4, 26, t, '#eef6fb', seed, a * clamp((Math.sin(t * 2 + seed) - .55) * 5)); }

// ---------- the sphere ----------
function drawSphere(ctx, x, y, r, t, glow = 0) {
  ctx.save(); ctx.translate(x, y);
  const g = ctx.createRadialGradient(-r * .35, -r * .4, r * .1, 0, 0, r * 1.15);
  g.addColorStop(0, mix('#eef3f6', '#fff3c8', glow * .7)); g.addColorStop(.45, mix('#9fb0bb', '#f5c45a', glow * .5)); g.addColorStop(.8, mix('#5c6b76', '#c98a2c', glow * .4)); g.addColorStop(1, '#394650');
  circle(ctx, 0, 0, r); ctx.fillStyle = g; ctx.fill();
  if (glow > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; circle(ctx, 0, 0, r * .55); const gg = ctx.createRadialGradient(0, 0, 0, 0, 0, r * .75); gg.addColorStop(0, `rgba(255,225,140,${.85 * glow})`); gg.addColorStop(1, 'rgba(255,225,140,0)'); ctx.fillStyle = gg; ctx.fill(); ctx.restore(); }
  // seam lines (great circles)
  ctx.save(); circle(ctx, 0, 0, r); ctx.clip(); ctx.lineWidth = Math.max(2, r * .012); ctx.strokeStyle = mix('#2c343a', '#a86a1e', glow * .4);
  for (let i = 0; i < 3; i++) { ctx.save(); ctx.scale(1, .28 + i * .36); circle(ctx, 0, 0, r); ctx.stroke(); ctx.restore(); }
  circle(ctx, 0, 0, r * .999); ctx.save(); ctx.rotate(Math.PI / 2); ctx.scale(1, .05); ctx.stroke(); ctx.restore();
  ctx.restore();
  circle(ctx, 0, 0, r); ctx.lineWidth = Math.max(3, r * .018); ctx.strokeStyle = ICE_INK; ctx.stroke();
  // specular
  ellipse(ctx, -r * .32, -r * .38, r * .16, r * .1, -.5); ctx.fillStyle = 'rgba(255,255,255,.75)'; ctx.fill();
  ctx.restore();
}
function signalRings(ctx, cx, cy, t, phase, n = 4, maxR = 520, col = '#ffce63') {
  for (let i = 0; i < n; i++) {
    const k = ((phase - i / n) % 1 + 1) % 1; if (k > .96) continue;
    const rr = k * maxR; const a = (1 - k) * .55;
    ctx.save(); ctx.globalAlpha = a; circle(ctx, cx, cy, rr); ctx.lineWidth = 6 + k * 10; ctx.strokeStyle = col; ctx.stroke(); ctx.restore();
  }
}

// ---------- ice cavern ----------
function caveWalls(ctx, back = 300, bottom = 1980, tint = 0) {
  const skyCol = mix('#13202c', '#000', tint);
  ctx.fillStyle = skyCol; ctx.fillRect(-500, -600, 2200, bottom + 700);
  const g = ctx.createRadialGradient(540, 1100, 80, 540, 1100, 1400); g.addColorStop(0, 'rgba(80,140,180,.22)'); g.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = g; ctx.fillRect(-500, -600, 2200, bottom + 700);
  // ceiling icicles
  const R = rng(55); ctx.fillStyle = mix('#8fc4de', '#15222c', tint * .6);
  for (let i = 0; i < 10; i++) { const x = -200 + i * 150 + R() * 40, h = 90 + R() * 160; path(ctx, [[x - 30, back], [x + 30, back], [x, back + h]]); ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = ICE_INK; ctx.stroke(); }
  // floor ridge
  ctx.fillStyle = mix('#cfe7f3', '#1a2a36', tint * .5);
  path(ctx, [[-500, bottom + 120], [1700, bottom + 120], [1700, bottom - 60], ...Array.from({ length: 9 }, (_, i) => [1400 - i * 210 + R() * 30, bottom - 100 - R() * 60]), [-500, bottom - 40]]);
  ctx.fill(); ctx.lineWidth = 5; ctx.strokeStyle = ICE_INK; ctx.stroke();
}
function headlampBeam(ctx, x, y, ang, len, spread, a) {
  if (a <= 0) return; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.translate(x, y); ctx.rotate(ang);
  const g = ctx.createLinearGradient(0, 0, len, 0); g.addColorStop(0, `rgba(230,245,255,${.5 * a})`); g.addColorStop(1, 'rgba(230,245,255,0)');
  path(ctx, [[0, -14], [0, 14], [len, len * spread], [len, -len * spread]]); ctx.fillStyle = g; ctx.fill();
  ctx.restore();
}

// ---------- globe cutaway ----------
function drawGlobe(ctx, cx, cy, r, t, cut = 0, markPole = 0) {
  ctx.save(); ctx.translate(cx, cy);
  circle(ctx, 0, 0, r); fillStroke(ctx, '#2f6fb0', Math.max(3, r * .02));
  ctx.save(); circle(ctx, 0, 0, r); ctx.clip();
  const R = rng(31);
  for (let i = 0; i < 6; i++) { const bx = -r + R() * 2 * r, by = -r * .7 + R() * r * 1.4, br = r * (.16 + R() * .16); ctx.beginPath(); for (let k = 0; k < 5; k++) { const a = k / 5 * TAU; ctx.lineTo(bx + Math.cos(a + t * .02) * br * (bx > 0 ? 1 : 1), by + Math.sin(a) * br * .7); } ctx.closePath(); ctx.fillStyle = '#3c9a5a'; ctx.fill(); }
  ctx.fillStyle = 'rgba(255,255,255,.18)'; ellipse(ctx, -r * .35, -r * .4, r * .32, r * .2, -.4); ctx.fill();
  ctx.restore();
  if (cut > 0) {
    ctx.save();
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, r * 1.001, -Math.PI / 2 - .55 * cut, -Math.PI / 2 + .55 * cut); ctx.closePath(); ctx.clip();
    const layers = [[1, '#caa06a'], [.72, '#b5752f'], [.42, '#e0c24a'], [.16, '#f7e58c']];
    layers.forEach(([k, col]) => { circle(ctx, 0, 0, r * k); ctx.fillStyle = col; ctx.fill(); });
    ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(0,0,0,.3)'; layers.forEach(([k]) => { circle(ctx, 0, 0, r * k); ctx.stroke(); });
    ctx.restore();
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(-Math.PI / 2 - .55 * cut) * r, Math.sin(-Math.PI / 2 - .55 * cut) * r); ctx.lineWidth = 5; ctx.strokeStyle = ICE_INK; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(-Math.PI / 2 + .55 * cut) * r, Math.sin(-Math.PI / 2 + .55 * cut) * r); ctx.stroke();
  }
  circle(ctx, 0, 0, r); ctx.lineWidth = Math.max(3, r * .02); ctx.strokeStyle = ICE_INK; ctx.stroke();
  // axis
  ctx.setLineDash([8, 10]); line(ctx, 0, -r * 1.25, 0, r * 1.25, 4, 'rgba(255,255,255,.55)'); ctx.setLineDash([]);
  if (markPole > 0) {
    ctx.save(); ctx.translate(0, r * .97); ctx.scale(markPole, markPole);
    circle(ctx, 0, 0, 16); ctx.fillStyle = '#ffce63'; ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = ICE_INK; ctx.stroke();
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g2 = ctx.createRadialGradient(0, 0, 2, 0, 0, 70); g2.addColorStop(0, 'rgba(255,220,130,.8)'); g2.addColorStop(1, 'rgba(255,220,130,0)'); ctx.fillStyle = g2; ctx.fillRect(-70, -70, 140, 140); ctx.restore();
    ctx.restore();
  }
  ctx.restore();
}

// ---------- control room ----------
function controlRoomBG(ctx, tint = 0) {
  ctx.fillStyle = mix('#1c2733', '#05070a', tint); ctx.fillRect(-500, -700, 2200, 2800);
  ctx.fillStyle = mix('#131b24', '#05070a', tint); ctx.fillRect(-500, 1150, 2200, 1200);
  ctx.strokeStyle = mix('#2c3a48', '#000', tint); ctx.lineWidth = 3;
  for (let i = 0; i < 24; i++) { const bx = -1200 + i * 170; line(ctx, 540 + (bx - 540) * .3, 1150, bx, 2500, 3, mix('#20303c', '#000', tint)); }
}
function drawMonitor(ctx, x, y, w, h, draw) {
  rrect(ctx, x - w / 2 - 12, y - h / 2 - 12, w + 24, h + 40, 10); fillStroke(ctx, '#232c35', 6);
  rrect(ctx, x - w / 2, y - h / 2, w, h, 4); ctx.fillStyle = '#081018'; ctx.fill();
  ctx.save(); rrect(ctx, x - w / 2, y - h / 2, w, h, 4); ctx.clip(); if (draw) draw(ctx, x, y, w, h); ctx.restore();
  rrect(ctx, x - w / 2, y - h / 2, w, h, 4); ctx.lineWidth = 4; ctx.strokeStyle = ICE_INK; ctx.stroke();
}
function waveform(ctx, x, y, w, h, t, amp = 1, col = '#44e0c6') {
  ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = 4; ctx.beginPath();
  for (let i = 0; i <= 40; i++) { const px = x - w / 2 + (i / 40) * w; const py = y + Math.sin(i * .9 + t * 9) * h * .22 * amp * Math.sin(i / 40 * Math.PI); i ? ctx.lineTo(px, py) : ctx.moveTo(px, py); }
  ctx.stroke(); ctx.restore();
}
function drawDesk(ctx, back, h = 180) {
  rrect(ctx, -500, back, 2200, h, 0); fillStroke(ctx, '#39434d', 6);
  ctx.fillStyle = 'rgba(0,0,0,.25)'; ctx.fillRect(-500, back, 2200, 20);
  const R = rng(9); for (let i = 0; i < 14; i++) { const x = -460 + i * 160; circle(ctx, x, back + 60, 10); ctx.fillStyle = R() > .5 ? '#5fe08a' : '#e05a4a'; ctx.fill(); }
}
function bigRedButton(ctx, x, y, s, pressed = 0) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  circle(ctx, 0, 0, 90); fillStroke(ctx, '#3a3f46', 8);
  circle(ctx, 0, lerp(-14, 0, pressed), 62); const g = ctx.createRadialGradient(-20, -20 + lerp(-14, 0, pressed), 6, 0, lerp(-14, 0, pressed), 70);
  g.addColorStop(0, mix('#ff6a56', '#ffdca0', pressed)); g.addColorStop(1, mix('#c02a1e', '#e08a2a', pressed)); fillStroke(ctx, g, 6);
  ctx.restore();
}
function alarmBeacon(ctx, x, y, t, s = 1) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rrect(ctx, -16, 0, 32, 60, 4); fillStroke(ctx, '#4a4f56', 4);
  const on = Math.sin(t * 9) > 0;
  ellipse(ctx, 0, -20, 36, 44); fillStroke(ctx, on ? '#ff5a46' : '#7a2a22', 5);
  if (on) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(0, -20, 4, 0, -20, 260); g.addColorStop(0, 'rgba(255,70,50,.55)'); g.addColorStop(1, 'rgba(255,70,50,0)'); ctx.fillStyle = g; ctx.fillRect(-260, -280, 520, 520); ctx.restore(); }
  ctx.restore();
}

// ---------- holographic map ----------
const CONTINENTS = [
  [[-260, -140], [-140, -210], [20, -190], [60, -80], [-20, 30], [-160, 60], [-260, -20]],
  [[-180, 60], [-60, 40], [20, 160], [-40, 300], [-150, 260]],
  [[120, -220], [320, -230], [380, -100], [300, -10], [140, -40]],
  [[200, 10], [360, 30], [340, 180], [180, 160]],
  [[420, -160], [540, -140], [520, -40], [400, -50]],
];
const CITY_MARKERS = [[-180, -140, 'NYC'], [280, -170, 'LON'], [420, -90, 'TOKYO'], [-60, 220, 'RIO'], [120, 40, 'SYDNEY'], [-200, 10, 'CHI']];
function worldMapHolo(ctx, cx, cy, s, t, flood = 0, revealIdx = -1, dead = []) {
  ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s);
  ellipse(ctx, 0, 0, 480, 300); ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(120,220,255,.55)'; ctx.stroke();
  ctx.save(); ellipse(ctx, 0, 0, 480, 300); ctx.clip();
  ctx.fillStyle = 'rgba(30,60,90,.35)'; ctx.fillRect(-500, -320, 1000, 640);
  ctx.strokeStyle = 'rgba(120,220,255,.35)'; ctx.lineWidth = 2;
  CONTINENTS.forEach(poly => { path(ctx, poly); ctx.stroke(); ctx.fillStyle = 'rgba(90,220,170,.22)'; ctx.fill(); });
  for (let i = -4; i <= 4; i++) { ctx.beginPath(); ctx.ellipse(0, 0, Math.abs(i) * 50 + 20, 300, 0, 0, TAU); ctx.strokeStyle = 'rgba(120,220,255,.12)'; ctx.stroke(); }
  if (flood > 0) {
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    ctx.fillStyle = `rgba(60,170,255,${.45 * flood})`;
    ctx.fillRect(-500, 320 - flood * 650, 1000, flood * 650);
    ctx.restore();
  }
  ctx.restore();
  CITY_MARKERS.forEach(([mx, my], i) => {
    const alive = !dead.includes(i); const special = i === revealIdx;
    const r = special ? 13 + Math.sin(t * 5) * 3 : 7;
    if (!alive && !special) return;
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    const col = special ? '#ffe17a' : '#8fe0ff';
    const g = ctx.createRadialGradient(mx, my, 0, mx, my, r * 4); g.addColorStop(0, col); g.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = g; circle(ctx, mx, my, r * 4); ctx.fill();
    ctx.restore();
    circle(ctx, mx, my, r); ctx.fillStyle = col; ctx.fill(); ctx.lineWidth = 2; ctx.strokeStyle = ICE_INK; ctx.stroke();
  });
  ctx.restore();
}
function digitCounter(ctx, x, y, s, label, t = 0, glitch = 0) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rrect(ctx, -260, -70, 520, 140, 14); fillStroke(ctx, '#0a1218', 6);
  const jx = glitch > 0 ? (Math.sin(t * 71) + Math.sin(t * 133)) * 5 * glitch : 0;
  text(ctx, label, jx, 0, 78, '#5ff0d0', null, 0, 'Poppins', 700);
  if (glitch > 0) { ctx.save(); ctx.globalAlpha = .5 * glitch; text(ctx, label, jx + 6, -4, 78, '#ff5a8a', null, 0, 'Poppins', 700); ctx.restore(); }
  ctx.restore();
}
function citySilhouette(ctx, cx, cy, s, t, fog = 1, lit = 0) {
  ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s);
  const R = rng(66);
  const buildings = Array.from({ length: 9 }, (_, i) => ({ x: -380 + i * 95, w: 60 + R() * 30, h: 140 + R() * 420 }));
  buildings.forEach(b => { rrect(ctx, b.x, -b.h, b.w, b.h, 6); ctx.fillStyle = '#0c1620'; ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = '#0a0f16'; ctx.stroke(); });
  if (lit > 0) {
    buildings.forEach((b, bi) => { const nR = rng(bi + 200); for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) { if (nR() < lit * .5) { ctx.fillStyle = `rgba(255,224,150,${.6 + nR() * .4})`; ctx.fillRect(b.x + 10 + c * (b.w - 24) / 2, -b.h + 20 + r * 36, 10, 14); } } });
  }
  if (fog > 0) { const g = ctx.createLinearGradient(0, -280, 0, 140); g.addColorStop(0, 'rgba(190,215,230,0)'); g.addColorStop(1, `rgba(190,215,230,${.6 * fog})`); ctx.fillStyle = g; ctx.fillRect(-500, -280, 1000, 420); }
  ctx.restore();
}
