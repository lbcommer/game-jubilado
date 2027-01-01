// Los de la valla · motor.js — estado, cámara, diálogos, sonido y minijuegos.
const $ = id => document.getElementById(id);
const cv = $('cv'), cx = cv.getContext('2d');
const CLAVE = 'los-de-la-valla-1';
const nuevo = () => ({ escena: 'casa', x: 880, f: {}, inv: [], frases: [], logros: [], tri: 0 });
const E = { ...nuevo(), t: 0, vt: 0, dir: 1, destino: null, vel: 1, cam: 0, foco: null, gafas: 0, sentado: 0, doc: 0, extra: null, modo: 'portada', sel: null };
let ocupado = 0, voz = null, juego = null, W = 0, H = 0, D = 1, sc = 1;

/* ---------- Guardado ---------- */
const foto = () => ({ escena: E.escena, x: E.x, f: E.f, inv: E.inv, frases: E.frases, logros: E.logros, tri: E.tri });
function guarda() { if (E.modo === 'juego') try { localStorage.setItem(CLAVE, JSON.stringify(foto())); } catch { } }
function lee() { try { return JSON.parse(localStorage.getItem(CLAVE)); } catch { return null; } }

/* ---------- Sonido ---------- */
let ac = null, vol = null, mudo = false, sigNota = 0, paso16 = 0;
try { mudo = localStorage.getItem(CLAVE + '-mudo') === '1'; } catch { }
function audio() {
  if (!ac) { try { ac = new (window.AudioContext || window.webkitAudioContext)(); vol = ac.createGain(); vol.gain.value = mudo ? 0 : .5; vol.connect(ac.destination); sigNota = ac.currentTime + .2; setInterval(musica, 90); } catch { } }
  if (ac && ac.state === 'suspended') ac.resume().catch(() => { });
}
function nota(f, cuando, dur, tipo = 'triangle', g = .12, f2) {
  if (!ac) return; const o = ac.createOscillator(), a = ac.createGain(); o.type = tipo; o.frequency.setValueAtTime(f, cuando); if (f2) o.frequency.exponentialRampToValueAtTime(f2, cuando + dur);
  a.gain.setValueAtTime(0, cuando); a.gain.linearRampToValueAtTime(g, cuando + .012); a.gain.exponentialRampToValueAtTime(.0008, cuando + dur); o.connect(a).connect(vol); o.start(cuando); o.stop(cuando + dur + .03);
}
const mi = n => 440 * 2 ** ((n - 69) / 12);
const SON = {
  coge: [[72, 0, .09], [79, .07, .14]], mal: [[58, 0, .22], [54, .2, .42]], logro: [[72, 0, .1], [76, .09, .1], [79, .18, .1], [84, .27, .32]], turno: [[83, 0, .3], [76, .28, .5]],
  drama: [[45, 0, .5], [51, 0, .5], [44, .5, 1.1], [50, .5, 1.1]], puerta: [[50, 0, .06], [45, .09, .1]], sello: [[38, 0, .12], [36, .14, .16]], golpe: [[43, 0, .08], [67, .05, .1]], bien: [[76, 0, .08], [83, .08, .18]],
  aleteo: [[60, 0, .05], [64, .1, .05], [60, .2, .05], [64, .3, .05], [60, .4, .05], [67, .55, .08]], fanfarria: [[67, 0, .15], [67, .16, .1], [67, .27, .1], [72, .38, .3], [76, .7, .3], [79, 1, .3], [84, 1.3, .8]], bola: [[86, 0, .06], [93, .01, .09]]
};
function suena(n) { if (ac && SON[n]) for (const [m, d, l] of SON[n]) nota(mi(m), ac.currentTime + d, l, n === 'drama' || n === 'mal' ? 'sawtooth' : 'square', .07); }
// Pasodoble propio, en la menor con cadencia andaluza. Cada compás son 4 corcheas.
const ACORDE = [57, 57, 55, 55, 53, 53, 52, 52, 57, 57, 55, 55, 53, 52, 57, 57];
const MELO = [76, 0, 74, 72, 76, 0, 0, 0, 74, 0, 72, 71, 74, 0, 0, 0, 72, 0, 71, 69, 72, 0, 77, 0, 76, 0, 77, 76, 74, 72, 71, 0, 76, 0, 81, 0, 79, 77, 76, 0, 74, 0, 79, 0, 77, 76, 74, 0, 72, 74, 76, 77, 76, 0, 71, 0, 69, 0, 0, 0, 69, 0, 0, 0];
function musica() {
  if (!ac || ac.state !== 'running') return; if (sigNota < ac.currentTime - .5) sigNota = ac.currentTime + .05;
  while (sigNota < ac.currentTime + .25) {
    const i = paso16 % 64, b = ACORDE[i >> 2], r = juego ? 1.25 : 1, d = .235 / r, my = b === 57;
    if (i % 4 === 0) nota(mi(b - 24 + 12), sigNota, .3, 'triangle', .1); if (i % 4 === 2) nota(mi(b - 24 + 7 + 12), sigNota, .24, 'triangle', .08);
    if (i % 2) for (const k of [0, my ? 3 : 4, 7]) nota(mi(b + k), sigNota, .1, 'triangle', .022);
    if (MELO[i] && (paso16 >> 6) % 3 !== 2) nota(mi(MELO[i]), sigNota, MELO[i + 1] ? .22 : .42, 'square', .017);
    paso16++; sigNota += d;
  }
}
function pintaSon() { $('son').innerHTML = `<svg width="26" height="24" viewBox="0 0 26 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"><path d="M3 9h5l6-6v18l-6-6H3z" fill="currentColor"/>${mudo ? '<path d="m18 9 6 6m0-6-6 6"/>' : '<path d="M18 8q3 4 0 8M21.500 5q5 7 0 14"/>'}</svg>`; $('son').setAttribute('aria-pressed', !mudo); }

