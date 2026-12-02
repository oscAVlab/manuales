# Arsenal (nativeKONTROL): modos y herramientas

Marca con una **x** las que usabas: `[x]`. La columna "osc[AV]lab" dice si ya lo tenemos.

Los nombres salen del manual oficial de Arsenal v1.0.8 (versión Launchpad Pro) y de la lista de modos de encoder de Arsenal. Según el manual, estos modos son comunes a todos los controladores que usan Arsenal. La versión para Maschine no la pude abrir, así que puede haber diferencias pequeñas.

## Modos de los pads (Matrix Modes)

### Clips y jam
| Usaba | Modo | Qué hace | osc[AV]lab |
|---|---|---|---|
| [ ] | **Chop and Loop Mono** | Mitad de arriba: cada pad salta a un trozo del clip (chop). Mitad de abajo: cada pad pone el loop en una zona. Botones de 1/32 a 1/4 fijan el tamaño. | no |
| [ ] | **Clip Play Mono**, sub-modo Chop/Loop | Igual que el anterior, en una sola pista. | no |
| [ ] | **Clip Play Mono**, sub-modo Scrub/Loop | Mantener un pad redispara el clip desde ese punto, al ritmo de la cuantización (tipo stutter). | no |
| [ ] | **Clip Play Mono**, sub-modo Chromatic | Toca la pista cromáticamente con los pads (cambia el tono con el primer efecto MIDI Pitch). Seguramente es el "transpose en las teclas" que recuerdas. | parecido: JAM |
| [ ] | **Clip Play Poly** | Chop, Scrub y Loop en varias pistas a la vez. | no |
| [ ] | **Session** | Lanzar clips y escenas, con borrar, duplicar, cuantizar y doblar. | sí (CLIPS) |
| [ ] | **Session Record** | Armar pistas y grabar u overdub en clips de sesión. | no |
| [ ] | **Session Select** | Seleccionar clips y escenas sin lanzarlos. | no |
| [ ] | **Session Snap** | Guardar "fotos" de qué clips suenan y recuperarlas, como una escena libre. | no |
| [ ] | **Session Split** | Lanzar clips con mute, solo y arm en la misma pantalla. | no |
| [ ] | **Song Navigation** | Saltar a compases y ver la posición de reproducción. | no |
| [ ] | **Cue** | Lanzar, crear y borrar locators del Arrangement. | no |
| [ ] | **Cue Snap** | Cues con Session Snapshots pegados. | no |

### Notas y secuenciador
| Usaba | Modo | Qué hace | osc[AV]lab |
|---|---|---|---|
| [ ] | **Note** | Elige solo entre escala, Drum Rack o Simpler según la pista. | parecido (DRUMS / NOTAS a mano) |
| [ ] | **Note Plus** | Note más step sequencer y 16 niveles de velocity. | parecido (STEP) |
| [ ] | **Note Capture** | Toca las notas que ya tiene el clip (las 64 primeras). | no |
| [ ] | **Scale** | Escala en cuartas, cambio de octava. | sí (NOTAS) |
| [ ] | **Scale Sequence** | Step sequencer polifónico en escala. | no |
| [ ] | **Drum** | Batería que no es Drum Rack. | parecido (DRUMS) |
| [ ] | **User Note** | Notas que eliges tú. | no |
| [ ] | **Simpler** (dentro de Note) | Tocar slices de Simpler. Su página de ajustes tiene start/end, modo de slicing, reverse y WARP AS / :2 / x2. | no |

### Mezcla, devices y control
| Usaba | Modo | Qué hace | osc[AV]lab |
|---|---|---|---|
| [ ] | **Volume / Pan / Sends / Mix / Track** | Faders hechos con los pads. | en knobs (MIXER) |
| [ ] | **Meters** | Vúmetros en los pads, tocando para ajustar volumen. | no |
| [ ] | **Device** | Parámetros del device en los pads. | en knobs (DEVICE) |
| [ ] | **Plugin** | Cambiar presets del plugin de la pista. | no |
| [ ] | **X/Y** | Los pads como un pad X/Y para dos parámetros del set. | no |
| [ ] | **X/Y Track** | X/Y para dos parámetros de la pista actual. | no |
| [ ] | **HazMap Chain / Mix / Track** | Faders asignados a cadenas de un rack, a pistas o a la pista actual. | no |
| [ ] | **ClyphX** | Dispara acciones de ClyphX y guarda "snaps". | no |
| [ ] | **Global User / User** | Pads libres para mapear tú (MIDI o Max for Live). | no |

## Modos de los knobs (Encoder Modes)
| Usaba | Modo | Qué hace | osc[AV]lab |
|---|---|---|---|
| [ ] | **DEVICE** | Parámetros del device seleccionado. | sí |
| [ ] | **MIX** | Mezcla de las pistas visibles. | sí |
| [ ] | **VOLUME** | Volumen de las pistas visibles. | sí |
| [ ] | **PAN** | Paneo. | sí |
| [ ] | **SEND** | Un envío en todas las pistas. | no |
| [ ] | **PAN_AND_SENDS** | Paneo y envíos, cambiando con el botón. | no |
| [ ] | **TRACK** | Volumen, paneo y envíos de la pista actual. | no |

## Herramientas globales
| Usaba | Herramienta | Qué hace | osc[AV]lab |
|---|---|---|---|
| [ ] | **Undo / Redo** | Deshacer y rehacer. | no |
| [ ] | **Fixed Length Recording** | Grabar clips con un largo fijo. | no |
| [ ] | **Double** | Doblar el contenido de un clip MIDI. | sí (DOBLAR) |
| [ ] | **Duplicate / Delete** | Duplicar o borrar el clip seleccionado. | duplicar loop sí, borrar no |
| [ ] | **Quantise** | Cuantizar y cuantización de grabación. | sí (QUANT 1/16) |
| [ ] | **Note Repeat** | Repetición de notas con swing. | sí, sin swing |
| [ ] | **Session Snapshots** | Fotos de qué clips suenan. | no |
| [ ] | **Track lock** | Fijar los modos a una pista. | no |
| [ ] | **Click** | Metrónomo. | no |

Fuentes: manual oficial de Arsenal_LPP v1.0.8 (nativekontrol) y "Arsenal Encoder Modes.txt" v1.0.8.
