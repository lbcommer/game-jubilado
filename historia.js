// Los de la valla · historia.js — guion, objetos, logros y puntos calientes de cada escena.
const VERSION = 'v2.0.1';

const OBJETO = {
  monedero: ['Monedero', 'Pesa dos kilos. Billetes no hay ninguno.'],
  costurero: ['Caja de galletas', 'Hilo, agujas y catorce botones. Galletas, cero. Como en todas las casas.'],
  bolsas: ['Bolsa de las bolsas', 'Una bolsa llena de bolsas. La de dentro del todo es de 1984.'],
  baston: ['Bastón', 'No lo necesito para andar. Lo necesito para señalar.'],
  silla: ['Silla plegable', 'Tres posiciones: sentado, muy sentado y siesta.'],
  pan: ['Barra de pan', 'Recién hecha. El currusco me está mirando.'],
  panmord: ['Barra sin currusco', 'Venía así. Es lo que voy a decir.'],
  migas: ['Migas de pan', 'Moneda oficial entre las palomas.'],
  turno13: ['Turno 13', 'Con una mancha en la esquina. Mejor no preguntar.'],
  croquetas: ['Táper de croquetas', 'De jamón. Con esto se han firmado tratados de paz. El táper hay que devolverlo.'],
  informe: ['Informe médico', '«Síndrome de abstinencia de zanja.» Lo voy a enmarcar.'],
  aval: ['Aval de Fermín', 'Firmado y con mancha de aceituna. Tiene validez jurídica.'],
  carnet: ['Carnet de Mirador', 'Salgo con los ojos cerrados. O sea, bien.']
};

const LOGRO = {
  gorra: ['Calva protegida', 'Salir de casa con la gorra puesta', 2],
  galletas: ['Decepción danesa', 'Abrir la caja de galletas y encontrar hilo', 2],
  bolsas: ['Matrioska de plástico', 'Encontrar la bolsa de las bolsas', 1],
  visillo: ['Detrás del visillo', 'Informarse sobre los vecinos', 2],
  tele: ['El parte', 'Ver el tiempo y no estar de acuerdo', 1],
  esquelas: ['Lectura ligera', 'Mirar las esquelas, por si sale alguien', 1],
  banco: ['Banco con respaldo', 'Hacer «ay» al sentarse', 1],
  grua: ['Ingeniero de acera', 'Supervisar la grúa', 2],
  azucar: ['Cinco azucarillos, cero cafés', 'Hacer acopio en el bar', 2],
  cuadro: ['Equilibrio cósmico', 'Enderezar un cuadro ajeno', 2],
  fruta: ['Palpador de melones', 'Tocar toda la fruta y no comprar ninguna', 2],
  currusco: ['El currusco es sagrado', 'No llegar a casa con el pan entero', 2],
  paloma: ['Soborno a la autoridad', 'Negociar con una paloma', 2],
  revista: ['Prensa de actualidad', 'Leer una revista de 2009', 1],
  boton: ['Costura de urgencia', 'Coser un botón en una sala de espera', 2],
  cola: ['Ninja de la cola', 'Colarse sin que te pillen ni una vez', 4],
  centimo: ['Al céntimo', 'Pagar la cantidad exacta en calderilla', 4],
  petanca: ['Muñeca de oro', 'Ganar a Fermín a la petanca', 4],
  frases: ['Repertorio completo', 'Aprender las ocho frases', 4],
  duelo: ['Pico de oro', 'Ganar el duelo sin un solo fallo', 5]
};
const RANGOS = [[0, 'Prejubilado'], [8, 'Jubilado raso'], [18, 'Jubilado de banco'], [32, 'Jubilado de valla'], [50, 'Leyenda de la zanja']];

// Duelo de refunfuños: cada frase de la capataz tiene una respuesta que se aprende por ahí
const FRASE = {
  rebeca: ['Con el sol que hace, ¿no estaría mejor en su casa?', 'Ahora sí, pero luego refresca. Por eso llevo la rebeca.', 'en casa'],
  andamio: ['Sin casco y sin curso de prevención no se pasa.', 'Cuarenta años de andamio, sin casco. Y mire qué pelo.', 'en una foto de casa'],
  marzo: ['Vamos según el plan: acabamos en marzo.', '¿En marzo de qué año, maja?', 'hablando con Fermín'],
  maquina: ['Esta máquina hace el trabajo de diez hombres.', 'Ya veo: uno trabaja y nueve miran.', 'mirando la grúa'],
  acueducto: ['El hormigón lo calcula una inteligencia artificial.', 'El acueducto lo hicieron a ojo y ahí sigue.', 'en la partida de dominó'],
  recto: ['Ese muro lo hemos medido con láser. Está perfecto.', '¿Y no le cae un poquito a la izquierda?', 'mirando un cuadro del Hogar'],
  pesetas: ['Esto cuesta dos millones de euros, caballero.', 'Con mil pesetas cenábamos cuatro. Y sobraba para el autobús.', 'en el súper, mirando precios'],
  pregunta: ['No puedo atenderle, tengo una reunión.', 'Si es solo una preguntita.', 'en el ambulatorio']
};
const MALAS = ['Pues muy bien.', 'Uy, se me ha hecho tarde.', 'Eso me lo tendría que mirar mi nieto.', 'Yo de eso no entiendo.', 'Bueno, bueno. Vaya, vaya.', '¿Eh?', 'Tiene usted toda la razón.', 'A mí es que me ha enviado mi mujer.'];

const NEGATIVA = ['Eso no pega ni con cola. Y mira que yo he pegado cosas.', 'No. Que luego me echan la culpa.', 'Eso en mis tiempos tampoco funcionaba.', 'Podría, pero me dolería la espalda.', 'Puri siempre dice: «Eusebio, no enredes».'];
const PARADA = { casa: 'Casa', plaza: 'Plaza', hogar: 'Hogar del Jubilado', super: 'Súper Ofertón', ambu: 'Ambulatorio' };

