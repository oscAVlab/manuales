# Ableton Live Script (maschine mk3): guía de uso

Esta guía explica qué hace cada botón de la Maschine MK3 cuando controla Ableton Live con osc[AV]lab.
Para instalar o actualizar, mira [INSTALAR.md](INSTALAR.md). Para entender cómo funciona por dentro, mira [COMO-FUNCIONA.md](COMO-FUNCIONA.md).

## Las pantallas (v0.16)

> Desde v0.17 todo se ha probado solo en simulación, aún no con la MK3 real. Lo nuevo de v0.26 a v0.34 está en **Novedades**; el orden de botones y knobs de v0.24-v0.25, en **Mapa de controles**.

Cada pantalla puede tener **su propio modo**, o un modo puede ocupar **las dos**.

```
 ┌──────────── pantalla izquierda ────────────┬──────────── pantalla derecha ─────────────┐
 │ [1] [2] [∧∨] [3] [4]  acciones de su modo  │ [5] [6] [7] [8]  acciones de su modo      │
 │ ARRANGEMENT   knobs 1-4                     │ CLIP   knobs 1-4              PADS: modo  │
 │                                             │                                           │
 │        vista del modo de la izquierda       │       vista del modo de la derecha        │
 │                                             │                                           │
 │ knob 1   knob 2   knob 3   knob 4           │ knob 5   knob 6   knob 7   knob 8         │
 └─────────────────────────────────────────────┴───────────────────────────────────────────┘
```

- La **barra fina** bajo los botones dice el modo de cada pantalla. La pantalla elegida va en naranja.
  Con un modo en las dos, dice "las dos pantallas".
- **Pantalla partida**: los botones 1-4 y los knobs 1-4 son de la izquierda; los botones 5-8 y los knobs 5-8,
  de la derecha. Si el modo tiene 8 knobs, el cuarto botón de esa pantalla (**KNOBS 5-8** o **PISTAS 5-8**)
  cambia qué 4 se ven.