/* ---------- Utilidades del guion ---------- */
const espera = ms => new Promise(r => setTimeout(r, ms));
const puntoDe = q => ESCENA[E.escena].puntos.find(p => p.gente === q);
function sitio(q) {
  if (q === 'eus') return { x: E.x, y: E.sentado ? 504 : 552, s: E.sentado };
  const p = puntoDe(q); if (p) return { x: p.px, y: p.py, s: p.sienta };
  if (q === 'doc') return { x: 1232, y: 484 };
  return E.extra && E.extra.id === q ? E.extra : { x: E.x - 130, y: 530 };
}
function di(q, txt) {
  if (!puntoDe(q) && q !== 'eus' && q !== 'doc') E.extra = { id: q, x: Math.max(80, E.x - 140), y: 535, dir: 1 };
  const s = sitio(q); if (E.modo === 'juego') { const m = vista() * .5; if (Math.abs(s.x - (E.foco ?? E.x)) > m * .62) E.foco = q === 'eus' ? null : (Math.abs(s.x - E.x) < m * 1.5 ? (s.x + E.x) / 2 : s.x); }
  if (q !== 'eus' && Math.abs(s.x - E.x) > 10) E.dir = s.x > E.x ? 1 : -1;
  const g = $('globo'); g.textContent = ''; if (q !== 'eus') { const n = document.createElement('small'); n.textContent = GENTE[q].n; g.append(n); } g.append(txt);
  g.insertAdjacentHTML('beforeend', '<svg width="28" height="18" viewBox="0 0 28 18"><path d="M1 0Q9 3 12 17Q17 4 27 0Z" fill="#fffaf0"/></svg>'); g.hidden = false;
  return new Promise(ok => {
    voz = { q, hasta: E.t + .35 + txt.length * .042, silaba: 0, desde: performance.now(), ok: () => { voz = null; g.hidden = true; E.extra = null; ok(); } };
  });
}
function calla() { if (voz && performance.now() - voz.desde > 180) voz.ok(); }
function elige(ops) {
  const o = $('opc'); o.innerHTML = ''; $('sel').hidden = true; o.hidden = false;
  return new Promise(ok => ops.forEach((t, i) => { const b = document.createElement('button'); b.textContent = t; b.onclick = () => { o.hidden = true; suena('coge'); ok(i); }; o.append(b); }));
}
function da(i) { if (!E.inv.includes(i)) E.inv.push(i); suena('coge'); aviso(`<b>${OBJETO[i][0]}</b><br>Al bolsillo`, 1500); pintaInv(); }
function quita(i) { E.inv = E.inv.filter(x => x !== i); if (E.sel === i) E.sel = null; pintaInv(); }
const rango = () => RANGOS.filter(r => E.tri >= r[0]).pop()[1];
function trienios(n, mudo) { const a = rango(); E.tri += n; pintaHud(); if (rango() !== a) aviso(`Has ascendido a<br><b>${rango()}</b>`, 2600, 'logro'); else if (!mudo) aviso(`<b>+${n} trienios</b>`, 1300); }
function logro(id) { if (E.logros.includes(id)) return; E.logros.push(id); const [n, , p] = LOGRO[id]; aviso(`Logro: <b>${n}</b><br>+${p} ${p > 1 ? 'trienios' : 'trienio'}`, 2600, 'logro'); trienios(p, 1); }
function frase(id) { if (E.frases.includes(id)) return; E.frases.push(id); aviso(`Frase aprendida (${E.frases.length} de 8)<br><b>«${FRASE[id][1]}»</b>`, 2800, 'bien'); if (E.frases.length === 8) logro('frases'); }
const cola = []; let avisando = 0;
function aviso(html, ms = 2000, son) { cola.push([html, ms, son]); if (!avisando) sigue(); }
async function sigue() { avisando = 1; while (cola.length) { const [h, ms, s] = cola.shift(), t = $('toast'); t.innerHTML = h; t.classList.add('si'); if (s) suena(s); await espera(cola.length ? Math.min(ms, 1500) : ms); t.classList.remove('si'); await espera(260); } avisando = 0; }
function camina(x, rapido) { E.manual = 0; E.foco = null; if (E.llega) E.llega(false); return new Promise(ok => { E.destino = x; E.vel = rapido ? 2.6 : 1; E.llega = v => { E.llega = null; E.destino = null; ok(v); }; }); }
async function enfoca(x) { E.foco = x; await espera(750); }
async function cambia(a) {
  const t = $('telon'), de = E.escena; suena('puerta'); t.textContent = a === 'obra' ? 'La obra' : PARADA[a]; t.className = 'si'; await espera(520);
  E.escena = a; E.x = ESCENA[a].entra[de] ?? ESCENA[a].entra.inicio; E.dir = E.x < DECORADO[a].W / 2 ? 1 : -1; E.foco = null; E.manual = 0; E.gafas = 0; E.sel = null; await carga(a, 'objetos'); suelta(a); mide(); E.cam = tope(E.x - vista() / 2); (E.f.visto = E.f.visto || {})[a] = 1; pintaInv(); pintaHud();
  await espera(260); t.className = 'sale'; await espera(300); t.style.transition = 'none'; t.className = ''; void t.offsetWidth; t.style.transition = '';
  if (ESCENA[a].alEntrar) await ESCENA[a].alEntrar();
}
async function ejecuta(fn) {
  if (ocupado) return; ocupado = 1; E.sel = null; E.gafas = 0; pintaInv(); document.body.classList.add('ocupado');
  try { await fn(); } catch (e) { console.error(e); } finally { ocupado = 0; E.foco = null; document.body.classList.remove('ocupado'); pintaHud(); pintaInv(); guarda(); }
}
async function usar(p, i) { const u = p.usa && p.usa[i]; if (u) return u.call(p); await di('eus', NEGATIVA[Math.floor(Math.random() * NEGATIVA.length)]); }

