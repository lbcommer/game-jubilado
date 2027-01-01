// Los de la valla · arte.js — carga de imágenes y dibujo. Todo está modelado en plastilina y renderizado; aquí solo se compone.
// El mundo mide 600 unidades de alto (de 0 a 600) y hay 220 más de cielo o pared por encima.
const INK = '#3a221c', PAPEL = '#fffaf0', ROJO = '#d93a28', AMAR = '#ffc52e', TEAL = '#1f8f86';
let c = null; // contexto activo

/* ---------- Imágenes ---------- */
const IMG = {}, espera_ = {};
function imagen(n) {
  return espera_[n] ||= new Promise(ok => {
    const i = new Image(); i.onload = () => (i.decode ? i.decode().catch(() => { }) : Promise.resolve()).then(() => { IMG[n] = i; ok(i); });
    i.onerror = () => { delete espera_[n]; console.warn('Falta la imagen ' + n); ok(null); }; i.src = `img/${n}.webp`;
  });
}
const NECESITA = {
  portada: ['portada', 'titulo'],
  casa: ['casa', 'casa-gorra', 'g-eusN', 'g-eusG', 'g-puri', 'g-doc', 'g-cl2', 'b2'],
  plaza: ['plaza', 'g-eusG', 'g-eusS', 'g-ferS', 'g-van', 'gancho', 'pala', 'pal_i0', 'pal_i1', 'pal_p0', 'pal_p1', 'pal_v0', 'pal_v1'],
  hogar: ['hogar', 'hogar-baston', 'hogar-cuadro', 'hogar-delante', 'g-eusG', 'g-ansS', 'g-herS', 'g-hil'],
  super: ['super', 'super-pan', 'super-silla', 'super-delante', 'g-eusG', 'g-yol', 'g-cl2'],
  ambu: ['ambu', 'ambu-t13', 'ambu-abierta', 'g-eusG', 'g-remS', 'g-remC', 'g-doc'],
  obra: ['obra', 'g-eusG', 'g-van', 'g-ferP', 'g-herP'],
  cola: ['cola', 'cola-delante', 'g-cl1', 'g-cl2', 'g-herP', 'g-remP', 'g-yol'],
  petanca: ['petanca', 'b0', 'b1', 'b2', 'g-ferP'],
  objetos: ['hule', ...['monedero', 'costurero', 'bolsas', 'baston', 'silla', 'pan', 'panmord', 'migas', 'turno13', 'croquetas', 'informe', 'aval', 'carnet'].map(o => 'o_' + o)],
  monedas: [200, 100, 50, 20, 10, 5, 2, 1].map(v => 'm' + v)
};
const carga = (...g) => Promise.all(g.flatMap(k => NECESITA[k]).map(imagen));
function suelta(menos) { // los fondos grandes no se guardan todos a la vez en memoria
  for (const k of ['casa', 'plaza', 'hogar', 'super', 'ambu', 'obra', 'cola', 'petanca', 'portada']) if (k !== menos && IMG[k]) { delete IMG[k]; delete espera_[k]; }
}

/* ---------- Trazos sencillos para rótulos y ayudas ---------- */
function pinta(p, f, w, s = INK) { if (f) { c.fillStyle = f; c.fill(p); } if (w) { c.lineWidth = w; c.strokeStyle = s; c.lineJoin = c.lineCap = 'round'; c.stroke(p); } }
const P = (d, f, w = 0, s) => pinta(new Path2D(d), f, w, s);
function B(x, y, w, h, f, r = 0, lw = 0, s) { const p = new Path2D(); p.roundRect(x, y, w, h, r); pinta(p, f, lw, s); }
function O(x, y, rx, ry, f, lw = 0, rot = 0, s) { const p = new Path2D(); p.ellipse(x, y, rx, ry, rot, 0, 7); pinta(p, f, lw, s); }
function L(pts, w = 3, s = INK) { c.beginPath(); pts.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.lineWidth = w; c.strokeStyle = s; c.lineJoin = c.lineCap = 'round'; c.stroke(); }
function T(txt, x, y, size, col = INK, { al = 'center', f = 'Bowlby One', rot = 0, borde = 0 } = {}) {
  c.save(); c.translate(x, y); c.rotate(rot); c.font = `${f === 'Bowlby One' ? '' : '800 '}${size}px "${f}", "Arial Black", sans-serif`; c.textAlign = al; c.textBaseline = 'middle';
  if (borde) { c.lineWidth = borde; c.strokeStyle = INK; c.lineJoin = 'round'; c.strokeText(txt, 0, 0); }
  c.fillStyle = col; c.fillText(txt, 0, 0); c.restore();
}
let manchon = null;
function sombra(x, y, rx, ry, a = .5) {
  if (!manchon) { manchon = document.createElement('canvas'); manchon.width = manchon.height = 128; const k = manchon.getContext('2d'), g = k.createRadialGradient(64, 64, 4, 64, 64, 64); g.addColorStop(0, 'rgba(40,18,12,1)'); g.addColorStop(.55, 'rgba(40,18,12,.55)'); g.addColorStop(1, 'rgba(40,18,12,0)'); k.fillStyle = g; k.fillRect(0, 0, 128, 128); }
  c.globalAlpha = a; c.drawImage(manchon, x - rx, y - ry, rx * 2, ry * 2); c.globalAlpha = 1;
}
function pon(n, x, y, w, h) { const i = IMG[n]; if (i) c.drawImage(i, x, y, w, h ?? w * i.height / i.width); }