const tiene = i => E.inv.includes(i);
const sinPagar = () => !E.f.pagado && (tiene('silla') || tiene('pan'));
function dejaCompra() { for (const i of ['silla', 'pan']) if (tiene(i)) { quita(i); E.f[i] = 0; } suena('coge'); } // vuelve a la estantería

function objetivo() {
  const f = E.f;
  if (f.fin) return 'Pasear, opinar y completar logros';
  if (!f.puri) return 'Habla con Puri';
  if (!f.gorra) return 'Ponte la gorra y sal a la calle';
  if (!f.lona) return 'Pasa «casualmente» por la obra';
  if (!f.hilario) return f.fermin ? 'Pide el carnet en el Hogar del Jubilado' : 'Pregunta a Fermín qué ha pasado con la obra';
  if (tiene('carnet')) return 'Enseña el carnet a la capataz';
  if (f.carnetDado) return 'Disfrutar de la obra';
  if (f.papeles) return 'Consigue croquetas para Don Hilario';
  const q = []; if (!tiene('informe')) q.push('informe médico'); if (!tiene('silla') || !f.pagado) q.push('silla plegable'); if (!tiene('aval')) q.push('aval de Fermín');
  return q.length ? 'Reúne: ' + q.join(', ') : 'Lleva los papeles a Don Hilario';
}
function consejoPuri() { // «Llamar a Puri»: la pista exacta del siguiente paso
  const f = E.f;
  if (f.fin) return ['¿Todavía por ahí? Pues mira la libreta, a ver qué te falta. Y trae perejil.'];
  if (!f.puri) return ['Eusebio, que estoy aquí al lado. Ven y habla conmigo.'];
  if (!f.gorra) return ['La gorra está en el perchero, al lado de la puerta. Donde lleva desde 1992.'];
  if (!f.lona) return ['¿Ya estás en la calle? Pues tira para la plaza.'];
  if (!f.fermin) return ['Pregúntale a Fermín, que está en el banco. Fermín siempre está en el banco.'];
  if (!f.hilario) return ['Para el carnet, Don Hilario, en el Hogar del Jubilado. Está en la plaza, al lado de casa.'];
  if (tiene('carnet')) { const n = E.frases.length; return n < 6 ? [`Con esa chica te va a hacer falta labia. Solo te sabes ${n} frases de 8.`, 'Aprende más por ahí: ' + Object.keys(FRASE).filter(k => !E.frases.includes(k)).slice(0, 3).map(k => FRASE[k][2]).join('; ') + '.'] : ['Ve a la puerta de la obra, enseña el carnet y contéstale como me contestas a mí.']; }
  if (!f.pagado) {
    if (!f.baston && E.escena === 'super' && sinPagar()) return ['Te falta el bastón para bajar la silla. Está en el paragüero del Hogar.', 'Deja el pan en su sitio, sal a por él y luego vuelves. Que no se va a escapar.'];
    if (!f.baston) return ['La silla del súper está muy alta. En el paragüero del Hogar te dejaste el bastón.'];
    if (!tiene('silla')) return ['En el súper, en el pasillo de los caprichos, hay una silla. Usa el bastón para bajarla.'];
    if (!tiene('pan') && !tiene('panmord')) return ['Coge también el pan, que a eso ibas. Y luego a la caja.'];
    return ['Pues ahora pasa por caja. Y no te cueles, que te conozco.'];
  }
  if (tiene('pan')) return ['No me traigas el pan mordido. Aunque te lo vas a comer igual: tócalo en la bolsa y dale a «Morder».'];
  if (tiene('panmord')) return ['¿Tienes el pan? Pues tráemelo a casa, que tengo una cosa para ti.'];
  if (!f.informe) {
    if (!f.boton) return f.remedios ? ['A Remedios se le ha caído un botón. En casa, en la caja de galletas, hay hilo.'] : ['Para el informe, al ambulatorio. Allí la que manda es Remedios: habla con ella.'];
    if (!f.paloma) return ['Van por el 12, ¿no? El número 13 lo lleva la paloma de la estatua. Ofrécele las migas del pan.'];
    return ['Tienes el número 13. Dáselo a Remedios o enséñalo en la puerta de la consulta.'];
  }
  if (!f.aval) return ['Fermín te firma el aval si juegas con él a la petanca. Está en el banco.'];
  if (!f.papeles) return ['Ya lo tienes todo. Llévaselo a Don Hilario.'];
  return ['¿Que está merendando? Dale las croquetas. Por una croqueta mía ese hombre firma lo que sea.'];
}

/* Cada punto: id, nombre, zona [x,y,ancho,alto], donde se pone Eusebio, y qué pasa.
   Los personajes llevan además gente/px/py/dir para dibujarlos. */
