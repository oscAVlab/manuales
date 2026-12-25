# Mapa de controles (v0.24)

Basado en cómo lo hacía Arsenal (manual Arsenal_PS2 v1.0.8) y en las etiquetas impresas de la MK3.
Todo lo de abajo está hecho en la v0.24 (lo marcado **YA** desde la v0.23). Se irá ajustando al probarlo.

## Lo que hacía Arsenal (y por qué se sentía ordenado)
- **Botón de modo = solo elige modo.** Pulsación corta lo cambia; mantenerlo = modo momentáneo (lo ves mientras lo
  tienes apretado y al soltar vuelves). Nunca hacía una acción.
- **Encoders con sitio fijo por modo**, siempre los mismos 8:
  - Clip: Start · End · Loop Pos · Loop Length · Warp · Semitonos · Cents · Gain.
  - Track: Volumen · Pan · Envíos 1-6.
  - Global: Tempo · Groove · Cuantización global · Cuantización de grabación · Último parámetro tocado ·
    Crossfader · Cue · Master.
  - Drum Pad Mix: Vol · Pan · Envíos 1-5 · **E8 = elegir pad**.
  - Device: 8 parámetros por banco.
- **Botones de la pantalla (accessory) con sitio fijo**: en Device, 1-2 = banco anterior/siguiente,
  5 = device on/off, 7-8 = device anterior/siguiente.
- **SHIFT = ajuste fino** en todos los encoders, y segunda capa.
- **Acciones con botones de acción + objetivo**: mantener DELETE / DUPLICATE / QUANTIZE / DOUBLE / SELECT y tocar
  un pad o un botón de pista.
- **LEDs**: todo botón con función se ve encendido; el color dice el tipo (centro = ámbar, opción = azul,
  on/off = magenta).

## Reglas para osc[AV]lab
1. **YA** · Primer click en un botón de modo = ese modo. **Segundo click = otra vista del mismo modo**, nunca
   una acción:
   | Botón | 2.º click |
   |---|---|
   | ARRANGER | Sesión ↔ Arrangement |
   | PATTERN / SAMPLING (CLIP) | notas u onda ↔ **envolventes** del clip |
   | MIXER | página VOL → PAN → SEND → TRACK |
   | CHANNEL / PLUG-IN | plugin: parámetros ↔ su ventana. Nativos: dibujo ↔ panel de parámetros |
   | SCENE / STEP / MACRO / VARIATION | siguiente variante de pads (son vistas) |
   | Resto (KEYBOARD, PAD MODE, PITCH, VOLUME…) | vuelve a CLIPS |
2. **YA** · Las acciones que estaban en el 2.º click pasan a botones de acción con su etiqueta impresa:
   **SHIFT + RESTART = LOOP** (clip o arrangement), **SHIFT + FOLLOW = GRID**, FOLLOW = seguir, ON/OFF y WARP en
   la pantalla.
3. **YA** · **Todos los LEDs** (antes solo 16): tenue = tiene función aquí, fuerte = activo o apretado.
4. **v0.24** · **Botones de pantalla con sitio fijo en todos los modos**:
   - 1-2 = página / banco anterior y siguiente (◀ ▶).
   - 3-6 = lo propio del modo.
   - 7-8 = objeto anterior y siguiente (device, pista, nota, locator).

   El 5 es siempre el on/off principal (device on, loop, warp...).
5. **v0.24** · **Knobs con sitio fijo** (como Arsenal):
   - Knob 1 siempre es "lo principal" del modo: volumen en MIXER/TRACK, Start en CLIP, parámetro 1 en DEVICE.
   - Los knobs 5-8 hacen lo mismo en la pantalla derecha cuando cada pantalla tiene su modo.
   - Ningún knob elige cosas: elegir es del **encoder grande** (regla 6). Así la banda del EQ, el pad del Drum
     Rack o la nota del clip ya no ocupan un knob.
   - SHIFT + knob = fino en todos.
6. **v0.24** · **Encoder grande multifunción, como Maschine**. Siempre hace lo mismo con "lo elegido":
   - Girar = elegir el ítem del modo (banda del EQ, pad, nota, pista, device, envolvente, escena, locator,
     archivo).
   - Pulsar = entrar o abrir (rack, clip, carpeta, cargar).
   - Inclinar = página u objeto.
   - SHIFT + girar = zoom o fino.
7. **v0.24** · **Strip según el modo**, salvo que la fijes con MOD:
   | Modo | Strip |
   |---|---|
   | CLIP | posición del clip (scrub) |
   | DEVICE | el último parámetro tocado |
   | MIXER | volumen de la pista elegida |
   | NOTAS / DRUMS | pitch bend |
   | ARRANGEMENT | desplazar |

   Los LEDs de la strip enseñan el valor.
8. **v0.24** · **Modo momentáneo**: mantener un botón de modo = verlo mientras está apretado (como Arsenal).

## Detalle de la v0.24
| Modo | 1-2 | 3 · 4 | 5 | 6 | 7-8 |
|---|---|---|---|---|---|
| DEVICE | < PAG · PAG > | ENTRAR o SALIR RACK · + TAP o VER GUI | ON / OFF | SALIR RACK | < DEVICE · DEVICE > |
| DRUM RACK | BANCO v · ^ | MIX/PARAMS · UNMUTE TODO | ON / OFF | UNSOLO TODO | < DEVICE · DEVICE > |
| CLIP | MITAD · DOBLAR | GRID · JAM | LOOP | WARP (audio) / CROP (MIDI) | < CLIP · CLIP > |
| SESSION | ^ ESCENAS · v | + ESCENA · DUPLICAR ESC | LANZAR ESC | NEW (vacío) | < PISTAS · PISTAS > |
| MIXER | < página · página > | TODAS/MIS PISTAS · MASTER | UNMUTE TODO | UNSOLO TODO | < PISTAS · PISTAS > |
| ARRANGEMENT | ZOOM - · + | + LOCATOR · ABRIR CLIP | LOOP | FOLLOW | < LOCATOR · LOCATOR > |
| BROWSER | < CATEGORÍA · > | PREESCUCHA · PARAR | CARGAR | AUTO PREV | ATRÁS · DESHACER |