/* ---------- Personajes ---------- */
const GENTE = {
  eus: { n: 'Eusebio', voz: 150 }, puri: { n: 'Puri', voz: 260 }, fer: { n: 'Fermín', voz: 110 }, her: { n: 'Herminia', voz: 290 }, hil: { n: 'Don Hilario', voz: 130 }, rem: { n: 'Remedios', voz: 230 },
  van: { n: 'Vanessa', voz: 320 }, yol: { n: 'Yoli', voz: 340 }, doc: { n: 'La doctora', voz: 300 }, ans: { n: 'Anselmo', voz: 90 }, cl1: { n: 'Clienta', voz: 280 }, cl2: { n: 'Cliente', voz: 140 }
};
function lamina(id, o) {
  if (id === 'eus') return o.sienta ? 'eusS' : o.gorra ? 'eusG' : 'eusN';
  if (id === 'fer' || id === 'her') return id + (o.sienta ? 'S' : 'P');
  if (id === 'rem') return o.sienta ? (GENTE.rem.cosido ? 'remC' : 'remS') : 'remP';
  return id === 'ans' ? 'ansS' : id;
}
const BOCA = ['t0', 't1', 't0', 't2', 't1', 't2', 't0', 't1', 't1', 't2'];
function persona(id, t, o) {
  const { x, y, dir = 1, paso = 0, habla = 0, sc = 1 } = o, n = lamina(id, o), A = LAMINAS[n], im = IMG['g-' + n]; if (!A) return;
  const s = id.charCodeAt(0) * 3 + id.charCodeAt(1), tt = Math.floor(t * 12) / 12; let k; // doce fotogramas por segundo, como en stop-motion
  if (paso) k = 'w' + (Math.floor(paso / Math.PI * 4) % 8);
  else if (habla) k = BOCA[(Math.floor(t * 7.5) + s) % BOCA.length];
  else k = (tt + s * .37) % 3.9 < .14 ? 'b' : Math.sin(tt * 2.1 + s) > .15 ? 'i1' : 'i0';
  let i = A.f[k] ?? A.f.t0 ?? A.f.i0; if (!habla && !paso && A.f[k] === undefined) i = A.f.i0;
  if (o.sombra !== 0) sombra(x + (o.sienta ? dir * 16 : 4) * sc, y + 1, 62 * sc, 15 * sc, .62);
  if (!im) return;
  const e = sc / A.p; c.save(); c.translate(x, y); c.scale(dir * e, e); c.drawImage(im, i % A.c * A.w, Math.floor(i / A.c) * A.h, A.w, A.h, -A.ox, -A.oy, A.w, A.h); c.restore();
}
function paloma(x, y, t, { dir = 1, vuela = 0, papel = 0, sc = .82 } = {}) {
  const n = vuela ? (Math.floor(t * 12) % 2 ? 'pal_v0' : 'pal_v1') : (papel ? 'pal_p' : 'pal_i') + ((Math.floor(t * 12) / 12) % 2.6 < (papel ? .5 : .35) ? 1 : 0);
  c.save(); c.translate(x, y); c.scale(dir * sc, sc); if (!vuela) sombra(0, 1, 34, 8, .5); pon(n, -85, -115, 170); c.restore();
}