- **Un modo en las dos**: 8 botones y 8 knobs para ese modo.
- Nada cruza el hueco del medio: los textos y avisos van cada uno en su pantalla.
- Arriba al centro de la izquierda va la **marca osc[AV]lab** en mini (corchetes + onda). El color de acento es el turquesa de la marca (#00B3A4).

### Elegir pantalla y modo

![ARRANGEMENT a la izquierda, CLIP a la derecha](preview/preview-v016-arrange-clip.png)
![SESSION y MIXER](preview/preview-v016-session-mixer.png)

| Botones | Qué hace |
|---|---|
| **SHIFT + FLECHA IZQ / DER** (las de las pantallas) | Elegir la pantalla izquierda o derecha. Si estaba un modo en las dos, las parte. |
| SHIFT + flecha de la pantalla que **ya** está elegida | Su modo pasa a ocupar las dos. |
| **Botón de modo** (MIXER, CHANNEL, BROWSER, FILE, PATTERN, PERFORM, ARRANGER, PAD MODE, SCENE…) | Pone ese modo directamente, sin SHIFT. Si ya estás en ese modo, el segundo click **solo cambia de vista** (v0.23, tabla de abajo); nunca hace acciones. |
| SHIFT + botón de modo | Igual que antes: otra vez el mismo = ese modo en las dos pantallas (o las vuelve a partir). |
| Mantener **SHIFT** | La pantalla derecha muestra la chuleta. |

Los **botones de encima de las pantallas (1-8)** nunca cambian de modo: son siempre acciones del modo.
**LOCK** solo = pads SNAP; **SHIFT + LOCK** = Track lock. **KEYBOARD** tocado y soltado = pads NOTAS (mantenido = página de escala).

## Modos de pantalla

| SHIFT + | Modo | Qué ves | Knobs 1-4 | Knobs 5-8 |
|---|---|---|---|---|
| ARRANGER | SESSION ↔ ARRANGEMENT | Clips de sesión, o el Arrangement con sus clips | Sesión: volumen de las pistas. Arrangement: MOVER, ZOOM, LOOP POS, LOOP LARGO | Arrangement: VOL y PAN de la pista elegida, TEMPO |
| PATTERN / SAMPLING | CLIP | El clip elegido: piano roll si es MIDI, onda real si es audio | MIDI: MOVER, ZOOM, TONO, TRANSPONER. Audio: START, END, LOOP POS, LOOP LARGO | MIDI: LOOP POS, LOOP LARGO, VELOCITY, START. Audio: WARP (modo), SEMITONOS, CENTS, GAIN |
| MIXER | MIXER | Canales con faders, vúmetros, M/S/R y envíos | Volumen / PAN / SEND / TRACK de las pistas | (las otras 4 pistas) |
| CHANNEL / PLUG-IN | DEVICE | Curva del EQ, compresor, plugin o parámetros | Parámetros 1-4 | Parámetros 5-8 |
| PERFORM | PERFORM | 16 efectos de master en los pads | — | — |
| STEP | STEP SEQ | Secuenciador de 16 pasos | (como siempre) | |

Los knobs del clip de audio son los del modo Clip de Arsenal (start, end, loop, warp, semitonos, cents, gain).

### Segundo click en un botón de modo = otra vista (v0.23)

| Botón | En qué modo | Segundo click |
|---|---|---|
| ARRANGER | cualquiera | Sesión ↔ Arrangement |
| PATTERN / SAMPLING | CLIP | Notas u onda ↔ **envolventes** del clip (encoder = cuál) |
| CHANNEL / PLUG-IN | DEVICE | Plugin: parámetros ↔ su ventana. Nativo: dibujo ↔ panel de parámetros |
| MIXER | MIXER | Siguiente página (VOL → PAN → SEND → TRACK) |
| VARIATION | pads de clip | CHROMATIC → CHOP → LOOP → SCRUB → POLY |
| SCENE / STEP / MACRO | sus pads | siguiente variante (CLIPS → SPLIT → PISTAS; STEP → MELODIC; X/Y → PRESETS) |
| PAD MODE, KEYBOARD, PITCH, VOLUME, NOTES, LOCK | sus pads | volver a CLIPS |

Las acciones que antes estaban aquí van en su botón: **SHIFT + RESTART = LOOP** (clip o arrangement),
**SHIFT + FOLLOW = GRID** del clip, FOLLOW = seguir (en Arrangement, la pantalla), y ON/OFF, WARP, JAM y
"+ FX MASTER" en los botones de pantalla. Todos los botones encienden su LED: tenue = tiene función, fuerte = activo.
Mapa completo de la v0.24 (botones en sitio fijo, encoder = elegir, strip AUTO, modo momentáneo, funciones impresas con SHIFT): `docs/MAPA-CONTROLES.md`.

### Botones de arriba (1-8) por modo

| Modo | Botones (en media pantalla se ven los 3 primeros + KNOBS 5-8) |
|---|---|
| SESSION | ^ ESCENAS, ESCENAS v, < PISTAS, PISTAS >, LANZAR ESC, PARAR TODO, DUPLICAR ESC, + ESCENA |
| ARRANGEMENT | < LOCATOR, LOCATOR >, + LOCATOR, LOOP, FOLLOW, ABRIR CLIP, ZOOM -, ZOOM + |
| CLIP MIDI | LOOP, QUANT 1/16, DOBLAR, MITAD, VER TODO, JAM: PISTA/TODO, TONO 0 |
| CLIP audio | LOOP, WARP, DOBLAR, MITAD, CROP, JAM: PISTA/TODO, TONO 0 |
| MIXER | página, TODAS / MIS PISTAS, < PISTAS, PISTAS > |
| DEVICE | < DEVICE, DEVICE >, < PAG / PAG > (o PAG n/m y VER GUI en plugins), ON / OFF |
| STEP | < PAG, PAG >, NUEVO CLIP, LIMPIAR FILA |
| PERFORM | + FX MASTER |

### SESSION
- Con los pads en CLIPS, los 16 pads lanzan los clips de 4 pistas × 4 escenas, y **SHIFT + pad** lanza la escena.
- En media pantalla se ven 4 pistas; **PISTAS 5-8** enseña las otras 4.

### ARRANGEMENT

![ARRANGEMENT](preview/preview-arrangement.png)
- **Pantalla**: 8 pistas en carriles con sus clips: onda real en los de audio, notas en los MIDI. Arriba la regla con
  compases, locators (amarillo) y el loop (azul). La línea azul es el cabezal.
- **Encoder**: girar = moverse · SHIFT + girar = zoom · pulsar = abrir el clip bajo el cabezal (se abre en la otra
  pantalla, en modo CLIP).
- **Pads** (se ponen solos en ARRANGEMENT): 16 trozos de lo que ves. Pad = saltar ahí; dos pads = loop entre ellos.
- Con play y FOLLOW, la vista sigue al cabezal; al moverla deja de seguir (ARRANGER sin SHIFT lo reactiva).

### CLIP

![CLIP MIDI](preview/preview-v016-clip-midi.png)
- **MIDI (SHIFT + PATTERN)**: piano roll con teclado. Sin tocar nada se ve el clip entero. MOVER y ZOOM cambian
  la ventana de tiempo y TONO las 24 notas que se ven; VER TODO vuelve al clip entero. Si hay notas fuera de la
  vista, una flecha dice cuántas.
- **Audio (SHIFT + SAMPLING)**: la onda real del archivo, con loop, start (verde), warp markers (amarillo) y cabezal.
- **Pads CHROMATIC** (se ponen solos al abrir el clip, como el Chromatic de Arsenal): transponen el clip,
  **sea audio o MIDI**. Fila de arriba sube (pad 9 = tono original, pad 16 = +7), filas de abajo bajan
  (pad 8 = −1 … pad 1 = −8). El encoder cambia de octava. Si el clip no suena, el pad lo lanza.
  En MIDI no hace falta poner un Pitch (Arsenal sí lo pedía): se mueven las notas y TONO 0 las devuelve.
  Un cuadrito en la pantalla muestra los 16 pads y el tono actual.
- **VARIATION** (sin SHIFT) pasa a CHOP, LOOP y SCRUB sobre el mismo clip.
- **Rejilla y reproducción (v0.22)**: el botón **GRID** cambia la rejilla del clip *en Live* (1/16, 1/8, 1/4, 1/2,
  1 compás, 1/32, 1/16T, 1/8T). START, END y LOOP POS se mueven de línea en línea de esa rejilla y, si el loop
  estaba fuera de ella, el primer giro lo encaja. La onda y el piano roll dibujan la rejilla (números = compases).
  Mientras suena, lo ya reproducido de la vuelta se ve más claro, el cabezal lleva un triángulo y abajo a la
  izquierda sale la posición (compás.tiempo.semicorchea). En MIDI, SAMPLING cuantiza a la rejilla del clip.

### MIXER
- **TRACK** muestra la pista elegida como un canal grande, con volumen, pan y todos sus envíos.
- **TODAS / MIS PISTAS**: tu consola personal (canales elegidos en la web del puente, se guardan en el set).
- Las pistas separadoras (`=====`, `-----`, etc.) se saltan solas.

### DEVICE

![Plugin](preview/preview-v0212-plugin.png)
![Auto Filter](preview/preview-v0212-autofilter.png)
- **EQ Eight**: la curva con el RTA real (si pusiste el device Tap). Con las dos pantallas, la derecha muestra la
  tabla de las 8 bandas; en media pantalla solo la curva. El knob 1 elige la banda.
- **Compressor / Glue**: curva de transferencia con la reducción de ganancia real y el historial. En media
  pantalla, la curva y la GR en número.
- **VST / AU**: automapeo en páginas con nombre. Ver abajo.
- **Racks (v0.21.3)**: la página 1 son los macros 1-8 en su orden (aunque tengan nombre propio) y la 2 los 9-16, solo
  hasta los macros visibles. ENTRAR = primer device de la cadena; SALIR RACK = volver al rack. Encima de las pestañas
  sale la ruta "Rack > Cadena". Los devices dentro de racks se dibujan igual que sueltos.
- **Dibujos (v0.21.3)**: además de filtro, saturación, reverb, delay, utility y chorus/phaser: EQ Three y Channel EQ
  (misma escala que EQ Eight), Gate y Limiter (curva de transferencia), Redux/Vinyl/Erosion (onda en escalones),
  Auto Pan/Tremolo (LFO izquierda-derecha), Grain Delay/Beat Repeat (como delay) e instrumentos (Operator, Wavetable,
  Drift, Analog, Meld…: envolvente ADSR + filtro).
- **Audio en vivo (v0.22)**: todos los dibujos llevan a la derecha un medidor con el nivel de la pista y, en
  saturación, gate y limiter, un punto que se mueve sobre la curva con ese nivel. Si la pista tiene un
  **osc[AV]lab Tap**, se ve además el espectro real (detrás de la curva en filtros y EQs, abajo en el resto) y el
  RTA del EQ Eight se mueve. **+ TAP** carga el Tap después del device elegido y le pone el rol (RTA, o POST en
  compresores). Necesita `oscAVlab Tap.amxd` dentro de tu User Library.
- **Curva de EQ (v0.21.3)**: misma escala que Live (±15 dB, 10 Hz-22 kHz) y los shelves con la misma pendiente.

### Drum Rack (v0.18)

![Drum Rack](preview/preview-v018-drumrack.png)

Si eliges un **Drum Rack** en DEVICE, la pantalla izquierda muestra los 16 pads con nombre y color (pad 1 abajo a la izquierda) y la derecha el pad elegido.

- En pads DRUMS, **tocar un pad lo elige** en Live. Los pads siguen el banco del Drum Rack; el encoder mueve el banco.
- **MUTE + pad** = mute de ese pad. **SOLO + pad** = solo. Botones UNMUTE TODO / UNSOLO TODO.
- Knobs página **MIX**: volumen, pan, envíos A-D, nota de salida y choke del pad. Página **PARAMS** (botón 3): los 8 primeros parámetros del device del pad.
- **NOTE AUTO** (mantén FIXED VEL, knob 4): al cambiar de pista, los pads pasan solos a DRUMS si tiene Drum Rack o a NOTAS si no.

### Simpler (v0.18)

![Simpler](preview/preview-v018-simpler.png)

Con un **Simpler** elegido se ve su onda con start (verde), end (rojo) y slices (amarillo). Knobs: START, END, MODO (classic / 1-shot / slicing), en slicing SLICE POR, SENSIB y SLICE PLAY (si no, VOCES, RETRIGGER y GAIN), WARP y WARP MODO. Botones: CROP, REVERSE, + SLICE y SLICES RESET (o WARP x2 / WARP /2).

### Plugins (VST/AU)
- **Automapeo**: los parámetros se agrupan solos en páginas con nombre.
- **Aprender**: toca un parámetro del plugin con el ratón en Live y luego **SHIFT + gira un knob**. Se guarda en `maps/<plugin>.json`.
- **VER GUI** (o PLUG-IN sin SHIFT): la ventana real del plugin en su pantalla.
- **SHIFT + encoder**: preset anterior o siguiente.

### PERFORM

![DEVICE y PERFORM](preview/preview-v016-device-perform.png)
16 efectos momentáneos en el master (FILTRO, ECO, REPEAT, REVERB, CRUSH, KILL LOW/MID/HIGH, TUNEL…).
La presión del pad es la intensidad; al soltar todo vuelve. La touch strip barre el filtro. Si PERFORM está en
alguna pantalla, los pads son los efectos.

## Modos de pads (SHIFT + botón)

| SHIFT + | Pads | Qué hacen |
|---|---|---|
| PAD MODE | DRUMS | Batería desde C1 (36). Velocity por presión. El encoder cambia de banco. |
| KEYBOARD | NOTAS | Teclado en escala, cada fila sube una cuarta. CHORDS cambia la escala, el encoder la octava. |
| SCENE | CLIPS | Lanzar clips (4 × 4). |
| STEP | STEP → MELODIC | 1ª vez: secuenciador de 16 pasos de un tono. 2ª vez: **MELODIC** (pads 9-16 = 8 pasos, pads 1-8 = notas de la escala; mantén un paso y toca notas = acorde en ese paso). 3ª vez = salir. |
| FIXED VEL | 16 LEVELS | Los 16 pads tocan la última nota con 16 velocities distintas. |
| PITCH | JAM | Transpone en la escala elegida. El pad 1 es el original. |
| VARIATION | CHROMATIC | Transponer por semitonos (ver CLIP). Sin SHIFT: CHOP → LOOP → SCRUB. |
| LOCK | SNAP | Fotos de qué clip suena en cada pista. |
| MACRO | X/Y | Pad X/Y: X mueve lo del knob 1, Y lo del knob 2. |
| VOLUME | METERS | Vúmetros de 4 pistas; tocar una fila pone su volumen. |
| NOTES | NOTE CAPTURE | Toca solo las notas que ya tiene el clip MIDI. |

El mismo SHIFT + botón otra vez vuelve a CLIPS. El **pad 1 es el de abajo a la izquierda**, como en Maschine.

**NOTE REPEAT**: si lo mantienes, las notas se repiten al tempo. **SHIFT + NOTE REPEAT** lo deja fijo.

**CHORDS** (en NOTAS y MELODIC): cada pad toca un acorde de la escala (triada, 7ª, 9ª, sus, quintas…). Vuelve a pulsar para cambiar de tipo; hasta "sin acorde".

## MPE y acciones escritas (v0.21)

![Acción escrita en un locator](preview/preview-v021-accion.png)

- **MPE**: mantén FIXED VEL y gira el knob 5. Cada nota va por su propio canal (2-16): la presión de cada pad mueve solo su nota y la touch strip (modo PITCH BEND) dobla solo la última nota (±48 semitonos). En Live, pon la pista en MPE (Live 11+) y un instrumento MPE (Wavetable, Drift, Meld…).
- **Acciones escritas**: escribe acciones entre llaves en el nombre de un locator o de un clip, p. ej. `Drop {tempo 128; mute BASS off; scene 5}`. Lista completa en `docs/ACCIONES.md`.

## Browser, USER y temas (v0.20)

![Browser](preview/preview-v020-browser.png)
![USER](preview/preview-v020-user.png)

- **SHIFT + BROWSER = BROWSER**: el browser de Live. Encoder = moverse (SHIFT = de 8 en 8), pulsar o BROWSER = abrir carpeta / cargar en la pista elegida, encoder izquierda = atrás. Botones: categorías, PREESCUCHA, PARAR, AUTO PREV (preescucha al moverse) y DESHACER. Knob 1 = lista, knob 2 = categoría. (SHIFT + CHANNEL sigue siendo DEVICE.)
- **Devices de Live**: ahora todos salen en páginas con nombre como los plugins, y SHIFT + knob reordena con el último parámetro tocado (se guarda por device).
- **SHIFT + FILE = USER**:
  - **HAZMAP**: SHIFT + knob asigna a ese knob el último parámetro que tocaste con el ratón en Live, de cualquier pista o device. Se guarda en el set.
  - **TODAS**: toca un parámetro (p. ej. la ganancia de la banda 1 del EQ Eight) y pulsa TODAS: el knob k mueve ese parámetro en la pista k de la ventana. LIBRE = volver.
  - **MIDI CC**: knobs = CC 20-27 y pads = notas 36-51 en canal 16 por el puerto "osc[AV]lab MK3", para mapear lo que quieras con el MIDI Map de Live (activa Remote en ese puerto).
  - **TEMA**: MARCA (turquesa), GLOW (color de la pista elegida), MONO.

## Sesión (v0.19)

![Global](preview/preview-v019-global.png)
![Presets en pads](preview/preview-v019-presets.png)

| Qué | Cómo |
|---|---|
| **SESSION SPLIT** | SHIFT + SCENE (2ª vez). Filas 2-4: clips de 4 pistas × 3 escenas. Fila de abajo: mute de cada pista (SOLO / REC mantenido = solo / arm, SHIFT = stop). |
| **PISTAS** | SHIFT + SCENE (3ª vez). Pads 1-8: elegir pista (MUTE / SOLO / REC + pad = toggle). 9 + MIDI, 10 + AUDIO, 11 + RETORNO, 12 MASTER, 13 DUPLICAR, 14 BORRAR (solo con ERASE mantenido), 15-16 < > pistas. |
| **Session Select** | SELECT + pad (CLIPS o SPLIT) elige el clip sin lanzarlo. |
| **CLIP POLY** | VARIATION hasta POLY: cada columna es una pista, cada fila un cuarto de su loop (chop en 4 pistas a la vez). |
| **PRESETS** | SHIFT + MACRO (2ª vez): los pads eligen presets del device (bancos de 16 con el encoder). |
| **NEW** | SHIFT + DUPLICATE: slot vacío listo para grabar (crea escena si hace falta). SHIFT + ERASE: clip MIDI vacío del largo fijo (REC + encoder). |
| **Track lock** | LOCK: DEVICE, Drum Rack y Simpler se quedan en la pista actual aunque elijas otra. LOCK otra vez = soltar. |
| **Master / unmute / unsolo / unarm** | Botones 5-8 en MIXER. |
| **MIXER RETURNS / ROUTING / GLOBAL** | Páginas nuevas del botón 1 en MIXER: volumen y pan de retornos; monitor, crossfade A/B, entrada y salida; tempo, groove, cuantizaciones, último parámetro tocado, crossfader, cue y master. |
| **Cue Snap** | En pads SONG: SELECT + pad de un locator = ese locator dispara la última foto SNAP usada al pasar el cabezal. Otra vez = quitar. |
| **Touch strip** | MOD cambia: PITCH BEND → MOD WHEEL → MOD MUELLE → CROSSFADER → ÚLTIMO PARAM. |

## Botones mantenidos = páginas de ajustes (v0.17)

Mientras **mantienes** uno de estos botones, los 8 knobs cambian a su página y la pantalla lo avisa con un cartel. Si lo pulsas y sueltas sin tocar knobs, hace su acción corta.

| Mantener | Knobs | Toque corto |
|---|---|---|
| NOTE REPEAT | rejilla, swing, gate, **arpegiador** (modo, octavas, gate), hold | repeat como antes |
| SWING | swing del repeat, cuantizar clip (rejilla y %), groove del set, cuantización de lanzamiento y de grabación | cuantiza el clip elegido |
| KEYBOARD | tónica, escala, layout (cuartas, terceras, secuencial…), en escala o cromático, **seguir la escala de Live 12**, acorde, mandar la escala al set | — |
| FIXED VEL | modo de velocity (presión, fija, aleatoria, curvas), valor fijo, rango aleatorio, accent | **ACCENT** on/off (todo a 127) |
| EVENTS | mueve, alarga, cambia velocity o tono de **todas las notas de la página** del secuenciador (o del paso mantenido) | — |

## Editar notas (v0.17)

![Melodic sequencer](preview/preview-v017-melodic.png)
![Split y clip de notas](preview/preview-v017-split-clipnote.png)

- **STEP / MELODIC**: mantén un paso y los knobs pasan a MOVER, LARGO, VELOCITY, PROB, TONO del paso.
- **CLIP MIDI**: botones 7-8 = `< NOTA` / `NOTA >` eligen una nota del piano roll (sale en blanco). Los knobs 5-8 pasan a NOTA POS, LARGO, TONO y VEL. Botón 5 = SOLTAR NOTA.

## SHIFT + pad (funciones globales)

Funciona en todos los modos menos CLIPS. Mientras mantienes SHIFT, la pantalla muestra esta chuleta:

```
 13 SEMITONO -    14 SEMITONO +    15 OCTAVA -       16 OCTAVA +
  9 BORRAR CLIP   10 BORRAR AUTOM. 11 COPIAR CLIP    12 PEGAR CLIP
  5 QUANTIZE       6 QUANTIZE 50%   7 NUDGE <         8 NUDGE >
  1 DESHACER       2 REHACER        3 METRONOMO       4 FOLLOW
```

## Transporte y otros botones

| Botón | Acción |
|---|---|
| PLAY / SHIFT + PLAY | Play / stop |
| STOP / SHIFT + STOP | Stop / parar todos los clips |
| TAP / SHIFT + TAP | Tap tempo / metrónomo |
| FOLLOW | Seguir la canción |
| RESTART | Volver al principio y dar play |
| AUTO | Grabar automatización |
| REC + girar encoder | Elegir el largo fijo (1 a 32 compases) |
| REC + pulsar encoder | Grabar en el slot elegido con ese largo |
| SHIFT + REC | Session Record (overdub) |
| GRUPO A–H | Elegir pista. Con MUTE, SOLO o REC mantenido: mute, solo o arm. SHIFT + grupo: parar la pista. |
| Flechas / encoder | Moverse por pistas y escenas |
| SHIFT + flechas de pantalla | Elegir pantalla (ver arriba) |
| Knob + SHIFT | Ajuste fino |

## Audio real en pantalla: el device osc[AV]lab Tap

Live no le pasa audio a los scripts. Por eso existe el device de Max for Live `m4l/oscAVlab Tap.amxd`: mide el sonido y se lo manda al puente.
- **RTA**: ponlo justo después del EQ Eight y el EQ mostrará el espectro real.
- **PRE COMP**: va antes del compresor, y **POST COMP** después. Con los dos se ve la reducción de ganancia real.
- El audio pasa sin cambios.

## Modo RACK: la MK3 controla osc[AV]lab Rack

Pulsa **SETTINGS** para pasar de Ableton al Rack (y otra vez para volver). Arriba a la derecha de la pantalla sale **RACK**
y todo se pinta en turquesa.

Antes, en el Rack: botón **OSC** > activar, escucha **9000**, manda a **127.0.0.1 : 9011** (es lo que trae por defecto
desde la v1.1 del Rack). Si la MK3 dice "Esperando a osc[AV]lab Rack...", revisa eso.

| Pantalla (botón de arriba) | Knobs | Pads | Botones de la derecha |
|---|---|---|---|
| **CANALES** (también MIXER) | faders (o PAN) de los 8 canales | 1-8 mute · 9-16 solo (buses: BYP) | VOL/PAN · ENTRADAS/BUSES · BYP CANAL · BYPASS ALL |
| **PLUGIN** (también CHANNEL / PLUG-IN) | 8 parámetros de la página | 1-8 elegir plugin · 9-16 bypass | < PLUGIN · PLUGIN > · PAG · VER GUI |
| **MACROS** (también MACRO) | macros master o del canal | 1-8 BOTONES del Rack · 9-16 escenas | MASTER/CANAL · < CANAL · CANAL > |
| **SHOW** (también PERFORM / SCENE) | macros master | escenas (la que suena en blanco) | < CANCIÓN · CANCIÓN > · REC AUTO · TAP |

- **GRUPO A-H**: elegir canal. Con **MUTE**, **SOLO** o **SHIFT** apretado: mute, solo o BYP de ese canal.
- **Encoder**: en PLUGIN cambia de página (con SHIFT, de plugin); en SHOW, de canción; en el resto, de canal.
- **Flechas**: ENTRADAS/BUSES en CANALES, plugin en PLUGIN, canal en MACROS, canción en SHOW.
- **PLAY** = play / stop del SHOW (SHIFT + PLAY = al principio) · **STOP** = parar · **REC** = REC de automatización · **TAP** = tap tempo.
- En **PLUGIN**, la última página (después de los parámetros) son las **8 macros del canal**: así las tienes en los knobs
  mientras ves el plugin o su GUI.
- Si abres un plugin en el Rack con el ratón, la MK3 salta a ese plugin. **VER GUI** abre su ventana en el Rack
  y la copia a la pantalla izquierda (mismo permiso de Grabación de pantalla que con Live).

![RACK PLUGIN](preview/preview-rack-plugin.png)
![RACK MACROS](preview/preview-rack-macros.png)
![RACK SHOW](preview/preview-rack-show.png)

