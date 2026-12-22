# osc[AV]lab MK3: guía de uso

Esta guía explica qué hace cada botón de la Maschine MK3 cuando controla Ableton Live con osc[AV]lab.
Para instalar o actualizar, mira [INSTALAR.md](INSTALAR.md). Para entender cómo funciona por dentro, mira [COMO-FUNCIONA.md](COMO-FUNCIONA.md).

## Las pantallas

```
 ┌──────────────── pantalla izquierda ───────────────┬─────────────── pantalla derecha ────────────────┐
 │ [1 SESSION] [2 MIXER]  ž  [3 DEVICE] [4 PERFORM]   │ [5] [6] [7] [8]   (cambian según el modo)         │
 │                                                    │                                                   │
 │                      vista del modo (clips, mezcla, EQ, onda, plugin...)                               │
 │                                                    │                                     PADS: modo    │
 │ knob 1   knob 2   knob 3   knob 4                  │ knob 5   knob 6   knob 7   knob 8                 │
 └────────────────────────────────────────────────────┴───────────────────────────────────────────────────┘
```

- Los **4 botones de arriba a la izquierda** eligen el modo de la pantalla: SESSION, MIXER, DEVICE y PERFORM.
- Los **4 de arriba a la derecha** cambian según lo que estés viendo, y su nombre aparece en la pantalla.
- La **fila de abajo** muestra qué mueve cada uno de los 8 knobs.
- La etiqueta naranja **PADS: …** dice en qué modo están los pads.
- La **ž** de arriba al centro es la firma.

## Modos de pantalla

| Botón | Modo | Qué ves | Knobs |
|---|---|---|---|
| ARRANGER | SESSION | La rejilla de clips de 8 pistas × 8 escenas | Volumen de las 8 pistas |
| MIXER | MIXER | Los canales con faders, vúmetros, M/S/R y envíos | Volumen, PAN, SEND A, B… o TRACK (con el botón 5) |
| CHANNEL / PLUG-IN | DEVICE | El device elegido: curva del EQ, compresor, plugin o parámetros | Parámetros del device |
| PERFORM | PERFORM | 16 efectos de master en los pads | — |
| SAMPLING | CLIP | La onda real del clip de audio o el piano roll del MIDI | Transpose, detune, gain, loop, start, warp |

### SESSION
- Botones 5 a 8: mover la ventana de pistas y de escenas.
- Con los pads en CLIPS, los 16 pads lanzan los clips de 4 pistas × 4 escenas, y **SHIFT + pad** lanza la escena.

### MIXER
- **Botón 5**: recorre VOL → PAN → SEND A → SEND B… → TRACK.
- **TRACK** muestra la pista elegida como un canal grande, con volumen, pan y todos sus envíos.
- **Botón 6**: TODAS / MIS PISTAS. Mis pistas es tu consola personal: eliges los canales en la página web del puente y se guardan dentro del set. Sirve para no ver dummies ni ruteos.
- Las pistas separadoras (las que se llaman `=====`, `-----`, etc.) se saltan solas.

### DEVICE
- **EQ Eight**: la curva va en la pantalla izquierda, con el RTA real si pusiste el device Tap. La derecha muestra la tabla de las 8 bandas. El knob 1 elige la banda.
- **Compressor / Glue**: la curva de transferencia con la reducción de ganancia real y el historial (necesita Tap PRE y POST).
- **VST / AU**: automapeo en páginas con nombre (MACROS, OSC, FILTRO, ENV, LFO/MOD, FX, SALIDA, MAS). Hay más detalle en la sección de plugins.
- Botones 5 y 6: device anterior y siguiente. Botones 7 y 8, o el encoder: cambiar de página.

### Plugins (VST/AU)
- **Automapeo**: los parámetros se agrupan solos en páginas con nombre.
- **Aprender**: toca un parámetro del plugin con el ratón en Live y luego **SHIFT + gira un knob**. Queda asignado y se guarda en `maps/<plugin>.json`.
- **VER GUI** (botón 8, o PLUG-IN otra vez): pone la ventana real del plugin en la pantalla izquierda. Necesita el permiso de Grabación de pantalla y la ventana del plugin abierta; lo explica [INSTALAR.md](INSTALAR.md).
- **SHIFT + encoder**: preset anterior o siguiente del plugin.
- Si un plugin muestra pocos parámetros, usa en Live el botón **Configure** del device.

