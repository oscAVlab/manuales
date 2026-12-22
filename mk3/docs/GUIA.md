# osc[AV]lab MK3: guía de uso

Esta guía explica qué hace cada botón de la Maschine MK3 cuando controla Ableton Live con osc[AV]lab.
Para instalar o actualizar, mira [INSTALAR.md](INSTALAR.md). Para entender cómo funciona por dentro, mira [COMO-FUNCIONA.md](COMO-FUNCIONA.md).

## Las pantallas (v0.16)

Cada pantalla puede tener **su propio modo**, o un modo puede ocupar **las dos**.

```
 ┌──────────── pantalla izquierda ────────────┬──────────── pantalla derecha ─────────────┐
 │ [1] [2]   ž   [3] [4]  acciones de su modo  │ [5] [6] [7] [8]  acciones de su modo      │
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
- La **ž** de arriba al centro de la izquierda es la firma.
- v0.16 solo se ha probado en simulación, aún no con la MK3 real.

### Elegir pantalla y modo

![ARRANGEMENT a la izquierda, CLIP a la derecha](preview/preview-v016-arrange-clip.png)
![SESSION y MIXER](preview/preview-v016-session-mixer.png)

| Botones | Qué hace |
|---|---|
| **SHIFT + FLECHA IZQ / DER** (las de las pantallas) | Elegir la pantalla izquierda o derecha. Si estaba un modo en las dos, las parte. |
| SHIFT + flecha de la pantalla que **ya** está elegida | Su modo pasa a ocupar las dos. |
| **SHIFT + botón de modo** | Pone ese modo en la pantalla elegida. Otra vez el mismo = ese modo en las dos (o las vuelve a partir). |
| Mantener **SHIFT** | La pantalla derecha muestra la chuleta de SHIFT + botón. |

**Regla nueva**: cambiar de modo es siempre **SHIFT + botón**. Sin SHIFT, esos botones hacen una acción
**dentro** del modo en el que estás (tabla de abajo).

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

### Botones sin SHIFT = acciones dentro del modo

| Botón | En qué modo | Acción |
|---|---|---|
| ARRANGER | ARRANGEMENT | FOLLOW sí / no |
| ARRANGER | SESSION | Lanzar la escena elegida en Live |
| PATTERN | CLIP / ARRANGEMENT | Loop on / off |
| SAMPLING | CLIP | Audio: warp on / off. MIDI: quantize 1/16 |
| CHANNEL / PLUG-IN | DEVICE | Plugin: ver / quitar la GUI. Otro device: encender / apagar |
| MIXER | MIXER | Siguiente página (VOL → PAN → SEND → TRACK) |
| PERFORM | PERFORM | Añadir al master los FX que faltan |
| VARIATION | pads de clip | CHROMATIC → CHOP → LOOP → SCRUB |
| PITCH | pads JAM / CHROMATIC | Solo la pista elegida ↔ todo lo que suena |
| PAD MODE, KEYBOARD, SCENE, STEP, VOLUME, MACRO, NOTES, LOCK | — | Libres para acciones futuras |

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

### MIXER
- **TRACK** muestra la pista elegida como un canal grande, con volumen, pan y todos sus envíos.
- **TODAS / MIS PISTAS**: tu consola personal (canales elegidos en la web del puente, se guardan en el set).
- Las pistas separadoras (`=====`, `-----`, etc.) se saltan solas.

### DEVICE
- **EQ Eight**: la curva con el RTA real (si pusiste el device Tap). Con las dos pantallas, la derecha muestra la
  tabla de las 8 bandas; en media pantalla solo la curva. El knob 1 elige la banda.
- **Compressor / Glue**: curva de transferencia con la reducción de ganancia real y el historial. En media
  pantalla, la curva y la GR en número.
- **VST / AU**: automapeo en páginas con nombre. Ver abajo.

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
| STEP | STEP | Secuenciador de 16 pasos (pone la pantalla en STEP SEQ). Otra vez = salir. |
| PITCH | JAM | Transpone en la escala elegida. El pad 1 es el original. |
| VARIATION | CHROMATIC | Transponer por semitonos (ver CLIP). Sin SHIFT: CHOP → LOOP → SCRUB. |
| LOCK | SNAP | Fotos de qué clip suena en cada pista. |
| MACRO | X/Y | Pad X/Y: X mueve lo del knob 1, Y lo del knob 2. |
| VOLUME | METERS | Vúmetros de 4 pistas; tocar una fila pone su volumen. |
| NOTES | NOTE CAPTURE | Toca solo las notas que ya tiene el clip MIDI. |

El mismo SHIFT + botón otra vez vuelve a CLIPS. El **pad 1 es el de abajo a la izquierda**, como en Maschine.

**NOTE REPEAT**: si lo mantienes, las notas se repiten al tempo. **SHIFT + NOTE REPEAT** lo deja fijo.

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

