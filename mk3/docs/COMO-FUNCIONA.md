# Cómo funciona osc[AV]lab MK3 (explicado fácil)

```
   ┌──────────── Ableton Live ────────────┐                 ┌──────────── el puente (Python) ────────────┐
   │                                      │   estado (UDP)  │                                            │
   │  Remote Script "oscAVlab_MK3"  ──────┼───── 9001 ─────▶│  link.py      recibe el estado de Live     │
   │  (lee clips, mezcla, devices…)       │◀──── 9002 ──────┤  controller   qué hace cada knob/botón     │
   │                                      │   comandos      │  render.py    dibuja las 2 pantallas       │
   │  device Max "osc[AV]lab Tap"  ───────┼───── 9003 ─────▶│  taps.py      espectro y nivel real        │
   │  (mide el audio)                     │   audio medido  │  waveform.py  onda del archivo del clip    │
   │                                      │                 │  plugwin.py   copia la ventana del plugin  │
   │  pista MIDI ◀── puerto "osc[AV]lab MK3" ◀──────────────┤  padplay.py   notas de los pads            │
   └──────────────────────────────────────┘                 └───────────────┬──────────────▲─────────────┘
                                                                            │ USB          │ USB
                                                              pantallas + LEDs        botones, knobs, pads
                                                                            ▼              │
                                                                     ┌────── Maschine MK3 ──────┐
                                                                     └──────────────────────────┘
```

## Las piezas
1. **Remote Script** (`remote_script/oscAVlab_MK3/`). Vive dentro de Live. Cada ~100 ms lee qué pasa en el set y lo manda al puente. También ejecuta lo que el puente le pide, como lanzar un clip o mover un parámetro.
   - `cliptools.py`: la vista CLIP y JAM.
   - `jamtools.py`: CHOP/LOOP/SCRUB, SNAP, deshacer, locators y grabación con largo fijo.
2. **Puente** (`bridge/`). Un programa de Python en el Mac:
   - habla con la MK3 por USB: lee botones, knobs y pads, y enciende los LEDs (`mk3hw.py`);
   - dibuja las pantallas (`render.py`) y las manda por USB (`mk3display.py`);
   - muestra lo mismo en la web http://localhost:8480 (`server.py`).
3. **Device Tap** (`m4l/`). Un device de Max for Live que mide el audio de una pista (24 bandas y nivel) porque Live no da audio a los scripts.
4. **Mapa de la MK3** (`mk3/mapa-mk3-referencia.json`). Dice qué byte y qué bit es cada botón de tu MK3. Se hizo con `mk3/learn.py`.
5. **Mapas de plugins** (`maps/`). Tus asignaciones de knobs por plugin.

## Modo RACK
Con **SETTINGS** el puente deja de hablar con Live y habla con **osc[AV]lab Rack** por OSC (`racklink.py`):
manda a 9000 y escucha en 9011. Cada segundo manda `/rack/ping`. Cuando llega la respuesta, pide todo (`/rack/refresh`)
y los medidores (`/rack/meters 1`). El Rack avisa con `/rack/structure` cuando cambian plugins o nombres, y el puente
vuelve a pedir la estructura. `rackmode.py` decide qué hace cada knob, botón y pad y dibuja las pantallas.

## Por qué hace falta cerrar el software de NI
La MK3 solo puede hablar con un programa a la vez. Mientras usas osc[AV]lab, el puente es ese programa. `Restaurar NI.command` la devuelve al software de NI.

## Cómo sale la onda de un clip sin plugin
Live le dice al script la **ruta del archivo** de cada clip de audio. El puente abre ese archivo (con `afconvert` de macOS), calcula la forma de onda y la dibuja. Encima pone el loop, el start, los warp markers y el cabezal, que también los da Live.

## Cómo sale la GUI de un plugin
Live no da la imagen de un plugin. Hacemos esto:
1. El puente busca la ventana abierta del plugin en el Mac.
2. La copia unas 8 veces por segundo, como una captura de pantalla de esa ventana, y la pone en la pantalla de la MK3.

Por eso necesita el permiso de **Grabación de pantalla** para Terminal.

## Versiones
Están en el [README](../README.md), una sección por versión. Cada versión también es un commit "v0.x" en GitHub y tiene un zip en la carpeta maschine del proyecto.