### PERFORM
16 efectos momentáneos en el master: FILTRO, FILTRO+RESO, ECO, ECO INFINITO, REPEAT 1/4 a 1/32, REVERB, WASH, CRUSH, DOWNSAMPLE, KILL LOW/MID/HIGH y TUNEL.
- Mientras aprietas un pad, la presión es la intensidad del efecto. Al soltarlo todo vuelve a como estaba.
- La touch strip barre el filtro.
- **SHIFT + PERFORM** (o el botón "+ FX MASTER") añade al master los devices que hacen falta, apagados.

### CLIP (botón SAMPLING)
- Clip de audio: la onda real, leída del archivo en el disco. Se ve el loop, el start (verde), los warp markers (amarillo) y el cabezal (azul).
- Clip MIDI: un mini piano roll.
- Botones: DOBLAR (duplica el loop), MITAD, CROP (audio) o QUANT 1/16 (MIDI), JAM: PISTA / TODO.
- **DUPLICATE** también dobla el loop.

## Modos de pads

| Botón | Pads | Qué hacen |
|---|---|---|
| PAD MODE | DRUMS | Batería desde C1 (36). Velocity por presión y aftertouch. El encoder cambia de banco. También toca los slices de Simpler. |
| KEYBOARD | NOTAS | Teclado en escala, cada fila sube una cuarta. CHORDS cambia la escala, el encoder la octava y SHIFT + encoder la tónica. La strip hace pitch bend. |
| SCENE | CLIPS | Lanzar clips (4 × 4). |
| STEP | STEP | Secuenciador de 16 pasos sobre el clip MIDI elegido, con euclideano, probabilidad y gate. |
| PITCH | JAM | Transpone el clip que suena, en la escala elegida. El pad 1 es el original. |
| VARIATION | CHOP → LOOP → SCRUB | CHOP arranca desde 1/16 del loop. LOOP es un loop roll mientras mantienes el pad, y el encoder elige el tamaño. SCRUB repite desde ese punto. |
| LOCK | SNAP | Fotos de qué clip suena en cada pista: pad vacío = guardar, pad lleno = volver a esa foto, ERASE + pad = borrar. |
| MACRO | X/Y | Pad X/Y continuo según la presión. X mueve lo del knob 1 e Y lo del knob 2. |
| VOLUME | METERS | Vúmetros de 4 pistas. Al tocar una fila pones su volumen. |
| NOTES | NOTE CAPTURE | Toca solo las notas que ya tiene el clip MIDI. |
| PATTERN | ARRANGEMENT | Las dos pantallas muestran el Arrangement (ver abajo). Los 16 pads son 16 trozos de lo que ves: pad = llevar el cabezal ahí; mantener un pad y apretar otro = loop entre los dos. |
| SHIFT + PATTERN | SONG | Locators del Arrangement: pad con locator = saltar, pad libre = crear uno, ERASE + pad = borrar. El encoder mueve por compases. |

El **pad 1 es el de abajo a la izquierda** y el 16 el de arriba a la derecha, como en Maschine.

**NOTE REPEAT**: si lo mantienes, las notas se repiten al tempo. **SHIFT + NOTE REPEAT** lo deja fijo. En ese modo la touch strip elige la velocidad.

## ARRANGEMENT (botón PATTERN)

![ARRANGEMENT](preview/preview-arrangement.png)

- **Pantallas**: 8 pistas (las mismas de SESSION/MIXER) en carriles con sus clips del Arrangement: onda real en los
  de audio, notas en los MIDI, nombres y colores. Arriba la regla con compases, locators (amarillo) y el loop (azul).
  La línea azul es el cabezal. La pista elegida está resaltada.
- **Encoder**: girar = moverse en el tiempo · SHIFT + girar = zoom · pulsar = abrir en la vista CLIP el clip de la
  pista elegida que está bajo el cabezal (ARRANGER vuelve).
- **Flechas / GRUPO A–H**: cambiar de pistas / elegir pista.
- **Pads**: 16 trozos de la ventana. Pad = saltar ahí; dos pads = loop entre ellos. LEDs: blanco = cabezal,
  color del clip de la pista elegida, azul = zona de loop.
- **Botones 5–8**: < LOCATOR, LOCATOR >, + LOCATOR (en el cabezal), LOOP ON/OFF.
- **Knobs**: volumen de las 8 pistas.
- Con play y FOLLOW, la vista sigue al cabezal; al girar el encoder deja de seguir (PATTERN otra vez lo reactiva).
- Nuevo en v0.15. Por ahora solo se ha probado con un set simulado, aún no en tu Live con la MK3.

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