/* ---------- Escenarios: lo que se mueve encima del fondo ---------- */
const DECORADO = {
  casa: { W: 1420, parches: { gorra: () => !E.f.gorra }, fx(t) {
    const [x, y, w, h] = ZONAS.casa.pantalla, k = Math.floor(t / 5) % 3; c.save(); c.beginPath(); c.roundRect(x + 4, y + 4, w - 8, h - 8, 14); c.clip();
    const g = c.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, ['#8fd3ea', '#e8a0b4', '#6fbf73'][k]); g.addColorStop(1, ['#e8f6f0', '#f8d8c0', '#4d9a50'][k]); c.fillStyle = g; c.fillRect(x, y, w, h);
    if (k === 0) { O(x + 28, y + 30, 14, 14, '#ffd24a'); persona('cl2', t, { x: x + 72, y: y + h + 34, sc: .5, habla: 1, dir: -1, sombra: 0 }); }
    else if (k === 1) { persona('doc', t, { x: x + 30, y: y + h + 66, sc: .62, habla: t % 5 > 2.4 ? 1 : 0, sombra: 0 }); persona('cl2', t, { x: x + 84, y: y + h + 66, sc: .62, dir: -1, habla: t % 5 < 2.4 ? 1 : 0, sombra: 0 }); }
    else { L([[x, y + h * .62], [x + w, y + h * .62]], 2, 'rgba(255,255,255,.8)'); L([[x + w / 2, y + h * .62], [x + w / 2, y + h]], 2, 'rgba(255,255,255,.8)'); const b = x + 14 + (t * 46) % (w - 28); pon('b2', b - 7, y + h * .55 - Math.abs(Math.sin(t * 4)) * 26, 15); }
    c.globalAlpha = .1; for (let q = y; q < y + h; q += 4) L([[x, q], [x + w, q]], 1.4, '#000'); c.globalAlpha = .16; P(`M${x},${y + h * .7} L${x + w * .7},${y} H${x} Z`, '#fff'); c.restore();
    for (let i = 0; i < 3; i++) { const q = (t * .35 + i / 3) % 1; c.globalAlpha = Math.sin(q * 3.14) * .32; O(1212 + i * 8 + Math.sin(t + i * 2) * 5, 268 - q * 70, 9 + q * 12, 9 + q * 12, '#fff'); } c.globalAlpha = 1;
  } },
  plaza: { W: 2240, fx(t) {
    const tope = ZONAS.plaza.lona[1] + 6; c.save(); c.beginPath(); c.rect(1000, -230, 600, 230 + tope); c.clip();
    const a = Math.sin(t * .25) * .5 + .5, gx = 1296 + a * 240, gy = 18 + Math.sin(t * .4) * 62; L([[gx - 3, -44], [gx - 3, gy]], 1.6, '#3a3f46'); L([[gx + 3, -44], [gx + 3, gy]], 1.6, '#3a3f46'); pon('gancho', gx - 68, gy - 4, 136);
    c.translate(1086, tope + 26); c.rotate(Math.sin(t * .7) * .22 - .1); pon('pala', -20, -124, 136); c.restore();
    const [ex, ey, ew] = ZONAS.plaza.estatua, px = ex + ew / 2 - 1, py = ey + 3;
    if (!E.f.vuela) paloma(px, py, t, { dir: -1, papel: !E.f.paloma }); else { const k = Math.min(1, (t - E.vt) / 1.6); paloma(px - k * 128, py + Math.sin(k * 3.14) * -60 + k * (540 - py), t, { dir: -1, vuela: k < 1, papel: !E.f.paloma }); }
  } },
  hogar: { W: 1500, parches: { baston: () => !E.f.baston, cuadro: () => !E.f.cuadro }, fx() { }, encima(t) {
    if (E.escena === 'hogar') { const z = t % 2.4 / 2.4; c.globalAlpha = 1 - z; T('Z', 812 + z * 16, 262 - z * 50, 16 + z * 14, '#fff', { borde: 4 }); c.globalAlpha = 1; } } },
  super: { W: 1500, parches: { pan: () => !E.f.pan, silla: () => !E.f.silla }, fx() { } },
  ambu: { W: 1400, parches: { t13: () => E.f.turno, abierta: () => E.doc }, fx() { } },
  obra: { W: 1500, fx() { } }
};
function fondoDe(esc) {
  const d = DECORADO[esc]; if (IMG[esc]) c.drawImage(IMG[esc], 0, -220, d.W, 820);
  for (const k in d.parches || {}) if (d.parches[k]() && PARCHES[esc][k]) { const [x, y, w, h] = PARCHES[esc][k]; pon(`${esc}-${k}`, x, y, w, h); }
}
function capaDelante(esc) { const q = PARCHES[esc]?.delante; if (q) pon(esc + '-delante', ...q); }

/* ---------- Portada ---------- */
function portada(w, h, t) {
  const i = IMG.portada; c.fillStyle = '#8fc7e0'; c.fillRect(0, 0, w, h); if (!i) return;
  const s = Math.max(w / i.width, h / i.height) * (w > h * 1.3 ? 1.32 : 1), iw = i.width * s, ih = i.height * s; c.drawImage(i, (w - iw) / 2, h - ih + (w > h * 1.3 ? ih * .1 : 0), iw, ih);
}