/* ---------- Interfaz ---------- */
function pintaHud() { $('rango').textContent = `${rango()} · ${E.tri}`; $('meta').textContent = objetivo(); }
function pintaInv() {
  const v = $('inv'); v.innerHTML = ''; if (!E.inv.length) v.innerHTML = '<p>Bolsillos vacíos</p>';
  for (const i of E.inv) {
    const b = document.createElement('button'); b.setAttribute('aria-label', OBJETO[i][0]); b.id = 'i-' + i; if (E.sel === i) b.className = 'si';
    const k = new Image(); k.src = `img/o_${i}.webp`; k.alt = ''; k.draggable = false; b.append(k);
    b.onclick = () => { if (ocupado) return calla(); audio(); E.sel = E.sel === i ? null : i; pintaInv(); }; v.append(b);
  }
  const s = $('sel'), i = E.sel; s.hidden = !i; if (!i) return;
  s.innerHTML = `<span><b>${OBJETO[i][0]}</b>Toca con qué usarlo</span>`;
  const bt = (t, f) => { const b = document.createElement('button'); b.textContent = t; b.onclick = f; s.append(b); };
  if (i === 'pan') bt('Morder', () => ejecuta(muerde)); bt('Mirar', () => ejecuta(() => di('eus', OBJETO[i][1])));
}
async function muerde() {
  if (!E.f.pagado) return di('eus', 'Primero se paga y luego se muerde. Soy jubilado, no un salvaje.');
  await di('eus', 'Solo la puntita...'); suena('golpe'); await espera(300); await di('eus', '...y el currusco. Crujiente. Puri no se va a dar cuenta.'); quita('pan'); da('panmord'); da('migas'); await di('eus', 'Me he llenado de migas. Las guardo, que todo sirve.'); logro('currusco');
}
function carta(html) { $('cartaIn').innerHTML = html; $('carta').hidden = false; $('cartaIn').scrollTop = 0; }
const cierra = () => { $('carta').hidden = true; };
function libreta() {
  const li = (si, a, b, n) => `<li class="${si ? '' : 'no'}">${n ? `<i>+${n}</i>` : ''}<b>${a}</b>${b}</li>`;
  carta(`<h2>La libreta</h2><p><b>Ahora toca:</b> ${objetivo()}.</p><p>${rango()}, con ${E.tri} trienios.</p>
  <h3>Frases para refunfuñar (${E.frases.length}&nbsp;de&nbsp;8)</h3><ul>${Object.keys(FRASE).map(k => E.frases.includes(k) ? `<li>«${FRASE[k][1]}»</li>` : '<li class="no">Aún no la he oído</li>').join('')}</ul>
  <h3>Logros de jubilado (${E.logros.length} de ${Object.keys(LOGRO).length})</h3><ul>${Object.entries(LOGRO).map(([k, [n, d, p]]) => li(E.logros.includes(k), n, d, p)).join('')}</ul><div class="fila"><button id="cx" class="p1">Cerrar</button></div>`); $('cx').onclick = cierra;
}
function bonobus() {
  carta(`<h2>Bonobús</h2><p>${E.f.lona ? 'Gratis con la tarjeta dorada. ¿Adónde?' : 'El bus no pasa hasta que veas qué ocurre en la plaza.'}</p><div class="lista">${E.f.lona ? Object.entries(PARADA).map(([k, n]) => `<button data-p="${k}" ${k === E.escena ? 'disabled' : ''}>${n}${k === E.escena ? ' (estás aquí)' : ''}</button>`).join('') : ''}</div><div class="fila"><button id="cx">Cerrar</button></div>`);
  $('cx').onclick = cierra; $('cartaIn').querySelectorAll('[data-p]').forEach(b => b.onclick = () => { cierra(); ejecuta(async () => { if (E.escena === 'super' && sinPagar()) return ESCENA.super.puntos[0].hace(b.dataset.p); await cambia(b.dataset.p); }); });
}
$('uGafas').onclick = () => { if (ocupado) return calla(); audio(); E.sel = null; pintaInv(); E.gafas = E.gafas > E.t ? 0 : E.t + 6; };
$('uBus').onclick = () => { if (ocupado) return calla(); audio(); bonobus(); };
$('uLib').onclick = $('ficha').onclick = () => { if (ocupado) return calla(); audio(); libreta(); };
$('uPuri').onclick = () => { if (ocupado) return calla(); audio(); ejecuta(async () => {
  const l = consejoPuri(); if (E.escena === 'casa') { for (const x of l) await di('puri', x); return; }
  suena('turno'); await di('eus', '¿Puri? ¡PURI! ¿ME OYES?'); for (const x of l) { E.telefono = 1; await di('puri', x); } E.telefono = 0;
}); };
$('son').onclick = () => { audio(); mudo = !mudo; if (vol) vol.gain.value = mudo ? 0 : .5; try { localStorage.setItem(CLAVE + '-mudo', mudo ? '1' : '0'); } catch { } pintaSon(); };