Con las pantallas partidas, cada una tiene 4: 1-2 = página, 3 = el del 5, 4 = knobs 1-4/5-8.

**Encoder grande**:
| Modo | Girar elige | Inclinar | Pulsar |
|---|---|---|---|
| DEVICE | la banda (EQ Eight), el pad (Drum Rack) o el device | izq/der = página, arriba/abajo = device | entrar en el rack |
| CLIP | la nota (MIDI), el clip (audio) o la envolvente | (igual que siempre) | soltar la nota |
| MIXER | la pista | (igual que siempre) | (igual que siempre) |

SHIFT + girar sigue siendo los presets del plugin en DEVICE y el zoom en ARRANGEMENT.

**Knobs**: el EQ Eight ahora tiene FREQ en el 1 y BANDA en el 8, como el E8 "elegir" de Arsenal.

**Strip AUTO** (por defecto; MOD pasa a PITCH BEND, MOD WHEEL, MOD MUELLE, CROSSFADER o ÚLTIMO PARAM y vuelve a AUTO):
| Modo | Strip |
|---|---|
| CLIP | scrub de la posición |
| DEVICE | el último parámetro tocado |
| MIXER / SESSION | volumen de la pista elegida (arriba = 0 dB) |
| pads de notas | pitch bend |

**Modo momentáneo**: si mantienes un botón de modo más de medio segundo, al soltarlo vuelves a lo de antes.

**Lo impreso con SHIFT**:
| Botón | Impreso | Qué hace |
|---|---|---|
| BROWSER | +Plug-in | browser directo en PLUGINS |
| CHANNEL | MIDI | MIXER en la página RUTEO |
| SCENE | Section | pads = secciones (locators) |
| PERFORM | FX Select | DEVICE con los FX del master |
| DUPLICATE | Double | doblar el loop. DUPLICATE solo = copiar el clip al slot de abajo |
| VARIATION | Navigate | ver todo |
| RESTART | Loop | loop on/off |
| FOLLOW | Grid | rejilla del clip |

Los 16 pads con SHIFT siguen igual (UNDO, REDO, QUANTIZE, NUDGE, CLEAR, COPY, PASTE, SEMITONO, OCTAVA…).

## Cambios de la v0.25 (tras la primera prueba)
**Botones de pads**
| Botón | Qué hace |
|---|---|
| PAD MODE | notas o Drum Rack según la pista (otra vez = CLIPS) |
| SHIFT + PAD MODE | modos del clip: CROMÁTICO → ESCALA → CHOP → LOOP → SCRUB → RELANZAR → POLY |
| VARIATION | forzar DRUMS ↔ NOTAS |
| SCENE | CLIPS ↔ PISTAS (se quitó SPLIT, que tenía mutes abajo) |
| VOLUME / SWING / TEMPO | asignan el **encoder grande**, como en Maschine (tocar otra vez o pulsar el encoder = soltar) |
| SHIFT + VOLUME / SWING / TEMPO | Velocity / Position / Tune |
| CHORDS | mantener + knobs = acorde, inversión, bajo -8va y escala. Tocar = acordes sí/no |

Ya no hay pads METERS.

**El encoder asignado**:
| Asignación | Qué controla |
|---|---|
| VOLUME | volumen de la pista. En CLIP: volumen del clip (audio) o velocity de las notas (MIDI) |
| VELOCITY | velocity del step |
| SWING | groove del set |
| POSITION | CLIP: mover el loop por la rejilla. Resto: mover la canción |
| TEMPO | tempo (SHIFT = fino) |
| TUNE | semitonos del clip (SHIFT = cents en audio) |

**Modos de pads del clip, ahora como Arsenal**: no tocan start, end ni loop del clip.
- **CHOP** salta con `move_playing_pos`.
- **SCRUB** repite desde el pad mientras lo mantienes.
- **LOOP** hace el roll con `scrub` a la cuantización del tamaño (encoder) y devuelve la cuantización global al soltar.
- **RELANZAR** vuelve a lanzar el clip desde ese trozo, cuantizado al tamaño.
- **POLY** hace un chop por pista.
- **ESCALA** transpone por grados de la escala (audio y MIDI).
- En CROMÁTICO y ESCALA, el tono original y sus octavas se ven en turquesa.

**Clip**:
- Knobs de audio: START, END, LOOP POS, LOOP LARGO, WARP, SEMITONOS, LANZAR Q y LEGATO. Los ajustes internos de cada warp mode no están en la API de Live.
- DOBLAR también sirve en audio: dobla el loop.
- En Arrangement, el CLIP muestra el clip de la pista elegida que está bajo el cabezal, y lo selecciona en Live.
- El piano roll arranca en el loop (antes empezaba en 0 y no se veían las notas).

**Clip nuevo** (NUEVO CLIP en SESSION, SHIFT + ERASE, NUEVO CLIP en STEP): busca el primer slot vacío y crea el clip MIDI. Si la pista es de audio, elige el slot para grabar y lo avisa en Live.

**STEP**: arriba se ve el clip entero, con la página que editas recuadrada y el cabezal.