const ESCENA = {
  casa: {
    entra: { plaza: 150, inicio: 880 },
    puntos: [
      { id: 'puerta', n: 'Salir a la plaza', z: [40, 170, 146, 300], x: 120, salida: 'plaza', async hace() {
        if (!E.f.puri) return di('eus', 'Sin decirle adiós a Puri no salgo. Una vez lo hice. Fue en 1988 y todavía se comenta.');
        if (!E.f.gorra) return di('eus', 'Sin gorra no salgo, que se me enfrían las ideas.');
        await cambia('plaza');
      } },
      { id: 'gorra', n: 'Perchero', z: [206, 196, 92, 240], x: 250, async hace() {
        if (E.f.gorra) return di('eus', 'Aquí cuelga el chubasquero de Benidorm. En Benidorm no llovió nunca.');
        E.f.gorra = 1; suena('coge'); await di('eus', 'Ahora sí. Con gorra soy otro. Soy el mismo, pero con gorra.'); logro('gorra');
      } },
      { id: 'visillo', n: 'Visillo', z: [346, 50, 168, 224], x: 430, async hace() {
        if (E.f.visillo) return di('eus', 'La del tercero sigue sin recoger la ropa. Y va a llover. O no. Pero ella no lo sabe.');
        E.f.visillo = 1; await di('eus', 'Yo no espío. Yo ventilo la mirada.'); await di('eus', 'El del segundo se ha comprado otro coche. Y el año pasado me lloró por la derrama.'); logro('visillo');
      } },
      { id: 'tele', n: 'Televisor', z: [580, 150, 172, 200], x: 660, async hace() {
        await di('eus', 'Dice el hombre del tiempo que mañana hará bueno.');
        await di('eus', 'Qué sabrá él. A mí me duele la rodilla.'); logro('tele');
      } },
      { id: 'foto', n: 'Foto antigua', z: [836, 116, 138, 110], x: 900, async hace() {
        await di('eus', 'La cuadrilla, en 1971. El segundo por la izquierda soy yo. Con pelo.');
        await di('eus', FRASE.andamio[1]); frase('andamio');
      } },
      { id: 'sofa', n: 'Sofá', z: [790, 296, 248, 150], x: 910, async hace() { await di('eus', 'Si me siento, me duermo. Y si me duermo, a las ocho ya estoy cenando.'); } },
      { id: 'galletas', n: 'Caja de galletas', z: [1076, 284, 80, 44], x: 1090, async hace() {
        if (E.f.costurero) return di('eus', 'Me la llevé. Qué hueco ha dejado. Sobre todo en el estómago.');
        E.f.costurero = 1; await di('eus', '¡Galletas danesas de mantequilla!'); suena('mal'); await di('eus', '...Hilo y botones. Setenta y cuatro años cayendo en la misma trampa.');
        da('costurero'); logro('galletas');
      } },
      { id: 'cajon', n: 'Cajón de la cocina', z: [1074, 346, 100, 100], x: 1130, async hace() {
        if (E.f.bolsas) return di('eus', 'Queda un cajón con pilas que no se sabe si funcionan. No se toca.');
        E.f.bolsas = 1; await di('eus', 'La bolsa de las bolsas. Si algún día falta, se cae la casa.'); da('bolsas'); logro('bolsas');
      } },
      { id: 'nevera', n: 'Nevera', z: [1298, 116, 112, 336], x: 1330, async hace() { await di('eus', 'Un imán por cada viaje. Tenemos once de Benidorm.'); await di('puri', 'No abras la nevera, que se escapa el frío.'); } },
      { id: 'puri', n: 'Puri', gente: 'puri', px: 1236, py: 522, dir: -1, x: 1110, async hace() {
        if (!E.f.puri) {
          await di('puri', 'Eusebio, baja a por una barra de pan. Toma el monedero.'); da('monedero'); E.f.puri = 1;
          await di('puri', 'Y llévate la rebeca, que luego refresca.'); await di('eus', 'Estamos a treinta grados.'); await di('puri', 'Luego. Refresca.'); frase('rebeca');
          await di('puri', 'Y no te me pares en la obra.'); await di('eus', '¿Qué obra?'); await di('puri', 'Eusebio.'); return di('eus', '...Voy a por el pan.');
        }
        if (tiene('panmord')) return usar(this, 'panmord');
        const k = await elige(['¿Qué hay de comer?', '¿Me das un consejo?', 'Me voy, me voy.']);
        if (k === 0) { await di('puri', 'Lentejas. Si quieres las comes.'); await di('eus', '¿Y si no?'); await di('puri', 'Lentejas para cenar.'); }
        if (k === 1) for (const l of consejoPuri()) await di('puri', l);
        if (k === 2) await di('puri', 'Eso dijiste hace veinte minutos.');
      }, usa: {
        async pan() { await di('puri', '¿Entero? ¿Me traes el pan entero? ¿Tú te encuentras bien?'); await di('eus', 'Ahora que lo dices... será mejor que me lo lleve un momento.'); },
        async panmord() {
          quita('panmord'); await di('puri', 'Falta el currusco.'); await di('eus', 'Venía así.'); await di('puri', 'Llevas migas en la rebeca.'); await di('eus', 'Venía así la rebeca.');
          await di('puri', 'Anda, toma. Un táper de croquetas para tus amigotes. Y que vuelva.'); await di('eus', '¿Las croquetas?'); await di('puri', 'El táper, Eusebio. EL TÁPER.'); E.f.croq = 1; da('croquetas'); trienios(3);
        },
        async croquetas() { await di('puri', 'Esas son para repartir. Las tuyas están contadas.'); },
        async bolsas() { await di('puri', 'Eso al cajón. Que un día la perdemos y a ver qué hacemos.'); }
      } }
    ]
  },

  plaza: {
    entra: { casa: 108, hogar: 298, super: 1834, ambu: 2060, inicio: 700 },
    async alEntrar() {
      if (E.f.lona) return;
      await camina(560); await di('eus', 'Bueno, yo solo paso por aquí. De camino al pan. Mirando un segundito la...'); await enfoca(1250);
      suena('drama'); await di('eus', '¡¡UNA LONA!!'); await di('eus', '¡Han tapado la obra! ¿Y ahora qué hacemos hasta la hora de comer?'); E.f.lona = 1; trienios(3);
      await di('fer', 'Tres días llevamos así, Eusebio. Anselmo ha tenido que hablar con su familia.');
    },
    puntos: [
      { id: 'casa', n: 'Mi casa', z: [60, 286, 96, 190], x: 108, salida: 'casa', hace: () => cambia('casa') },
      { id: 'hogar', n: 'Hogar del Jubilado', z: [244, 180, 110, 292], x: 298, salida: 'hogar', hace: () => cambia('hogar') },
      { id: 'cartel', n: 'Cartel del bingo', z: [380, 260, 124, 130], x: 442, async hace() { await di('eus', '«Hay bingo (y ganas)». La última vez cantó línea el del audífono apagado. No veas para pararlo.'); } },
      { id: 'esquelas', n: 'Esquelas', z: [544, 226, 72, 240], x: 580, async hace() { await di('eus', 'A ver... no lo conozco... no lo conozco... este me debía una cena.'); await di('eus', 'Yo no salgo. Buen día.'); logro('esquelas'); } },
      { id: 'banco', n: 'Banco', z: [604, 390, 100, 90], x: 654, async hace() { E.sentado = 1; E.x = 668; await di('eus', '¡Aaaay...!'); await di('eus', 'Dicen que si al sentarte no haces ruido es que aún no te toca la pensión.'); await espera(500); E.sentado = 0; logro('banco'); } },
      { id: 'fer', n: 'Fermín', gente: 'fer', px: 752, py: 504, dir: -1, sienta: 1, x: 626, async hace() {
        if (!E.f.fermin) {
          await di('fer', 'Han puesto a una capataz nueva. Dice que distraemos.'); await di('eus', '¿Que distraemos? ¡Si nosotros supervisamos!');
          await di('fer', 'Solo deja mirar a quien tenga el Carnet de Mirador Oficial. Los da Don Hilario, en el Hogar.'); await di('fer', 'Acaban en marzo, dicen.'); await di('eus', FRASE.marzo[1]); frase('marzo'); E.f.fermin = 1; return;
        }
        const op = [], ac = [];
        const pon = (t, a) => { op.push(t); ac.push(a); };
        if (E.f.hilario && !E.f.aval) pon('Necesito que me avales.', async () => {
          await di('fer', '¿Avalarte? La última vez que avalé a alguien fue a mi cuñado. Todavía lo busco.'); await di('fer', 'Juégate el aval a la petanca. Si me ganas, firmo.'); await petanca();
        });
        if (E.f.aval) pon('¿Otra de petanca?', petanca);
        pon('¿Cómo va la espalda?', async () => { await di('fer', '¿Tienes tres cuartos de hora?'); await di('eus', 'Tengo pensión. Tengo todo el tiempo del mundo.'); await di('fer', 'Pues empieza en el año 78...'); await di('eus', '(Cuarenta y cinco minutos después...) Vaya por Dios.'); });
        pon('¿Tú qué crees que construyen?', async () => { await di('fer', 'Un aparcamiento. O un hospital. O una rotonda.'); await di('eus', '¿Y en qué se nota?'); await di('fer', 'En que hay un agujero.'); });
        pon('Sigue mirando.', async () => di('fer', 'Llevo mirando una lona desde el lunes. Le estoy cogiendo cariño.'));
        await ac[await elige(op)]();
      }, usa: { async croquetas() { await di('fer', '¡Las de la Puri!'); await di('eus', 'Quieto. Son un documento oficial.'); }, async informe() { await di('fer', 'Abstinencia de zanja. Yo tengo lo mismo, pero sin papeles.'); }, async baston() { await di('fer', 'Bonito bastón. ¿Ya señala lejos?'); } } },
      { id: 'arbol', n: 'Árbol', z: [790, 170, 116, 210], x: 868, async hace() { await di('eus', 'Este árbol lo plantaron cuando yo era chaval. Los dos hemos echado barriga.'); } },
      { id: 'paloma', n: 'La Comandante', z: [930, 208, 96, 86], x: 900, async hace() {
        if (E.f.paloma) return di('eus', 'La Comandante. Trato cerrado. Ni una palabra a nadie.');
        await di('eus', 'Esta es la Comandante. Manda en la plaza desde 2017.'); await di('eus', 'Lleva un papelito en el pico... Es un número de turno del ambulatorio. ¡El 13!'); await di('eus', 'Esa no suelta nada gratis. Algo querrá.'); E.f.vista = 1;
      }, usa: {
        async migas() {
          quita('migas'); await di('eus', 'Comandante. Hablemos de negocios.'); E.f.vuela = 1; E.vt = E.t; suena('aleteo'); await espera(1900);
          E.f.paloma = 1; da('turno13'); await di('eus', 'Un placer hacer tratos con usted.'); logro('paloma'); E.f.vuela = 0;
        },
        async pan() { await di('eus', '¿La barra entera? Ni que fuera un cisne. Con unas migas va que chuta.'); }, async panmord() { await di('eus', 'Con las migas le basta. El resto es de Puri.'); },
        async croquetas() { await di('eus', '¿Una croqueta de Puri a una paloma? Eso es delito.'); }, async baston() { await di('eus', 'A una comandante no se le levanta el bastón.'); }
      } },
      { id: 'estatua', n: 'Estatua', z: [930, 344, 86, 140], x: 912, async hace() { await di('eus', '«Al vecino paciente». Esperaba a que acabaran las obras del parque. De 1996.'); } },
      { id: 'grua', n: 'Grúa', z: [1170, -90, 420, 290], x: 1250, async hace() {
        await di('eus', 'A ver esa grúa. Uno maneja, uno le hace señas y ocho opinan.'); await di('eus', FRASE.maquina[1]); frase('maquina'); logro('grua');
      } },
      { id: 'lona', n: 'Lona', z: [1040, 262, 350, 212], x: 1200, async hace() {
        const l = ['Verde. Opaca. Cruel.', 'Se oye una hormigonera. ¡Y la están llenando mal, lo noto por el ruido!', 'Había un agujerito aquí. Lo han tapado con silicona. Se han ensañado.']; await di('eus', l[(E.f.lonaN = (E.f.lonaN || 0) + 1) % 3]);
      }, usa: { async costurero() { await di('eus', 'Hay tijeras en la caja... No. Un jubilado no rompe el mobiliario. Lo critica.'); }, async baston() { await di('eus', 'Toc, toc. ¿Oiga? ¿Van bien ahí dentro? ¿Necesitan que alguien mire?'); await di('van', '¡No!'); }, async silla() { await di('eus', 'Sin carnet, aquí sentado, solo sería un señor mirando una lona. Como Fermín.'); } } },
      { id: 'van', n: 'La capataz', gente: 'van', px: 1456, py: 514, dir: -1, x: 1330, async hace() {
        if (tiene('carnet')) return usar(this, 'carnet');
        if (E.f.fin) { if (await elige(['Échame otro duelo.', 'Solo pasaba a saludar.']) === 0) return duelo(); return di('van', 'Salude, Eusebio, salude.'); }
        await di('eus', 'Buenas. ¿Se puede mirar?'); await di('van', 'Solo con el Carnet de Mirador Oficial, caballero.'); await di('eus', '¿Y desde lejos?'); await di('van', 'También.'); await di('eus', '¿Y si miro sin querer?'); await di('van', 'Caballero.');
      }, usa: {
        async carnet() {
          if (!E.f.reto) { await di('eus', 'Buenas. Carnet número 0001.'); await di('van', 'Hmm. El sello está en regla. Huele a croqueta, pero está en regla.'); await di('van', 'Ahora la prueba oral. Aquí solo miran los que saben refunfuñar.'); await di('eus', 'Señorita, yo refunfuño dormido.'); E.f.reto = 1; }
          await duelo();
        },
        async croquetas() { await di('van', 'No acepto sobornos.'); await di('van', '...¿Son de jamón?'); await di('eus', 'Son para otra ventanilla, maja.'); }, async informe() { await di('van', 'Que se mejore. Pero el carnet.'); }
      } },
      { id: 'cono', n: 'Cono', z: [1510, 420, 60, 70], x: 1520, async hace() { await di('eus', 'Lleva aquí desde antes que la obra. Creo que la obra la pusieron por el cono.'); } },
      { id: 'super', n: 'Súper Ofertón', z: [1780, 246, 108, 226], x: 1834, salida: 'super', hace: () => cambia('super') },
      { id: 'escaparate', n: 'Ofertas', z: [1610, 250, 152, 170], x: 1690, async hace() { await di('eus', '3x2. O sea, que uno te lo cobran dos veces en otro sitio.'); } },
      { id: 'ambu', n: 'Ambulatorio', z: [1994, 236, 136, 236], x: 2060, salida: 'ambu', hace: () => cambia('ambu') }
    ]
  },

  hogar: {
    entra: { plaza: 130, inicio: 400 },
    puntos: [
      { id: 'salir', n: 'Volver a la plaza', z: [30, 180, 136, 290], x: 110, salida: 'plaza', hace: () => cambia('plaza') },
      { id: 'paraguero', n: 'Paragüero', z: [198, 280, 74, 176], x: 236, async hace() {
        if (E.f.baston) return di('eus', 'Queda un paraguas de Puri. Lleva perdido desde la boda de mi sobrina. La primera.');
        E.f.baston = 1; await di('eus', '¡Mi bastón! Medio año buscándolo. Le eché la culpa al fontanero.'); da('baston');
      } },
      { id: 'azucar', n: 'Azucarillos', z: [470, 260, 88, 52], x: 510, async hace() {
        const n = E.f.azucar = (E.f.azucar || 0) + 1; suena('coge');
        if (n < 5) return di('eus', ['', 'Uno para el café.', 'Otro, por si acaso.', 'Este para Puri.', 'Este para la nevera del pueblo.'][n]);
        if (n === 5) { await di('eus', 'Y este porque es gratis.'); return logro('azucar'); }
        await di('eus', `${n}. En casa tenemos una habitación solo para esto.`);
      } },
      { id: 'bar', n: 'Cafetera', z: [316, 220, 124, 92], x: 380, async hace() { await di('eus', 'Descafeinado de sobre, con leche templada, en vaso y con la sacarina aparte.'); await di('eus', 'El camarero pidió el traslado.'); } },
      { id: 'tablon', n: 'Tablón', z: [670, 56, 180, 132], x: 740, async hace() { await di('eus', '«Premio: jamón*». El asterisco dice que es la foto de un jamón.'); } },
      { id: 'cuadro', n: 'Cuadro torcido', z: [886, 66, 150, 116], x: 1070, async hace() {
        if (E.f.cuadro) return di('eus', 'Recto. Ya puedo dormir.');
        await di('eus', 'Está torcido. No puedo mirarlo. No puedo NO mirarlo.'); await di('eus', FRASE.recto[1]); E.f.cuadro = 1; suena('coge'); await di('eus', 'Ahí. Ya puede seguir girando el mundo.'); frase('recto'); logro('cuadro');
      } },
      { id: 'anselmo', n: 'Anselmo', gente: 'ans', px: 776, py: 516, dir: 1, sienta: 1, x: 660, async hace() { await di('ans', 'Zzz... paso... zzz...'); await di('eus', 'Lleva dormido desde el martes. Y va ganando.'); } },
      { id: 'her', n: 'Herminia', gente: 'her', px: 1004, py: 516, dir: -1, sienta: 1, x: 1104, async hace() {
        if (!E.frases.includes('acueducto')) { await di('her', 'Dicen que en esa obra el hormigón lo calcula un ordenador.'); await di('eus', '¡Un ordenador!'); await di('her', FRASE.acueducto[1]); await di('eus', 'Esa me la apunto.'); return frase('acueducto'); }
        const k = await elige(['¿Quién va ganando?', '¿Cómo se convence a Don Hilario?', '¿Me enseñas a discutir?']);
        if (k === 0) { await di('her', 'Anselmo. No hay quien lo pille: no se le mueve ni una ceja.'); }
        if (k === 1) { await di('her', 'Con papeles no. Con croquetas.'); }
        if (k === 2) { await di('her', 'Fácil. Escucha lo que dicen, y di otra cosa.'); await di('eus', 'Eso ya lo hago en casa.'); await di('her', 'Pues ya eres profesional.'); }
      }, usa: { async croquetas() { await di('her', 'Dame una y no se lo digo a Puri.'); await di('eus', 'Están contadas, Herminia. CONTADAS.'); } } },
      { id: 'hil', n: 'Don Hilario', gente: 'hil', px: 1330, py: 498, dir: -1, tras: 1, x: 1090, async hace() {
        if (E.f.carnetDado) return di('hil', 'Su expediente está cerrado. No me lo abra, que me ha costado mucho.');
        if (!E.f.hilario) {
          await di('eus', 'Buenas. Vengo a por el Carnet de Mirador.'); await di('hil', 'Impreso 3-B. Por triplicado.'); await di('hil', 'Un informe médico que justifique la necesidad de mirar.'); await di('hil', 'Una silla plegable, que luego se me cansan. Y el aval de otro jubilado.');
          await di('eus', '¿Y una foto?'); await di('hil', 'La foto ya la tenemos. Es de cuando se durmió en la excursión.'); E.f.hilario = 1; trienios(3); return;
        }
        if (E.f.papeles) { if (tiene('croquetas')) return usar(this, 'croquetas'); return di('hil', 'Cerrado por merienda. Y aún no he merendado, así que calcule.'); }
        const falta = []; if (!tiene('informe')) falta.push('el informe médico'); if (!tiene('silla') || !E.f.pagado) falta.push('la silla'); if (!tiene('aval')) falta.push('el aval');
        if (falta.length) return di('hil', `Le falta ${falta.join(' y ')}. Y paciencia, pero eso no se tramita aquí.`);
        await di('hil', 'Informe... silla... aval con aceituna... Está todo.'); await di('eus', '¡Por fin!'); await di('hil', 'Pero son las cinco y un minuto. Cerrado por merienda.'); await di('eus', '¿Y cuándo abre?'); await di('hil', 'Cuando meriende. Y no tengo nada para merendar.'); quita('informe'); quita('aval'); E.f.papeles = 1; trienios(3);
        if (tiene('croquetas')) await di('eus', '(Qué casualidad. Llevo un táper encima.)');
      }, usa: {
        async croquetas() {
          if (!E.f.papeles) return di('hil', 'No intente sobornarme antes de tiempo. Primero, los papeles.');
          quita('croquetas'); await di('hil', '...¿Son de la Puri?'); await di('eus', 'De jamón.'); await di('hil', 'Mmmf. Mmmmf. Aprobado.'); suena('sello'); E.f.carnetDado = 1; await espera(300); da('carnet'); await di('hil', 'Carnet número 0001. Mire con responsabilidad.'); await di('eus', 'Y me devuelve el táper, que si no no vuelvo a casa.'); trienios(4);
        },
        async informe() { return this_hil(); }, async silla() { return this_hil(); }, async aval() { return this_hil(); }
      } }
    ]
  },

  super: {
    entra: { plaza: 130, inicio: 400 },
    puntos: [
      { id: 'salir', n: 'Volver a la plaza', z: [28, 180, 134, 290], x: 110, salida: 'plaza', async hace(destino = 'plaza') {
        if (sinPagar()) {
          await di('yol', '¡Señor! ¡Eso hay que pagarlo!');
          if (await elige(['Lo dejo en su sitio y luego vuelvo.', 'Solo miraba si la puerta funcionaba.']) === 1) return;
          dejaCompra(); await di('eus', 'Ya está. Mejor colocado que antes, por cierto.');
        }
        await cambia(destino);
      } },
      { id: 'fruta', n: 'Fruta', z: [196, 262, 250, 120], x: 320, async hace() {
        const n = E.f.fruta = (E.f.fruta || 0) + 1; suena('coge');
        if (n === 1) return di('eus', 'Este melón... toc, toc... está verde.'); if (n === 2) return di('eus', 'Este tomate... está blando. Ahora.');
        await di('eus', 'Pues no me llevo nada. Pero ya están todos revisados.'); logro('fruta');
      } },
      { id: 'pan', n: 'Pan', z: [486, 190, 180, 262], x: 570, async hace() {
        if (E.f.pan) return di('eus', 'Ya tengo pan. Con una barra discutimos lo justo.');
        await di('eus', 'Una bien tostada. No, esa no. Esa. La de detrás. No, la otra.'); E.f.pan = 1; da('pan');
      } },
      { id: 'aceite', n: 'Aceite de oliva', z: [712, 190, 214, 262], x: 820, async hace() {
        await di('eus', '¿Nueve con noventa y cinco? ¿Con quién hay que hablar aquí?'); await di('eus', FRASE.pesetas[1]); frase('pesetas');
      } },
      { id: 'silla', n: 'Silla plegable', z: [1060, 90, 160, 90], x: 1090, async hace() {
        if (E.f.silla) return di('eus', 'Era la última. Que se fastidien.');
        await di('eus', 'Una silla plegable. Allí arriba, donde solo llegan los nietos.'); if (tiene('baston')) await di('eus', 'Necesitaría algo largo. Con gancho. Que llevara encima.'); else await di('eus', 'Con mi bastón la engancharía. Pero me lo dejé en el paragüero del Hogar del Jubilado.');
      }, usa: { async baston() { if (E.f.silla) return di('eus', 'Ya la bajé.'); await di('eus', 'Un poquito más... ahí... ¡enganchada!'); E.f.silla = 1; suena('golpe'); da('silla'); await di('eus', 'Dos hernias, pero ha merecido la pena.'); if (!E.f.hernias) { E.f.hernias = 1; trienios(3); } } } },
      { id: 'pasillo', n: 'Caprichos', z: [966, 206, 262, 244], x: 1050, async hace() { await di('eus', 'Venía a por pan y me iría con un soldador y seis gnomos. Así funciona el pasillo.'); } },
      { id: 'caja', n: 'Yoli, la cajera', gente: 'yol', px: 1378, py: 496, dir: -1, tras: 1, x: 1150, async hace() {
        if (E.f.pagado) {
          const k = await elige(['Colarme otra vez, por deporte.', 'Pagar otra vez, que me quedó calderilla.', 'Que tenga buen día.']);
          if (k === 0) return colarse(); if (k === 1) return calderilla(); return di('yol', 'Igualmente. ¿Tiene tarjeta del súper?');
        }
        if (!tiene('silla') && !tiene('pan')) return di('yol', '¿Tiene tarjeta del súper?');
        if (!tiene('silla')) { await di('eus', 'No voy a hacer la cola dos veces. Primero la silla.'); return E.f.baston ? 0 : di('eus', 'Y para bajarla me hace falta el bastón. Me lo dejé en el paragüero del Hogar.'); }
        if (!tiene('pan')) return di('eus', 'Si vuelvo sin pan, duermo en la silla. Primero el pan.');
        await di('eus', 'Hay cuatro personas delante. Y yo solo llevo dos cositas...'); await colarse(); await di('yol', 'Son siete con ochenta y siete.'); await di('eus', 'Espere, que se lo doy justo.'); await calderilla(); E.f.pagado = 1; trienios(3); guarda();
      } }
    ]
  },

  ambu: {
    entra: { plaza: 130, inicio: 400 },
    puntos: [
      { id: 'salir', n: 'Volver a la plaza', z: [28, 180, 134, 290], x: 110, salida: 'plaza', hace: () => cambia('plaza') },
      { id: 'maquina', n: 'Máquina de turnos', z: [200, 246, 78, 206], x: 240, async hace() { await di('eus', 'A ver... El 87.'); await di('eus', 'Y van por el 12. Yo a los 87 quería llegar, pero no así.'); } },
      { id: 'cartel', n: 'Cartel', z: [328, 66, 124, 156], x: 400, async hace() { await di('eus', '«Camine 30 minutos al día». Con lo que tardo en llegar al baño, ya voy sobrado.'); } },
      { id: 'pantalla', n: 'Pantalla', z: [538, 36, 224, 114], x: 640, async hace() { await di('eus', E.f.turno ? '¡El 13! Soy yo. Bueno, era la paloma.' : 'El 12. El pobre 12 ya ha merendado ahí dentro.'); } },
      { id: 'revistas', n: 'Revistas', z: [490, 376, 150, 76], x: 560, async hace() { await di('eus', 'Una revista de 2009. Se casa una pareja que ya se ha divorciado dos veces.'); await di('eus', 'Y alguien ha hecho el crucigrama a boli. Mal.'); logro('revista'); } },
      { id: 'rem', n: 'Remedios', gente: 'rem', px: 834, py: 510, dir: -1, sienta: 1, x: 676, async hace() {
        if (!E.f.remedios) {
          await di('eus', '¿Quién es el último?'); await di('rem', 'Yo. Y la primera. Y la que manda aquí.'); await di('eus', 'Si es solo...'); await di('rem', FRASE.pregunta[1]); await di('rem', 'Esa la inventé yo, joven.'); frase('pregunta');
          await di('rem', 'Además no estoy de humor. Se me ha caído un botón de la rebeca. Así no se puede recibir.'); E.f.remedios = 1; return;
        }
        if (!E.f.boton) { await di('rem', 'Sin mi botón, aquí no pasa ni el médico.'); return; }
        if (tiene('turno13')) return usar(this, 'turno13');
        await di('rem', E.f.turno ? 'Pasa, pasa. Y cuéntamelo todo al salir.' : 'Consígueme el número 13 y pasas. Se lo llevó volando una paloma muy seria.');
      }, usa: {
        async costurero() {
          if (E.f.boton) return di('rem', 'Ya está cosido. Tienes manos de costurera.'); E.f.remedios = 1; await di('eus', 'Catorce botones traigo. Elija.'); await di('rem', 'Ese. El nacarado. Qué gusto.'); suena('coge'); E.f.boton = 1; GENTE.rem.cosido = 1; quita('costurero'); logro('boton');
          if (!E.frases.includes('pregunta')) { await di('rem', 'Y toma un truco. Cuando no te atiendan, di: «' + FRASE.pregunta[1] + '»'); frase('pregunta'); }
          await di('rem', 'Me has caído bien. Traes el número 13 y pasas tú. El 13 se lo llevó una paloma.');
        },
        async turno13() { if (!E.f.boton) return di('rem', 'Muy bien. Pero sin mi botón aquí no se mueve nadie.'); await di('rem', 'El 13. Pues te toca, hijo.'); quita('turno13'); E.f.turno = 1; suena('turno'); await espera(500); await di('rem', 'Puerta 3. Y no le digas que comes chorizo.'); },
        async croquetas() { await di('rem', 'Con el azúcar no puedo.'); await di('eus', 'Son de jamón.'); await di('rem', 'Entonces dame dos.'); await di('eus', 'Están contadas.'); }
      } },
      { id: 'silencio', n: 'Cartel de silencio', z: [996, 82, 108, 82], x: 1040, async hace() { await di('eus', '¿¡QUÉ PONE AHÍ!? ¡AH, SILENCIO! ¡GRACIAS!'); } },
      { id: 'planta', n: 'Planta', z: [1330, 300, 74, 150], x: 1310, async hace() { await di('eus', 'Es de plástico. Y aun así tiene mala cara.'); } },
      { id: 'consulta', n: 'Consulta 3', z: [1140, 130, 176, 322], x: 1110, async hace() {
        if (E.f.informe) return di('eus', 'Ya tengo diagnóstico. Si entro otra vez, me encuentran algo.');
        if (!E.f.turno) { if (tiene('turno13')) { if (!E.f.boton) return di('rem', '¡Eh, eh! ¡Que aquí la vez la doy yo!'); quita('turno13'); E.f.turno = 1; suena('turno'); await espera(500); } else { await di('rem', '¡Eh! ¡Que hay cola!'); return E.f.vistoCola ? 0 : (E.f.vistoCola = 1, di('eus', 'Qué oído tiene para lo que quiere.')); } }
        E.doc = 1; suena('puerta'); await di('doc', '¿El 13? Pase. Dígame, ¿qué le pasa?');
        for (;;) {
          const k = await elige(['Me duele aquí cuando hago así.', 'Venía a por recetas y, ya que estoy...', 'Llevo tres días sin ver una obra.', 'Usted es muy joven para ser médico.']);
          if (k === 0) { await di('doc', 'Pues no haga así.'); await di('eus', 'Diez años de carrera.'); }
          if (k === 1) { await di('doc', '¿Ya que está, qué?'); await di('eus', 'Nada, nada. Que ya que estoy.'); }
          if (k === 3) { await di('doc', 'Tengo cuarenta y seis años.'); await di('eus', 'Lo que yo decía. Una cría.'); }
          if (k === 2) break;
        }
        await di('doc', '¿Mira los escaparates en reforma? ¿Se para delante de los contenedores?'); await di('eus', '...Ayer estuve veinte minutos viendo aparcar.'); await di('doc', 'Es un cuadro claro: síndrome de abstinencia de zanja.'); await di('eus', '¿Es grave?'); await di('doc', 'Es de lo más normal. Dos horas de obra al día, con el bocadillo.');
        E.f.informe = 1; da('informe'); trienios(4); await di('doc', '¡El siguiente!'); E.doc = 0; suena('puerta');
      } }
    ]
  },

  obra: {
    entra: { plaza: 400, inicio: 400 },
    puntos: [
      { id: 'mirador', n: 'Mirador', z: [870, 220, 560, 230], x: 1000, async hace() { await di('eus', 'Un mirador para ver cómo hacen el mirador. Esto es arquitectura.'); } },
      { id: 'hormigonera', n: 'Hormigonera', z: [110, 290, 130, 160], x: 240, async hace() { await di('eus', 'Le falta agua. No, le sobra. Da igual: algo le pasa.'); } },
      { id: 'van', n: 'Vanessa', gente: 'van', px: 660, py: 520, dir: -1, x: 520, async hace() { await di('van', '¿Qué, Eusebio? ¿Cómo lo ve?'); await di('eus', 'Lento. Lento, pero mal.'); } },
      { id: 'fer', n: 'Fermín', gente: 'fer', px: 236, py: 540, dir: 1, pose: 'atras', x: 330, async hace() { await di('fer', 'Llevo aquí diez minutos y ya soy otra persona.'); } },
      { id: 'her', n: 'Herminia', gente: 'her', px: 130, py: 520, dir: 1, pose: 'jarras', x: 230, async hace() { await di('her', 'He dejado a Anselmo guardando el sitio en la plaza. Dormido, pero guardando.'); } },
      { id: 'volver', n: 'Volver a la plaza', z: [0, 470, 70, 130], x: 40, salida: 'plaza', hace: () => cambia('plaza') }
    ]
  }
};
async function this_hil() { return ESCENA.hogar.puntos.find(p => p.id === 'hil').hace(); }