/* ---------- Cámara y dibujo ---------- */
const mundo = () => DECORADO[E.escena].W, vista = () => W / sc, tope = x => Math.max(0, Math.min(mundo() - vista(), x));
function mide() {
  const r = $('esc').getBoundingClientRect(), d = Math.min(2, devicePixelRatio || 1); if (!r.width) return;
  if (r.width !== W || r.height !== H || d !== D) { W = r.width; H = r.height; D = d; cv.width = Math.round(W * D); cv.height = Math.round(H * D); }
  sc = Math.max(W / mundo(), H / 815, Math.min(H / 600, W / 480));
}
const habla = q => voz && voz.q === q && E.t < voz.hasta ? 1 : 0;
const lejos = y => 1 - (552 - y) / 100 / (E.escena === 'plaza' ? 5.6 : 4.3); // cuanto más al fondo, más pequeño
function dibuja() {
  c = cx; c.setTransform(D, 0, 0, D, 0, 0); c.imageSmoothingQuality = 'high';
  if (E.modo === 'portada') return portada(W, H, E.t);
  if (juego && juego.dibuja) return juego.dibuja();
  const d = DECORADO[E.escena], t = E.t; c.fillStyle = INK; c.fillRect(0, 0, W, H);
  c.setTransform(D * sc, 0, 0, D * sc, -E.cam * sc * D, (H - 600 * sc) * D);
  fondoDe(E.escena); d.fx(t);
  if (E.doc) persona('doc', t, { x: 1232, y: 484, dir: -1, sc: lejos(484), habla: habla('doc') });
  for (const p of ESCENA[E.escena].puntos) if (p.gente && p.px > E.cam - 160 && p.px < E.cam + vista() + 160) persona(p.gente, t, { x: p.px, y: p.py, dir: p.dir, sienta: p.sienta, sc: lejos(p.py), habla: habla(p.gente), sombra: p.tras ? 0 : 1 });
  capaDelante(E.escena); if (d.encima) d.encima(t);
  if (E.extra && !E.telefono) persona(E.extra.id, t, { x: E.extra.x, y: E.extra.y, sc: lejos(E.extra.y), habla: habla(E.extra.id) });
  persona('eus', t, { x: E.x, y: E.sentado ? 504 : 552, dir: E.sentado ? 1 : E.dir, sienta: E.sentado, sc: E.sentado ? .92 : 1, paso: E.paso || 0, habla: habla('eus'), gorra: E.f.gorra });
  if (E.gafas > t) lentes(t);
}
function zona(p) { if (!p.gente) return p.z; const k = lejos(p.py), h = (p.sienta ? 222 : 250) * k; return [p.px - 56, p.py - h, 112, p.tras ? 130 : h]; }
function lentes(t) {
  const puestos = [], z = 1 / sc;
  for (const p of ESCENA[E.escena].puntos) {
    const [x, y, w, h] = zona(p), mx = x + w / 2; if (mx < E.cam - 40 || mx > E.cam + vista() + 40) continue; let my = Math.max(y + h / 2, 600 - H / sc + 90 * z); 
    c.font = `800 ${15 * z}px Grandstander, sans-serif`; const an = c.measureText(p.n).width + 18 * z, al = 28 * z; const px = Math.max(E.cam + an / 2 + 6, Math.min(E.cam + vista() - an / 2 - 6, mx));
    for (let k = 0; k < 12 && puestos.some(q => Math.abs(q[0] - px) < (q[2] + an) / 2 + 3 && Math.abs(q[1] - my) < al + 2); k++) my += al * .6;
    puestos.push([px, my, an]); const s = 1 + Math.sin(t * 5 + mx) * .03; c.save(); c.translate(px, my); c.scale(s, s); c.shadowColor = 'rgba(40,18,12,.45)'; c.shadowBlur = 7 * D; c.shadowOffsetY = 2 * D; B(-an / 2, -al / 2, an, al, p.salida ? AMAR : PAPEL, 12 * z); c.shadowColor = 'transparent'; T(p.n, 0, 1.5 * z, 15 * z, INK, { f: 'Grandstander' }); c.restore();
  }
}
function ponGlobo() {
  if (!voz) return; const g = $('globo'); let x, y;
  if (juego && juego.boca) [x, y] = juego.boca(voz.q);
  else if (E.telefono && voz.q !== 'eus') { x = (E.x + 14 - E.cam) * sc; y = H - 600 * sc + 300 * sc; }
  else { const s = sitio(voz.q); x = (s.x - E.cam) * sc; y = H - 600 * sc + (s.y - (s.s ? 226 : 258) * lejos(s.y)) * sc; }
  const w = g.offsetWidth, h = g.offsetHeight, top = Math.max(66, Math.min(H - h - 24, y - h - 16)), l = Math.max(12, Math.min(W - w - 12, x - w / 2));
  g.style.transform = `translate(${l}px,${top}px)`; g.lastElementChild.style.left = Math.max(28, Math.min(w - 28, x - l)) + 'px';
}
let antes = 0;
function cuadro(ms) {
  const dt = Math.min(.05, (ms - antes) / 1000 || 0); antes = ms; E.t += dt;
  mide();
  if (voz && E.t < voz.hasta && E.t > voz.silaba && ac) { voz.silaba = E.t + .085; const f = GENTE[voz.q].voz; nota(f * (.9 + Math.random() * .35), ac.currentTime, .07, 'square', .03, f * .85); }
  if (E.modo === 'juego') {
    if (E.destino !== null) {
      const v = 330 * E.vel * dt, q = E.destino - E.x; if (Math.abs(q) <= v) { E.x = E.destino; E.paso = 0; if (E.llega) E.llega(true); } else { E.dir = Math.sign(q); E.x += E.dir * v; const a = Math.floor((E.paso || 0) / Math.PI); E.paso = (E.paso || .01) + dt * 9.5 * Math.min(1.7, E.vel); if (ac && Math.floor(E.paso / Math.PI) !== a) nota(95, ac.currentTime, .05, 'triangle', .07, 60); }
    } else E.paso = 0;
    if (!E.manual) { const o = tope((E.foco ?? E.x) - vista() / 2); E.cam += (o - E.cam) * Math.min(1, dt * 6); } E.cam = tope(E.cam);
  }
  if (juego && juego.mueve) juego.mueve(dt);
  dibuja(); ponGlobo(); requestAnimationFrame(cuadro);
}

/* ---------- Entrada ---------- */
let toque = null, ultimo = 0;
const local = e => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
cv.addEventListener('pointerdown', e => { audio(); const [x, y] = local(e); try { cv.setPointerCapture(e.pointerId); } catch { } if (voz) { toque = null; return calla(); } if (juego) { if (juego.baja) juego.baja(x, y); return; } toque = { x, y, cam: E.cam, mov: 0 }; });
cv.addEventListener('pointermove', e => { const [x, y] = local(e); if (juego) { if (juego.arrastra) juego.arrastra(x, y); return; } if (!toque || ocupado || E.modo !== 'juego') return; if (Math.abs(x - toque.x) > 10) toque.mov = 1; if (toque.mov && E.destino === null) { E.manual = 1; E.cam = tope(toque.cam - (x - toque.x) / sc); } });
const sube = e => { const [x, y] = local(e); if (juego) { if (juego.sube) juego.sube(x, y); return; } const q = toque; toque = null; if (!q || q.mov || ocupado || E.modo !== 'juego') return; toca(E.cam + x / sc, 600 - (H - y) / sc); };
cv.addEventListener('pointerup', sube); cv.addEventListener('pointercancel', () => { toque = null; if (juego && juego.sube) juego.sube(-1, -1); });
cv.addEventListener('contextmenu', e => e.preventDefault());
addEventListener('keydown', e => { if ((e.key === ' ' || e.key === 'Enter') && voz && document.activeElement?.tagName !== 'BUTTON') { e.preventDefault(); calla(); } if (e.key === 'Escape' && $('cx')) cierra(); });
function busca(x, y) {
  let m = null, a = 1e9;
  for (const p of ESCENA[E.escena].puntos) { const [zx, zy, w, h] = zona(p), g = 10; if (x < zx - g || x > zx + w + g || y < zy - g || y > zy + h + g) continue; const ar = w * h * (p.gente ? .5 : 1); if (ar < a) { a = ar; m = p; } }
  return m;
}
async function toca(x, y) {
  const p = busca(x, y), r = performance.now() - ultimo < 380; ultimo = performance.now(); E.gafas = 0; const item = E.sel;
  if (!p) { if (Math.abs(x - E.x) < 50 && y > 300 && item) return ejecuta(() => di('eus', OBJETO[item][1])); if (y > 380) camina(Math.max(50, Math.min(mundo() - 50, x)), r); return; }
  $('marca').textContent = item ? `${OBJETO[item][0]} con ${p.n}` : p.n; $('marca').hidden = false;
  const ok = await camina(p.x, r); if (E.destino === null) $('marca').hidden = true; if (!ok || ocupado) return;
  const [zx, , w] = zona(p); if (!p.salida) E.dir = zx + w / 2 >= E.x ? 1 : -1;
  ejecuta(() => item && tiene(item) ? usar(p, item) : p.hace());
}

