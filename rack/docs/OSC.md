# osc[AV]lab Rack — OSC (v1.1)

Botón **OSC** en la barra: activar, puerto de escucha (por defecto **9000**) y a qué IP / puerto se manda el estado
(por defecto **127.0.0.1:9011**, la misma máquina; 9011 es el puerto del puente de la Maschine). Se recuerda en `osc.xml` (ajuste de la app, no del rack).
La ventana muestra la IP del Mac para ponerla en TouchOSC / Lemur desde el iPad.

Reglas:
- Todos los números empiezan en **1**, como en la consola (IN 1 = `ch/1`, MAIN = `bus/1`).
- Valores continuos en **0-1** (float). Interruptores: `0` / `1`; sin argumento = `1` (un botón que sólo manda la dirección).
- Lo que llega por OSC no llena el historial de deshacer.

## Entrada (lo que el Rack escucha)

| Dirección | Argumento | Qué hace |
|---|---|---|
| `/rack/macro/1..16` | f 0-1 | macro master |
| `/rack/ch/N/macro/1..8` · `/rack/bus/N/macro/1..8` | f 0-1 | macro de canal / bus |
| `/rack/ch/N/fader` · `/rack/bus/N/fader` | f 0-1 | fader (0 = -inf, 1 = +10 dB; lineal en dB desde -60) |
| `/rack/ch/N/db` · `/rack/bus/N/db` | f dB | fader en dB |
| `/rack/ch/N/pan` · `/rack/bus/N/pan` | f -1..1 | panorama / balance |
| `/rack/ch/N/mute` · `/rack/bus/N/mute` | 0/1 | mute |
| `/rack/ch/N/solo` | 0/1 | solo |
| `/rack/ch/N/byp` · `/rack/bus/N/byp` | 0/1 | BYP (salta todos sus plugins) |
| `/rack/ch/N/send/B` | f 0-1 | envío del canal N al bus B |
| `/rack/ch/N/slot/S/param/P` | f 0-1 | parámetro P del plugin del slot S |
| `/rack/ch/N/slot/S/bypass` | 0/1 | bypass del plugin |
| `/rack/ch/N/slot/S/preset` | i 0-127 | preset (como un Program Change) |
| `/rack/ch/N/slot/S/params` | — | pide la lista de parámetros (ver salida) |
| `/rack/ch/N/slot/S/open` | 0/1 | abre / cierra la ventana del plugin (la Maschine la copia en su pantalla) |
| `/rack/meters` | 0/1 | activa / quita los medidores en la salida (el puente de la Maschine lo pide solo) |
| `/rack/scene` | i | llama la escena (su número de PC) |
| `/rack/bypassall` | 0/1 | BYPASS ALL |
| `/rack/muteall` | 0/1 | MUTE ALL (siempre 1 al abrir el Rack) |
| `/rack/tap` | — | tap tempo |
| `/rack/show/play` · `/stop` · `/toggle` | (0/1) | transporte del SHOW |
| `/rack/show/next` · `/prev` · `/song` | (i) | canción siguiente / anterior / número |
| `/rack/show/locate` | f s | ir a ese segundo de la canción |
| `/rack/show/rec` | 0/1 | REC de automatización |
| `/rack/tree` | — | pide la estructura (nombres) |
| `/rack/refresh` | — | vuelve a mandar todo |
| `/rack/ping` | — | responde `/rack/pong` s versión (para saber si el Rack está) |
| `/rack/focus` | s "ch"/"bus", i N, i S | elige el plugin en foco y manda sus parámetros |

Las mismas direcciones con `bus` en lugar de `ch` valen para los buses (salvo solo y envíos).

## Salida (lo que el Rack manda cuando cambia)

25 veces por segundo, sólo lo que cambió:

- Las mismas direcciones de entrada con su valor: `/rack/macro/…`, `/rack/ch/N/fader`, `/db`, `/pan`, `/mute`, `/solo`, `/byp`,
  `/rack/ch/N/macro/K`, `/rack/bus/…`, `/rack/scene`, `/rack/bypassall`, `/rack/muteall`.
- SHOW: `/rack/show/song` (i), `/rack/show/songname` (s), `/rack/show/playing`, `/rack/show/rec`,
  `/rack/show/pos` (s, 5 veces por segundo), `/rack/show/tc` (s, hh:mm:ss:ff).
- `/rack/ch/N/slot/S/bypass` (cada slot con plugin), `/rack/ch/N/send/B` (envíos, 0-1).
- `/rack/structure` (s): cambia cuando cambian nombres, plugins, macros, escenas o canciones → vuelve a pedir `/rack/tree`.
- Medidores (si está marcado): `/rack/ch/N/meter/l` y `/r` (pico post plugins, 0-1 lineal).
- **Plugin en foco**: `/rack/ch/N/slot/S/param/P` f valor + s texto ("-12.0 dB"). El foco cambia con `/rack/focus`
  o al abrir un plugin en la app (entonces también se manda `/rack/focus "ch" N S`).

Respuestas a peticiones:

- `/rack/tree` → `/rack/tree/ch/N/name` s, `/rack/tree/ch/N/slot/S` s nombre del plugin, i nº de parámetros, i bypass,
  `/rack/tree/ch/N/macro/K` s nombre, i destinos; igual para `bus`; `/rack/tree/macro/K` s nombre, i destinos, i botón (9-16); `/rack/tree/scene/PC` s; `/rack/tree/song/K` s; al final `/rack/tree/end`.
- `/rack/ch/N/slot/S/params` (o `/rack/focus`) → `/rack/ch/N/slot/S/name` s, `/count` i y por cada parámetro
  `/rack/ch/N/slot/S/param/P/info` s nombre, f valor, s texto.

## Ejemplos

```
/rack/ch/1/db -6.0                  fader de IN 1 a -6 dB
/rack/bus/3/mute 1                  mute del BUS 3
/rack/ch/2/slot/1/param/4 0.75      parámetro 4 del primer plugin de IN 2
/rack/scene 5                       escena 5
/rack/show/next                     siguiente canción
```

Con la Maschine MK3 (modo RACK, v1.1 del puente), el puente de Python habla con el Rack por estas mismas direcciones:
el Rack escucha en 9000 y manda a 9011.