async function petanca() {
  const gana = await minijuego('petanca');
  if (gana) { await di('fer', '¡Eso ha sido el viento!'); await di('eus', 'Claro, Fermín. El viento.'); logro('petanca'); }
  else { await di('eus', 'La bola estaba descompensada.'); E.f.perdidas = (E.f.perdidas || 0) + 1; }
  if (E.f.aval) return;
  if (gana || E.f.perdidas > 1) { if (!gana) await di('fer', 'Mira, me das tanta pena que te firmo igual.'); E.f.aval = 1; da('aval'); trienios(3); }
  else { await di('fer', 'Cuando quieras la revancha. Yo no me muevo de aquí. No puedo.'); }
}
async function colarse() {
  const n = await minijuego('cola');
  if (n === 0) { await di('eus', 'Ni me han visto. Años de entrenamiento.'); logro('cola'); } else await di('eus', 'Me han visto. Pero a mi edad ya no te dicen nada.');
}
async function calderilla() {
  if (await minijuego('monedas')) { await di('yol', '...Justo. No me lo puedo creer.'); await di('eus', 'Las de un céntimo también son dinero, maja.'); logro('centimo'); }
  else { suena('mal'); await di('cl2', '¡Tenga, ya se lo pago yo, pero váyase!'); await di('eus', 'Qué majo. La juventud no está tan mal.'); }
}
async function duelo() {
  const r = await minijuego('duelo');
  if (r === null) { await di('van', 'Muy flojo. Ande a que le dé el aire y vuelva.'); return di('eus', 'Me faltan frases. A ver qué oigo por ahí.'); }
  if (r === 0) logro('duelo');
  if (E.f.fin) return di('van', 'No hay manera con usted.');
  await di('van', '...Vale. Me rindo. Es usted peor que mi abuelo.'); await di('eus', 'Dele recuerdos.'); await di('van', 'Pase. Y sin tocar nada.'); quita('carnet'); trienios(6);
  await cambia('obra'); await camina(520); await di('eus', 'Huele a cemento fresco... Qué bonito es todo.'); await di('eus', '¿Y esto qué va a ser?'); await enfoca(1150); await di('van', 'Un mirador. Para que los jubilados vean las obras sin molestar.'); await di('eus', '¿Y qué obra se ve desde el mirador?'); await di('van', 'Esta.');
  await di('eus', 'Pero esta se acaba en cuanto acaben el mirador.'); await espera(900); await di('van', '...'); await di('van', 'Jefe, tenemos un problema de concepto.'); await di('fer', 'Pues habrá que hacer otro enfrente. Para ver cómo arreglan este.'); await di('eus', 'Por fin alguien con estudios.'); await di('van', 'Eso nos llevaría... hasta marzo.'); await di('eus', '¿De qué año, maja?');
  E.f.fin = 1; guarda(); suena('fanfarria'); await espera(700); await final();
}
async function prologo() {
  await espera(500); await di('eus', 'Las seis y media de la mañana. Se me han pegado las sábanas.'); await di('puri', 'Llevas despierto desde las cuatro.'); await di('eus', 'Pero en la cama. Eso no cuenta.'); await di('puri', 'Ven aquí, que te mando un recado.');
}

// Las zonas táctiles salen del propio modelado: así coinciden siempre con el dibujo
for (const e in ESCENA) for (const p of ESCENA[e].puntos) { const z = ZONAS[e]?.[p.id]; if (z && !p.gente && p.id !== 'pantalla') p.z = z; }
ESCENA.ambu.puntos.find(p => p.id === 'pantalla').z = [528, 34, 244, 124];