/* ---------- Minijuegos ---------- */
const JUEGO = {};
async function minijuego(n) { try { return await JUEGO[n](); } finally { juego = null; cierra(); document.body.classList.remove('solo'); $('hud').hidden = false; if (!IMG[E.escena]) { $('telon').className = 'si'; await carga(E.escena); $('telon').className = ''; } suelta(E.escena); } }
function presenta(tit, txt, bot = 'Vamos') { return new Promise(ok => { carta(`<h2>${tit}</h2><p>${txt}</p><div class="fila"><button id="cy" class="p1">${bot}</button></div>`); $('cy').onclick = () => { audio(); cierra(); ok(); }; }); }

// Colarse: avanzar mientras Remedios no mira
JUEGO.cola = async () => {
  document.body.classList.add('solo'); $('hud').hidden = true;
  await carga('cola'); const M = { x: 70, paso: 0, anda: 0, mira: 0, reloj: 1.4, pill: 0, susto: 0, fin: 0, on: 0 }, META = 985, cola4 = [['cl2', 330], ['cl1', 500], ['her', 670], ['rem', 850]]; let acaba;
  const cam = () => Math.max(0, Math.min(1300 - W / M.s, M.x - W / M.s * .34));
  juego = {
    estado: M, baja() { M.anda = 1; }, sube() { M.anda = 0; }, boca: () => [W / 2, H * .3],
    mueve(dt) {
      if (!M.on || M.fin) return; M.reloj -= dt; M.susto = Math.max(0, M.susto - dt);
      if (M.reloj <= 0) { M.mira = (M.mira + 1) % 3; M.reloj = [.9 + Math.random() * 1.5, .5, .8 + Math.random() * .9][M.mira]; M.gracia = .2; if (M.mira === 1) suena('coge'); }
      if (M.mira === 2) M.gracia -= dt;
      if (M.anda && !M.susto) { M.x += 165 * dt; M.paso += dt * 10; if (M.mira === 2 && M.gracia < 0) { M.pill++; M.susto = 1.1; suena('mal'); } } else M.paso = 0;
      if (M.susto) M.x = Math.max(70, M.x - 170 * dt); if (M.x > META) { M.fin = 1; suena('bien'); acaba(M.pill); }
    },
    dibuja() {
      M.s = Math.max(W / 1300, H / 815, Math.min(H / 600, W / 420, 1.25)); const s = M.s, k = cam(), t = E.t; c.setTransform(D * s, 0, 0, D * s, -k * s * D, (H - 600 * s) * D);
      if (IMG.cola) c.drawImage(IMG.cola, 0, -220, 1300, 820);
      persona('yol', t, { x: 1172, y: 478, dir: -1, sc: .84, sombra: 0 }); capaDelante('cola');
      for (const [q, x] of cola4) persona(q, t, { x, y: 528, sc: .95, dir: q === 'rem' && M.mira === 2 ? -1 : 1 });
      if (M.mira === 1) T('¿?', 850, 238 + Math.sin(t * 20) * 4, 40, AMAR, { borde: 8 }); if (M.mira === 2) { T('¡!', 850, 238, 46, ROJO, { borde: 8 }); c.globalAlpha = .2; P(`M824,322 L${Math.max(100, k)},300 V590 L824,346Z`, ROJO); c.globalAlpha = 1; }
      persona('eus', t, { x: M.x, y: 578, dir: M.susto ? -1 : 1, paso: M.susto ? t * 14 : M.paso, gorra: 1 });
      if (M.mira === 2 && !M.susto && !M.anda) { T('♪', M.x + 62, 372 + Math.sin(t * 6) * 6, 26, TEAL, { borde: 5 }); T('♫', M.x + 88, 346 + Math.cos(t * 6) * 6, 22, TEAL, { borde: 5 }); }
      if (M.susto) T('¡Oiga, la cola!', Math.max(k + 150, Math.min(k + W / s - 150, 760)), 190, 30, '#fff', { borde: 9 });
      c.setTransform(D, 0, 0, D, 0, 0);
      if (850 > k + W / s - 30) { // Remedios aún no cabe en pantalla: se la ve en un espejito
        const r = Math.min(50, H * .13), ex = W - r - 20, ey = 88 + r, col = ['#a9dbe2', AMAR, ROJO][M.mira]; O(ex, ey, r, r, col); c.save(); c.beginPath(); c.arc(ex, ey, r - 2, 0, 7); c.clip(); const z = r / 53; persona('rem', t, { x: ex - (M.mira === 2 ? -4 : 4), y: ey + 203 * z, dir: M.mira === 2 ? -1 : 1, sc: z, sombra: 0 }); c.restore(); O(ex, ey, r, r, null, 5, 0, PAPEL);
        T(M.mira === 1 ? '¿?' : M.mira === 2 ? '¡!' : '', ex - r - 16, ey, 34, M.mira === 2 ? ROJO : AMAR, { borde: 7 }); T('Remedios', ex, ey + r + 13, 13, '#fff', { borde: 4 });
      }
      const w = Math.min(W - 32, 420), x0 = (W - w) / 2; B(x0, 16, w, 20, PAPEL, 10); B(x0 + 3, 19, Math.max(14, (w - 6) * (M.x - 70) / (META - 70)), 14, TEAL, 7); T(M.mira === 2 ? '¡QUIETO!' : 'Mantén pulsado para avanzar', W / 2, 60, M.mira === 2 ? 26 : 18, '#fff', { borde: 6 });
    }
  };
  await presenta('Colarse en la cola', 'Mantén pulsada la pantalla para avanzar con disimulo. Cuando Remedios se gire, suelta y silba. (Sí, es Remedios. Está en todas las colas a la vez.)'); M.on = 1;
  const r = await new Promise(ok => acaba = ok); await espera(500); return r;
};

