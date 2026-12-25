# Arsenal (nativeKONTROL): todos los modos y cuáles tiene osc[AV]lab

Actualizado en la v0.16 (2026-12-22). La lista sale de los manuales oficiales de Arsenal v1.0.8: la versión
para Push 2 (Arsenal_PS2), que es la más parecida a la MK3 porque tiene pantalla y encoders, y la versión
para Launchpad Pro (Arsenal_LPP). Los modos son comunes a todos los controladores de Arsenal.
La columna "osc[AV]lab" dice si ya lo tenemos y con qué botón.

## Modos de los pads (Matrix Modes)

### Clips y jam
| Modo Arsenal | Qué hace | osc[AV]lab |
|---|---|---|
| **Clip Play Mono · Chromatic** | Transpone el clip: mitad de arriba sube, mitad de abajo baja. En MIDI pedía un Pitch en la pista. | **sí, v0.16**: SHIFT + VARIATION (o abrir un clip). Audio y MIDI, sin Pitch. |
| **Clip Play Mono · Chop/Loop** | Pads = saltar a trozos del clip / poner el loop. | sí: CHOP y LOOP (VARIATION sin SHIFT) |
| **Clip Play Mono · Scrub/Loop** | Mantener un pad redispara desde ese punto (stutter). | sí: SCRUB |
| **Clip Play Poly** | Chop / Scrub / Loop en varias pistas a la vez (una columna por pista). | no (siguiente tanda) |
| **Session** | Lanzar clips y escenas; SELECT, DELETE, DUPLICATE, QUANTIZE, DOUBLE. | sí: CLIPS + SHIFT + pad |
| **Session Record** | Pad vacío = armar y grabar; pad lleno = overdub. | en parte: SHIFT + REC, REC + encoder |
| **Session Select** | Seleccionar clips y escenas sin lanzarlos. | no (siguiente tanda) |
| **Session Snap** | Fotos de qué clips suenan; recuperarlas. | sí: SNAP (SHIFT + LOCK) |
| **Session Split** | 5 filas de clips + fila de mute / solo / arm. | no (siguiente tanda) |
| **Song Navigation** | Saltar a compases, ver dónde estás. | sí: dentro de ARRANGEMENT (pads = trozos) |
| **Cue** | Lanzar, crear y borrar locators. | sí: botones de ARRANGEMENT |
| **Cue Snap** | Locators con una Session Snapshot pegada. | no |

### Notas y secuenciador
| Modo Arsenal | Qué hace | osc[AV]lab |
|---|---|---|
| **Note / Note Plus** | Escala, Drum Rack o Simpler según la pista; Note Plus añade step seq y 16 niveles de velocity. | en parte: DRUMS, NOTAS, STEP (a mano, no automático) |
| **Note Capture** | Toca las notas que ya tiene el clip. | sí: SHIFT + NOTES |
| **Scale** | Escala en cuartas. | sí: NOTAS |
| **Scale Sequence** | Step sequencer polifónico en escala, con FOLD. | no (siguiente tanda) |
| **Drum / User Note** | Batería sin Drum Rack / notas elegidas. | parecido: DRUMS |
| **Simpler (página de ajustes)** | Start/end, estilo de slicing, reverse, warp. | no |

### Mezcla, devices y control
| Modo Arsenal | Qué hace | osc[AV]lab |
|---|---|---|
| **Volume / Pan / Sends / Mix / Track** | Faders en los pads. | en knobs (MIXER) |
| **Meters** | Vúmetros en los pads. | sí: SHIFT + VOLUME |
| **Device** | Parámetros en los pads. | en knobs (DEVICE) |
| **Plugin** | Pads = presets del plugin. | en parte: SHIFT + encoder |
| **X/Y y X/Y Track** | Los pads como X/Y. | sí: SHIFT + MACRO |
| **HazMap Chain / Mix / Track** | Mapear lo que quieras a pads o encoders haciendo clic en Live. | en parte: "aprender" en plugins |
| **ClyphX** | Acciones de ClyphX. | no |
| **Global User / User** | Pads libres por MIDI. | no |

## Modos de los encoders
| Modo Arsenal | Qué hace | osc[AV]lab |
|---|---|---|
| **Clip** | Start, End, Loop Pos, Loop Length, Warp Mode, Semitonos, Cents, Gain. | **sí, v0.16**: knobs del CLIP de audio (y versión MIDI: mover, zoom, tono, transponer, loop, velocity) |
| **Device** | Parámetros del device elegido, por bancos. | sí |
| **Mix / Volume / Pan / Send(s) / Pan & Sends / Track** | Mezcla de las pistas o de la pista elegida. | sí: páginas de MIXER |
| **Drum Pad Mix / Drum Pad Params** | Volumen, pan, envíos y macros de los pads de un Drum Rack. | no |
| **Global** | Tempo, groove, cuantización, último parámetro tocado, crossfader, master. | en parte: TEMPO en ARRANGEMENT |
| **Track Route / Return** | Ruteo de entradas/salidas y pistas de retorno. | no |
| **User** | MIDI libre. | no |

## Herramientas globales
| Herramienta | osc[AV]lab |
|---|---|
| Undo / Redo | sí: SHIFT + pad 1 / 2 |
| Fixed Length Recording | sí: REC + encoder |
| Double / Duplicate / Delete | sí: DOBLAR, DUPLICATE, SHIFT + pad 9 |
| Quantize | sí: SHIFT + pad 5 / 6, QUANT 1/16 |
| Note Repeat | sí (sin swing) |
| Session Snapshots | sí: SNAP |
| Track lock | no (siguiente tanda) |
| Click / metrónomo | sí: SHIFT + TAP o SHIFT + pad 3 |

## Siguiente tanda propuesta
Clip Play Poly, Session Split, Session Select, Scale Sequence, Drum Pad Mix, Global (encoders), Track lock,
Cue Snap y la página de Simpler.

Fuentes: manuales oficiales de Arsenal_PS2 y Arsenal_LPP v1.0.8 (nativeKONTROL).
