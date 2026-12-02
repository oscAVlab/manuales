# osc[AV]lab Rack — guía de uso (v1.1)

Host de plugins AU / VST3 + consola de 8 canales y 8 buses para directo, con escenas, macros, transiciones,
SMPTE, timeline por canción y automatización. Esta guía explica cada parte en el orden en que se suele preparar un show.

Índice
1. [Instalar y actualizar](#1-instalar-y-actualizar)
2. [La pantalla](#2-la-pantalla)
3. [Audio, canales y buses](#3-audio-canales-y-buses)
4. [Plugins](#4-plugins)
5. [Macros y botones](#5-macros-y-botones)
6. [Presets, escenas y Program Change](#6-presets-escenas-y-program-change)
7. [Transiciones (TRANS)](#7-transiciones-trans)
8. [No cambiar con Program Change (recall safe)](#8-no-cambiar-con-program-change-recall-safe)
9. [Instrumentos virtuales y MIDI](#9-instrumentos-virtuales-y-midi)
10. [Medidores PRE / POST y latencia](#10-medidores-pre--post-y-latencia)
11. [SMPTE (LTC / MTC)](#11-smpte-ltc--mtc)
12. [Sidechain y kick fantasma](#12-sidechain-y-kick-fantasma)
13. [SHOW: setlist y timeline](#13-show-setlist-y-timeline)
14. [Automatización y grabar movimientos](#14-automatización-y-grabar-movimientos)
15. [Deshacer, guardar, LOCK SHOW](#15-deshacer-guardar-lock-show)
16. [Atajos](#16-atajos)
17. [Varias interfaces a la vez](#17-varias-interfaces-a-la-vez)
18. [Archivos y copias](#18-archivos-y-copias)
19. [Grupos de latencia](#19-grupos-de-latencia)
20. [OSC](#20-osc)

---

## 1. Instalar y actualizar

Una sola vez en el Mac:

```sh
xcode-select --install      # si no lo tienes
brew install cmake
```

La carpeta del proyecto en el Mac es `"$HOME/_LAB/Devices/labRack"`. Los zips de cada versión se descargan en esa
misma carpeta. Para instalar una versión nueva desde su zip (ejemplo v0.9):

```sh
rm -rf /tmp/rackzip && mkdir -p /tmp/rackzip && unzip -q "$HOME/_LAB/Devices/labRack/oscAVlab_Rack-v0.9.zip" -d /tmp/rackzip
cd "$HOME/_LAB/Devices/labRack"
git pull --ff-only /tmp/rackzip/rack-osc-av-lab main --tags
git push origin main --tags
zsh mac/Compilar.command
```

`mac/Compilar.command` compila en Release y copia la app a `/Applications`. Si lo último ya está en GitHub:
`zsh mac/Actualizar.command` (hace `git pull` y compila).

## 2. La pantalla

![consola](preview-v0.5-consola.png)

- **Cabecera**: logo, versión, reloj SMPTE (clic = ajustes SYNC), TAP, interfaz y CPU. Arriba al centro, la firma ž.
- **Barra**: AUDIO · PLUGINS · MIDI · NUEVO · ABRIR · GUARDAR · GUARDAR COMO · ↶ ↷ · LOCK SHOW ·
  SHOW / CONSOLA / VISTA PLUGINS · CANALES y vista por bus (MAIN, BUS 2…8).
- **Fila de macros**: 8 macros master, 8 botones, medidores PRE/POST del canal que tocas, escenas, TRANS y BYPASS ALL.
- **Consola**: IN 1…8 a la izquierda, MAIN y BUS 2…8 a la derecha.
- **VISTA PLUGINS**: los plugins de uno o dos canales abiertos dentro de la ventana (como SuperRack).
  · Barra de canales en horizontal: **clic = canal A**, **⇧ clic = canal B** (otra vez ⇧ clic o "— B" lo quita).
  · **A | B** pone los dos canales lado a lado; **A / B**, uno encima del otro.
  · Cada canal tiene pestañas con sus plugins: **clic = ver sólo ese**, **⇧ clic = añadirlo como pareja** (dos a la vez),
    **TODOS** = todos. La elección se recuerda por canal mientras la app está abierta.
  · Si editas una macro (doble clic), el editor ocupa la zona central y al CERRAR vuelve la vista que tenías.
- **SHOW**: setlist + timeline (sección 13).

## 3. Audio, canales y buses

- **AUDIO**: interfaz, frecuencia, buffer y canales activos. Se recuerda.
- **Canal**: entrada L (o mono) y R ("— mono" = canal mono). PRE = los envíos salen antes del fader (monitores).
  Las 8 barritas son los envíos a los buses (doble clic = 0 dB). BYP salta todos los plugins del canal.
- **Bus**: salida física L/R o MONO (suma a la salida izquierda).
- **Vista por bus**: pulsa BUS n arriba a la derecha y los faders de canal pasan a ser los envíos a ese bus
  (mezcla de monitores). CANALES vuelve a lo normal.
- Por defecto: canal N lee la entrada N; todos van a MAIN (salidas 1-2); BUS 2…7 mono a salidas 3…8; BUS 8 sin salida.

## 4. Plugins

- **PLUGINS** escanea AU / VST3, sólo cuando lo pulsas. Cada plugin se examina en un proceso aparte: si uno revienta,
  la app sigue y lo apunta como fallido.
- **Slot**: clic en `+` carga · clic abre su ventana · clic derecho = menú · ⌥+clic = bypass.
- **Arrastrar** un slot a otro: mover / intercambiar. Con ⌥ (o ⌘): copiar. Se adapta a mono / estéreo.
- Cada slot muestra la **latencia** que añade; el canal, la suma.
- Menú del slot: abrir, bypass, presets (Program Change), canal MIDI de PC, programas del plugin,
  "No cambiar con Program Change / escenas", **Sidechain** (sólo si el plugin tiene entrada lateral), cambiar, subir, bajar, quitar.

## 5. Macros y botones

![editor X/Y](preview-v0.3-mapeo-xy.png)

- 8 **macros master** en la fila de arriba y **8 macros en cada canal y cada bus** (las perillas pequeñas de la tira).
- Clic derecho en una macro: aprender CC, aprender parámetro (tocas un control del plugin), asignar desde la lista,
  enlazar una master a macros de canal, "no cambiar con PC".
- Doble clic: **editor X/Y**. Cada destino es una curva de color (mínimo, máximo, forma). Arrastra puntos, doble clic
  añade / borra, arrastra un tramo para curvarlo.
- Las macros **siguen al parámetro**: si lo mueves desde la ventana del plugin o cambia por preset / escena, la perilla se coloca.
- Los botones conmutan o son momentáneos.
- **Deslizar (glide)** en el menú de la macro: cuando el valor llega por **MIDI, OSC o pulsando un botón**, la macro
  viaja hasta él en ese tiempo (50 ms … 8 s, otro, o **Como TRANS**) en lugar de saltar. Mover la perilla con el ratón
  siempre es directo y corta el deslizamiento. Se guarda con el rack.
- Durante una transición (escena / preset con TRANS) las perillas se ven **viajar** con sus parámetros.

## 6. Presets, escenas y Program Change

- **Preset de plugin**: clic derecho en el slot > Presets > Guardar estado actual. Se llama con PC n por la entrada
  MIDI PRESETS en el canal MIDI que le pongas al slot (o el programa n del plugin si no hay preset n).
- **Escena**: GUARDAR ESCENA guarda TODOS los plugins (estado y bypass) y la **mezcla** (fader, pan, mute, solo, envíos, BYP).
  Se llama con PC n por la entrada MIDI GLOBAL o desde el desplegable de escenas.
  Las escenas guardadas antes de la v0.6 no tienen mezcla: vuelve a guardarlas.

## 7. Transiciones (TRANS)

![transición](preview-v0.6-transicion.png)

Al cambiar de preset (PC) o de escena, los parámetros y la mezcla viajan del valor actual al nuevo en el tiempo elegido:

- **ms**, **tempo** (BPM + figura) o **MIDI clock** (lo que llegue por MIDI SYNC + figura de 1/32 a 8 compases, con tresillos).
- Curva lineal o suave (S); opción de empezar en el siguiente pulso del clock.
- Los interruptores (mute, solo, BYP, parámetros por pasos) cambian a mitad; lo que no es parámetro se aplica al final.
- En la consola se ven los faders, pan y envíos viajar durante la transición (desde la v1.1.1).

![escena con transición de 3 s, a mitad de camino](preview-v1.1.1-transicion-escena.png)

- Con "Empezar en el pulso", si el clock deja de llegar (300 ms sin pulsos) la transición empieza sin esperar.

## 8. No cambiar con Program Change (recall safe)

Clic derecho:
- en la zona de mezcla de un canal / bus: **Mezcla** y/o **Bypass** (marca SAFE amarilla);
- en un slot: el plugin entero (marca S);
- en una macro: sus parámetros (nombre en amarillo).

Lo marcado no cambia con escenas ni Program Change.

## 9. Instrumentos virtuales y MIDI

- Botón **MIDI**: cuatro entradas, pueden ser el mismo puerto.
  - **PRESETS**: Program Change por plugin.
  - **GLOBAL**: PC = escenas (o "PC canción" del SHOW), CC = macros.
  - **NOTAS**: notas, pitch bend, aftertouch y CC para los instrumentos.
  - **SYNC**: MIDI clock (transiciones, kick fantasma) y MTC (SMPTE).
- En cada canal, el combo **MIDI** elige qué canal MIDI recibe (1-16 u omni). Carga un sintetizador en el canal
  y tócalo desde tu teclado.

## 10. Medidores PRE / POST y latencia

![medidores](preview-v0.5.1-medidores.png)

En la fila de macros: nivel PRE (antes de los plugins) y POST (después, antes del fader) del canal o bus que tocas.
Pico con retención (rojo > 0 dBFS) y RMS (~300 ms), mono o estéreo, con Δ de RMS (lo que suma o quita la cadena).
Clic para fijar otro canal, doble clic reinicia picos.

La **latencia** de la cabecera es la ida y vuelta que da el driver (entrada + salida + buffer), por eso con 96 muestras
no es 2 ms sino más. La de cada plugin aparece en su slot.

## 11. SMPTE (LTC / MTC)

![sync](preview-v0.7-sync.png)

Clic en el reloj de la cabecera:
- **Fuente**: apagado, LTC (audio), MTC (MIDI) o automático.
- **Entrada LTC**: qué entrada física trae el código. Se detecta 24 / 25 / 29.97 DF / 30 fps.
- El MTC llega por la entrada MIDI SYNC.

## 12. Sidechain y kick fantasma

- **Sidechain**: clic derecho en el slot > Sidechain > canal 1-8, bus 1-8 o kick fantasma. La fuente se toma después de
  sus plugins y antes del fader. Si el plugin no acepta la entrada lateral se queda apagado y avisa.
  Riesgo real: casi ninguno; lo peor es que un plugin rechace el formato (se apaga solo).
- **Kick fantasma** (ventana SYNC): kick tipo 606 en 1/8, 1/4, 1/2 o 1/1, a tempo propio, **TAP** o MIDI clock.
  No sale por ninguna salida: sólo sirve de fuente de sidechain. "Escuchar en" lo suma a un bus para probar.

## 13. SHOW: setlist y timeline

![show](preview-v0.8-show.png)

- **Setlist** (izquierda): `+` `−` `↑` `↓`. Cada canción: nombre, hora SMPTE de inicio, duración, tempo / compás
  (rejilla) y **audio de referencia** (arrastra el archivo o AUDIO REF...; se ve la onda, no suena).
- **Carriles de eventos**:
  - **ESCENAS**: llamar una escena, o guardar el estado actual como escena nueva en ese punto.
  - **PRESETS**: preset de un plugin concreto, o guardar uno nuevo ahí.
  - **MIDI OUT**: Program Change / CC a teclados y equipos (puerto por evento o el de por defecto).
  - **MACROS**: valor de una macro, con rampa opcional en ms.
- Cada escena / preset puede llevar su **transición** propia (la global, al instante o X ms).
- Doble clic o clic derecho en un carril: **añadir**. Arrastrar: **mover** (pega a la rejilla; ⇧ libre).
  Clic derecho en un evento: disparar ahora, transición, valores, puerto, nota, mover a, borrar. ⌫ borra.
- **Tiempo**: transporte propio (▶ / ■, espacio, |◀) o **SMPTE**. Con "SMPTE elige canción" salta sola a la canción cuya
  hora de inicio y duración contienen el código que llega.
- **Persecución**: al saltar (ensayo, SMPTE que vuelve, cambio de canción) se aplica lo último que tenía que sonar.
- **Cambiar de canción**: ◀ CANCIÓN / CANCIÓN ▶, AvPág / RePág, o "PC canción": un PC en ese canal por la entrada GLOBAL
  (PC 0 = la primera).

## 14. Automatización y grabar movimientos

![automatización](preview-v0.9-automatizacion.png)

- **+ AUTOMATIZACIÓN**: carril con curva para una macro (master o de canal / bus), un fader o cualquier parámetro de plugin.
- Clic en el carril: punto nuevo · arrastrar: mover · clic derecho en un punto: borrar.
- Clic derecho en el carril (o en su nombre): reproducir sí / no, armar, punto con el valor actual, borrar curva, quitar carril.
- Mientras suena, la curva manda (lineal entre puntos). Al saltar, el control se coloca en su valor.
- **Grabar**: arma el carril (R, rojo) y pulsa **REC**. Mientras suena, en cuanto muevas ese control se escribe su curva;
  si no lo tocas, sigue leyendo lo que había. Al parar se simplifican los puntos. ⌘Z deshace la toma entera.

## 15. Deshacer, guardar, LOCK SHOW

- **Deshacer / rehacer** (100 pasos): mezcla, plugins (añadir, quitar, mover, bypass, presets), parámetros tocados en la
  ventana del plugin y ediciones del timeline. Las macros, escenas, PC y automatización no llenan el historial.
- **GUARDAR / ABRIR**: racks `.oscrack` con plugins, estados, rutas, interfaz, macros, escenas, SYNC, setlist y automatización.
  Al cerrar se guarda solo y al abrir se precarga el último rack.
- **LOCK SHOW**: bloquea cargar / quitar plugins, rutas, escaneo, abrir racks y editar el timeline.
  Faders, mutes, bypass, transporte y cambio de canción siguen activos.

## 16. Atajos

| Atajo | Qué hace |
|---|---|
| ⌘Z / ⇧⌘Z / ⌘Y | deshacer / rehacer |
| ⌘N ⌘O ⌘S ⇧⌘S | nuevo, abrir, guardar, guardar como |
| ⌘L | LOCK SHOW |
| espacio | play / stop (SHOW) |
| Inicio | ir al principio de la canción |
| AvPág / RePág | canción anterior / siguiente |
| ⌫ | borrar el evento seleccionado |
| ⌘ + rueda | zoom del timeline |
| ⇧ al arrastrar | sin rejilla |
| ⌥ + arrastrar slot | copiar plugin |
| ⌥ + clic en slot | bypass |

## 17. Varias interfaces a la vez

Para usar entradas de dos interfaces (por ejemplo la MOTU + el USB del Model:Cycles), crea un **dispositivo agregado**
en *Configuración de Audio MIDI* (MOTU como reloj maestro, "corrección de deriva" en la otra) y elígelo en AUDIO.

## 18. Archivos y copias

- App: `~/Library/Application Support/osc[AV]lab Rack/` (plugins.xml, audio.xml, midi.xml, ultimo.oscrack).
- Código y versiones: GitHub `oscAVlab/rack-osc-av-lab` (etiquetas v0.1 … v0.9).
- Zips de cada versión (con historial git): carpeta del proyecto `rack/`.
- Cómo está hecho por dentro: [ARQUITECTURA.md](ARQUITECTURA.md). Novedades: [CHANGELOG.md](../CHANGELOG.md).

## 19. Grupos de latencia

Clic derecho en la zona de mezcla de un canal o bus > **Grupo de latencia** (ninguno, A, B, C, D).

- Dentro de un grupo, cada canal se retrasa hasta igualar al más lento del grupo: todos llegan alineados en fase.
  Útil para micros que se mezclan entre sí (batería, coros) cuando uno lleva un plugin con latencia (lookahead, lineal de fase).
- Los canales de otro grupo o sin grupo no esperan: la voz o los in-ears siguen con la mínima latencia.
- Se recalcula sola cuando un plugin cambia su latencia o se pone en bypass.
- La tira muestra `LAT A +x ms` (lo que se le añade) y la cabecera la latencia de cada grupo en uso.

## 20. OSC

![osc](preview-v1.0-osc.png)

Botón **OSC**: activar, puerto de escucha (9000) y destino (IP:puerto, por defecto 127.0.0.1:9011). La ventana muestra la
IP del Mac para ponerla en el iPad. Se controla todo (macros, mezcla, parámetros de plugins, escenas, SHOW) y el Rack
manda su estado cuando cambia. Lista completa de direcciones: [OSC.md](OSC.md).

---
osc[AV]lab · ž

## 21. Generador de LTC (botón LTC... del SHOW)

![LTC](preview-v1.0.2-ltc.png)

Crea los WAV de código de tiempo (LTC, SMPTE 12M) para tus canciones, con la hora de inicio de cada una:

- **Qué generar**: *esta canción*, *todo el set: un WAV por canción* (nombre `01 - Tema - LTC 01h00m00s00f 25fps.wav`)
  o *todo el set: un solo WAV* (las canciones una detrás de otra, con el **hueco** en silencio entre ellas).
- **Formato**: 23.976, 24, 25, 29.97 drop frame, 29.97 sin drop o 30 fps · 44.1 / 48 / 96 kHz · 16 / 24 bits · nivel
  (por defecto -12 dBFS) · **pre-roll** (LTC antes de que empiece la canción, para que el receptor se enganche; 5 s) y post-roll.
- Cada WAV lleva su hora como **BWF** (Pro Tools, Reaper, Logic lo colocan solos en su hora).
- **Horas de inicio: sugerencia**
  · *Una hora por canción*: 01:00:00:00, 02:00:00:00… (lo más claro para luces / vídeo: la hora dice la canción).
  · *Seguidas, con hueco*: cada canción empieza al acabar la anterior + el hueco (en segundos enteros).
  · La lista muestra lo que tiene cada canción y lo **SUGERIDO**; **APLICAR HORAS** lo pone en las canciones (⌘Z deshace).
  · Avisa si dos canciones se pisan (con "SMPTE elige canción" deben tener horas distintas).
- Uso típico: pones el WAV en una pista de Ableton / reproductor de stems hacia una salida, y el Rack (SHOW con fuente
  SMPTE), las luces y el vídeo siguen esa hora.
- Los ajustes se guardan con el rack.

## 22. Maschine MK3: modo RACK

![MK3 PLUGIN](preview-v1.1-mk3-plugin.png)

Con el puente osc[AV]lab MK3 (v0.14 o más nueva), el botón **SETTINGS** de la Maschine pasa de Ableton al Rack.

1. En el Rack: botón **OSC** > activar. Escucha en **9000** y manda a **127.0.0.1 : 9011** (lo trae por defecto; si ya
   tenías 9001 guardado, cámbialo a 9011).
2. Lanza el puente como siempre (`osc[AV]lab MK3.command`) y pulsa **SETTINGS** en la MK3.

| Pantalla | Qué ves | Knobs | Pads |
|---|---|---|---|
| **CANALES** | 8 canales (o buses): fader, medidor, pan, M / S / BYP, plugins | faders (o PAN) | mute / solo |
| **PLUGIN** | la cadena del canal y 8 parámetros con nombre y valor | parámetros (páginas de 8) | elegir plugin / bypass |
| **MACROS** | macros master con sus 8 botones, o las del canal | macros | botones / escenas |
| **SHOW** | canción, hora SMPTE, PLAY / REC, setlist | macros master | escenas |

GRUPO A-H elige canal (con MUTE / SOLO / SHIFT: mute, solo, BYP). PLAY / STOP / REC mandan en el SHOW. Si abres un plugin
con el ratón en el Rack, la MK3 salta a él; **VER GUI** abre su ventana y la copia a la pantalla de la MK3.
Todo lo que usa está en docs/OSC.md, así que TouchOSC o Lemur pueden hacer lo mismo.