// Pagar justo con calderilla
JUEGO.monedas = async () => {
  await presenta('Pagar al céntimo', 'Son 7,87 €. Echa las monedas exactas antes de que la cola pierda la paciencia. Toca una moneda de la bandeja para recuperarla.', 'Sacar el monedero');
  await carga('monedas'); const cuantas = { 200: 2, 100: 2, 50: 2, 20: 4, 10: 4, 5: 3, 2: 4, 1: 4 }, META = 787, puesto = [], TOPE = 55; let quedan = TOPE;
  const nom = v => v >= 100 ? v / 100 + ' €' : v + 'c', foto_ = v => `<img src="img/m${v}.webp" alt="${nom(v)}" draggable="false">`;
  const queja = ['Uf...', '¿Le ayudo?', 'Que tengo el coche en doble fila.', '¡Existe la tarjeta!', '¡Que se me descongela!'];
  return new Promise(ok => {
    carta(`<h2>Son 7,87 €</h2><div id="paci"><i></i></div><p id="queja" style="margin:6px 0 8px;min-height:22px;font-weight:700"></p><div id="bandeja"></div><div id="cuenta"><span id="falta"></span><b id="suma"></b></div><div id="bolsillo"></div>`);
    const pinta = () => {
      const s = puesto.reduce((a, b) => a + b, 0); $('suma').textContent = (s / 100).toFixed(2).replace('.', ',') + ' €'; $('falta').textContent = s > META ? 'Te has pasado' : s < META ? 'Faltan ' + ((META - s) / 100).toFixed(2).replace('.', ',') + ' €' : '¡Justo!';
      $('bandeja').innerHTML = puesto.map((v, i) => `<button data-i="${i}">${foto_(v)}</button>`).join('') || 'La bandeja está vacía';
      $('bolsillo').innerHTML = Object.keys(cuantas).map(Number).sort((a, b) => b - a).map(v => `<span style="display:grid;justify-items:center;font-size:13px;font-weight:800"><button data-v="${v}" style="opacity:${cuantas[v] ? 1 : .3}">${foto_(v)}</button>${nom(v)} x${cuantas[v]}</span>`).join('');
      if (s === META) { clearInterval(iv); suena('fanfarria'); setTimeout(() => ok(true), 900); }
    };
    $('cartaIn').onclick = e => { const b = e.target.closest('button'); if (!b || puesto.reduce((a, q) => a + q, 0) === META || quedan <= 0) return; if (b.dataset.v) { const v = +b.dataset.v; if (!cuantas[v]) return; cuantas[v]--; puesto.push(v); suena('bola'); } else if (b.dataset.i) { cuantas[puesto.splice(+b.dataset.i, 1)[0]]++; suena('coge'); } pinta(); };
    let ult = -1; const iv = setInterval(() => { quedan -= .1; const p = $('paci'); if (!p) return; p.firstChild.style.width = Math.max(0, quedan / TOPE * 100) + '%'; if (quedan < 15) p.firstChild.style.background = '#d93a22'; const n = Math.floor((1 - quedan / TOPE) * 5.2) - 1; if (n > ult && queja[n]) { ult = n; $('queja').textContent = 'La cola: «' + queja[n] + '»'; } if (quedan <= 0) { clearInterval(iv); ok(false); } }, 100);
    pinta();
  }).finally(() => { $('cartaIn').onclick = null; });
};

// Petanca: vista desde arriba, se tira como un tirachinas
JUEGO.petanca = async () => {
  document.body.classList.add('solo'); $('hud').hidden = true; await carga('petanca');
  const CW = 300, CH = 480, R = 14, FR = 210, bol = { x: 90 + Math.random() * 120, y: 78 + Math.random() * 70, vx: 0, vy: 0, r: 7, b: 1 }; const bs = [bol]; let tiro = null, turno = 'eus', quieto = 1, acaba, k = 1, ox = 0, oy = 0, msg = 'Arrastra hacia atrás y suelta', on = 0, listo = 0;
  const quedan = { eus: 3, fer: 3 }, dist = b => Math.hypot(b.x - bol.x, b.y - bol.y) - b.r - bol.r;
  const lanza = (q, vx, vy) => { quedan[q]--; bs.push({ x: 150, y: 452, vx, vy, r: R, q }); quieto = 0; suena('golpe'); msg = ''; };
  const mejor = () => bs.filter(b => b.q).sort((a, b) => dist(a) - dist(b))[0];
  const JAJA = ['¡A ver si te gradúas!', 'Esto lo hacía yo con ocho años.', 'Mira y aprende, Eusebio.'];
  async function sigueTurno() {
    if (!quedan.eus && !quedan.fer) { const g = mejor()?.q === 'eus'; msg = g ? '¡La tuya es la más cercana!' : 'Gana Fermín'; suena(g ? 'fanfarria' : 'mal'); await espera(1900); return acaba(g); }
    turno = quedan.eus >= quedan.fer ? 'eus' : 'fer';
    if (turno === 'eus') { msg = mejor() ? (mejor().q === 'eus' ? 'Vas ganando. Te toca' : 'Gana Fermín. Te toca') : msg; listo = 1; return; }
    msg = JAJA[2 - quedan.fer + 0] || ''; await espera(1000); const e = 42, tx = bol.x + (Math.random() + Math.random() - 1) * e * 1.5, ty = bol.y + (Math.random() + Math.random() - 1) * e * 1.7, dx = tx - 150, dy = ty - 452, L0 = Math.hypot(dx, dy), v = Math.sqrt(2 * FR * L0); lanza('fer', dx / L0 * v, dy / L0 * v);
  }
  const fuerza = () => { let dx = tiro.x0 - tiro.x, dy = tiro.y0 - tiro.y; const l = Math.hypot(dx, dy), m = Math.min(l, 150); return l < 12 ? null : [dx / l, dy / l, m / 150]; };
  juego = {
    baja(x, y) { if (on && listo) tiro = { x0: x, y0: y, x, y }; }, arrastra(x, y) { if (tiro) { tiro.x = x; tiro.y = y; } },
    sube(x) { if (!tiro) return; const f = fuerza(); tiro = null; if (!f || x === -1 || f[1] >= 0) return; listo = 0; const v = Math.sqrt(2 * FR * (90 + f[2] * 420)); lanza('eus', f[0] * v, f[1] * v); },
    mueve(dt) {
      if (quieto) return; let mov = 0;
      for (let n = 0; n < 4; n++) { const h = dt / 4; for (const b of bs) { const v = Math.hypot(b.vx, b.vy); if (v > 0) { const nv = Math.max(0, v - FR * h); b.vx *= nv / v; b.vy *= nv / v; b.x += b.vx * h; b.y += b.vy * h; if (nv > 0) mov = 1; } if (b.x < b.r) b.x = b.r, b.vx *= -.4; if (b.x > CW - b.r) b.x = CW - b.r, b.vx *= -.4; if (b.y < b.r) b.y = b.r, b.vy *= -.4; if (b.y > CH - b.r) b.y = CH - b.r, b.vy *= -.4; }
        for (let i = 0; i < bs.length; i++) for (let j = i + 1; j < bs.length; j++) { const a = bs[i], b = bs[j], dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || 1, s = a.r + b.r - d; if (s > 0) { const nx = dx / d, ny = dy / d, ma = a.b ? .25 : 1, mb = b.b ? .25 : 1, rel = (a.vx - b.vx) * nx + (a.vy - b.vy) * ny; a.x -= nx * s / 2; a.y -= ny * s / 2; b.x += nx * s / 2; b.y += ny * s / 2; if (rel > 0) { const I = 1.75 * rel / (1 / ma + 1 / mb); a.vx -= I / ma * nx; a.vy -= I / ma * ny; b.vx += I / mb * nx; b.vy += I / mb * ny; if (rel > 25) suena('bola'); } } }
      }
      if (!mov) { quieto = 1; sigueTurno(); }
    },
    dibuja() {
      const ancho = W > H * 1.2, arriba = ancho ? 70 : 76, abajo = ancho ? 16 : Math.min(120, H * .17); k = Math.min((W - 44) / CW, (H - arriba - abajo) / CH); ox = (W - CW * k) / 2; oy = arriba + (H - arriba - abajo - CH * k) / 2; c.save(); c.translate(ox, oy); c.scale(k, k);
      const g = Math.max(1, (W / k) / 1360 + .001, (H / k) / 740 + .001); c.fillStyle = '#5f9a3c'; c.fillRect(-2000, -2000, 5000, 5000); if (IMG.petanca) c.drawImage(IMG.petanca, 150 - 680, 240 - 370, 1360, 740);
      O(150, 452, 24, 24, null, 3, 0, '#fff');
      const m = quieto && mejor(); if (m) { c.setLineDash([5, 7]); L([[m.x, m.y], [bol.x, bol.y]], 3, m.q === 'eus' ? TEAL : ROJO); c.setLineDash([]); }
      if (tiro) { const f = fuerza(); if (f && f[1] < 0) { const l = 45 + f[2] * 210, a = [150 + f[0] * l, 452 + f[1] * l]; c.setLineDash([2, 12]); L([[150, 452], a], 7, ROJO); c.setLineDash([]); O(a[0], a[1], 6, 6, ROJO, 2.5); } }
      const bola = (n, x, y, q) => { sombra(x + 5, y + 6, q * 1.35, q * 1.25, .55); pon(n, x - q * 1.15, y - q * 1.15, q * 2.3); };
      O(bol.x, bol.y, 13, 13, 'rgba(255,255,255,.35)', 2.5, 0, '#fff');
      for (const b of bs) bola(b.b ? 'b2' : b.q === 'eus' ? 'b0' : 'b1', b.x, b.y, b.b ? b.r * 1.2 : b.r); if (listo) bola('b0', 150, 452, R);
      c.restore();
      const ys = H - 14, es = ancho ? Math.min(1.3, H / 420) : Math.min(.8, abajo / 190); c.save(); persona('eus', E.t, { x: 46, y: ys + 40 * es, sc: es, gorra: 1, sombra: 0, habla: turno === 'eus' && listo }); persona('fer', E.t, { x: W - 50, y: ys + 40 * es, dir: -1, sc: es, sombra: 0, habla: turno === 'fer' && quieto }); c.restore();
      [['eus', ancho ? 130 : 84, 1, 'b0'], ['fer', W - (ancho ? 134 : 88), -1, 'b1']].forEach(([q, x, s, n]) => { for (let i = 0; i < quedan[q]; i++) pon(n, x + s * i * 21 - 11, ys - 18, 22); });
      T('Petanca', W / 2, 28, 26, '#fff', { borde: 7 }); if (msg) T(msg, W / 2, 56, Math.min(17, W / 24), AMAR, { borde: 5 });
    }
  };
  await presenta('Petanca con Fermín', 'Tres bolas cada uno. Gana quien deje la suya más cerca de la bolita amarilla. Arrastra hacia atrás, como un tirachinas, y suelta. Se puede empujar la bola del otro. Y negarlo.', 'Me crujo los dedos'); on = 1;
  const p = new Promise(ok => acaba = ok); sigueTurno(); return p;
};

// Duelo de refunfuños
JUEGO.duelo = async () => {
  await presenta('Duelo de refunfuños', `La capataz dirá algo moderno y tú contestas como es debido. Con 5 aciertos ganas; con 3 fallos, a casa. Te sabes ${E.frases.length} de las 8 frases.`, 'Carraspear');
  const mez = a => a.map(v => [Math.random(), v]).sort((x, y) => x[0] - y[0]).map(v => v[1]); let si = 0, no = 0, mazo = mez(Object.keys(FRASE));
  const REV = ['Uf. Esa ha dolido.', 'Eso... eso no viene en el manual.', '¿Pero usted cuánto lleva practicando?', 'Voy a necesitar sentarme.', 'No... no tengo respuesta para eso.'], BAH = ['¿Eso es todo?', 'Le veo flojo, abuelo.', 'Mi becario refunfuña mejor.'];
  while (si < 5 && no < 3) {
    if (!mazo.length) mazo = mez(Object.keys(FRASE)); const q = mazo.shift(), sabe = E.frases.includes(q); const m = $('marca'); m.textContent = `Aciertos ${si} de 5 · Fallos ${no} de 3`; m.hidden = false;
    await di('van', FRASE[q][0]); const otras = mez(E.frases.filter(x => x !== q)).slice(0, sabe ? 2 : 3).map(x => FRASE[x][1]); const ops = [...otras, ...(sabe ? [FRASE[q][1]] : [])]; ops.push(...mez(MALAS).slice(0, 4 - ops.length)); const o = mez(ops), t = o[await elige(o)];
    await di('eus', t);
    if (t === FRASE[q][1]) { si++; suena('golpe'); await di('van', REV[si - 1]); }
    else { no++; suena('mal'); await di('van', BAH[no - 1]); if (!sabe) await di('eus', `(Para eso había una respuesta buena. Seguro que se oye ${FRASE[q][2]}.)`); }
  }
  $('marca').hidden = true; return si >= 5 ? no : null;
};

/* ---------- Compartir ---------- */
const WEB = 'https://lbcommer.github.io/game-jubilado/';
const waEnlace = texto => 'https://wa.me/?text=' + encodeURIComponent(texto);
const textoJuego = () => `Los de la valla: han tapado la obra con una lona y alguien tiene que supervisarla. Juega gratis, sin instalar nada: ${WEB}`;
const textoResultado = () => `Soy «${rango()}» en Los de la valla: ${E.tri} trienios y ${E.logros.length} de ${Object.keys(LOGRO).length} logros. ¿Y tú, cuánto aguantas mirando una obra? ${WEB}`;

/* ---------- Final, portada y arranque ---------- */
function final() {
  const L1 = Object.keys(LOGRO).length;
  return new Promise(ok => {
    carta(`<h2>Fin (provisional)</h2><p>Eusebio volvió a la valla. El mirador se inaugurará en marzo.</p><p>Tu categoría:</p><div class="grande">${rango()}</div><ul><li><b>${E.tri} trienios</b>cotizados mirando, opinando y tocando fruta</li><li><b>${E.logros.length} de ${L1} logros</b>${E.logros.length === L1 ? 'Todos. Descansa, que te lo has ganado.' : 'Mira en la libreta cuáles te faltan.'}</li></ul><div class="fila"><a id="waFinal" class="wa" target="_blank" rel="noopener">${$('waPortada').querySelector('svg').outerHTML}Compartir por WhatsApp</a><button id="cy">Copiar resultado</button><button id="cx" class="p1">Seguir por el barrio</button></div>`);
    $('waFinal').href = waEnlace(textoResultado());
    $('cy').onclick = async () => { const s = textoResultado(); try { await navigator.clipboard.writeText(s); $('cy').textContent = 'Copiado'; } catch { $('cy').textContent = 'No se ha podido copiar'; } };
    $('cx').onclick = () => { cierra(); ok(); };
  });
}
async function entra(g) {
  const T0 = $('telon'), dest = (g || nuevo()).escena; T0.textContent = dest === 'obra' ? 'La obra' : PARADA[dest]; T0.className = 'si'; await Promise.all([carga(dest, 'objetos'), espera(420)]); suelta(dest);
  Object.assign(E, nuevo(), g || {}, { modo: 'juego', destino: null, foco: null, sel: null }); GENTE.rem.cosido = E.f.boton; $('portada').hidden = true; $('hud').hidden = false; document.body.classList.remove('solo'); mide(); E.cam = tope(E.x - vista() / 2); pintaHud(); pintaInv(); await espera(120); T0.className = 'sale'; await espera(300); T0.style.transition = 'none'; T0.className = ''; void T0.offsetWidth; T0.style.transition = '';
  for (const k of ['plaza', 'hogar', 'super', 'ambu', 'cola', 'petanca', 'monedas']) await Promise.all(NECESITA[k].filter(n => !['casa', 'plaza', 'hogar', 'super', 'ambu', 'cola', 'petanca'].includes(n)).map(imagen));
}
async function empieza() {
  audio(); entra(); while (E.modo !== 'juego') await espera(60); guarda(); await espera(500); await ejecuta(prologo); aviso('Toca a la gente y las cosas.<br>Con las <b>gafas</b> ves qué se puede tocar.', 4200);
}
$('bNueva').onclick = () => { if (!$('bCont').hidden) { carta('<h2>¿Empezar de cero?</h2><p>Se borrará la partida guardada, con sus trienios.</p><div class="fila"><button id="cx">Mejor no</button><button id="cy" class="p1">Empezar</button></div>'); $('cx').onclick = cierra; $('cy').onclick = () => { cierra(); empieza(); }; } else empieza(); };
$('bCont').onclick = () => { audio(); entra(lee()); };
function arranca(d) {
  document.body.classList.add('solo'); $('ver').textContent = VERSION; $('waPortada').href = waEnlace(textoJuego()); pintaSon(); const g = lee(); if (g && g.f) { $('bCont').hidden = false; $('bNueva').classList.remove('p'); $('bNueva').textContent = 'Partida nueva'; }
  if (d && d.f && d.escena) entra(d); carga('portada').then(() => { $('portada').classList.add('lista'); }); carga('casa', 'objetos'); requestAnimationFrame(cuadro);
  document.fonts?.load && Promise.all([document.fonts.load('20px "Bowlby One"'), document.fonts.load('700 20px Grandstander')]).catch(() => { });
}
window.claude?.hot?.snapshot?.(() => E.modo === 'juego' ? foto() : {});
window.claude?.hot?.ready ? window.claude.hot.ready(arranca) : arranca(window.claude?.hot?.data);
