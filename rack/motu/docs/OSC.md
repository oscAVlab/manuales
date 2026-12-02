# osc[AV]lab MOTU — OSC

Entrada por defecto: **puerto 9020**. Salida (respuestas y cambios): **127.0.0.1:9021**. Se cambian con el botón OSC.
Buses y canales con números **desde 1**. Valores en dB salvo que se diga otra cosa.

## Números de bus (filas del mezclador de la mk5)

| bus | salida | bus | salida |
|---|---|---|---|
| 1-2 | Main 1-2 | 9-10 | Out 9-10 |
| 3-4 | Out 3-4 | 11-12 | Phones L-R |
| 5-6 | Out 5-6 | 13-14 | Envío a la reverb |
| 7-8 | Out 7-8 | | |

En un bus estéreo se usa el número del lado izquierdo (1, 3, 5, 7, 9, 11, 13).

## Números de canal (columnas)

| canal | entrada | canal | entrada |
|---|---|---|---|
| 1-2 | Mic 1, Mic 2 | 19-20 | USB 1-2 (DAW main) |
| 3-8 | Line 3 … Line 8 | 21-28 | USB 3-10 |
| 9-10 | S/PDIF L-R | 29-30 | USB 11-12 (DAW phones) |
| 11-18 | ADAT 1-8 | 31-32 | Retorno de la reverb |

En un canal estéreo se usa el número del lado izquierdo. Con un insert activo, el canal sigue teniendo su número
(en el insert real es la misma tira; en el modo retorno osc[AV]lab MOTU lo redirige solo al canal USB).

## Entrada

| dirección | argumentos | qué hace |
|---|---|---|
| `/motu/ping` | | responde `/motu/pong versión conectado(0/1)` |
| `/motu/fader` | bus canal dB | fader del canal en ese bus (-144 = -∞, máx +12) |
| `/motu/fader01` | bus canal 0..1 | igual, normalizado (0,75 = 0 dB) |
| `/motu/pan` | bus canal -1..1 | pan |
| `/motu/mute` | bus canal 0/1 | mute |
| `/motu/solo` | bus canal 0/1 | solo |
| `/motu/bus/fader` | bus dB | master del bus |
| `/motu/bus/mute` | bus 0/1 | mute del bus |
| `/motu/bus/sync` | bus | manda el estado completo de ese bus |
| `/motu/main` | dB (0..-100) | volumen de monitores (perilla de la mk5) |
| `/motu/dim` | [0/1] | DIM -20 dB (sin argumento: alterna) |
| `/motu/mono` | [0/1] | MONO |
| `/motu/talkback` | [0/1] | talkback |
| `/motu/scene` | n [ms] | recupera la escena n (con morph de ms; sin ms usa el de la app) |
| `/motu/scene/save` | n | guarda la mezcla actual en la escena n |
| `/motu/insert` | canal 0/1 [usb] | insert por el Mac; `usb` = primer canal USB por el que vuelve (insert real en Mic/Line: 15-22 por defecto; S/PDIF y ADAT: 9 = USB 9-10 del mezclador) |
| `/motu/out` | salida usb | salida física 1-7 (Main, 3-4, 5-6, 7-8, 9-10, Phones, S/PDIF): 0 = mezcla DSP, k = USB k-(k+1) directo |
| `/motu/meters` | [0/1] | manda `/motu/meters` (blob de 128 bytes, 0-255 = 0 a -127,5 dB) 15 veces por segundo |

## Salida

Cuando algo cambia (desde esta app, CueMix, la perilla de la mk5 u otro cliente OSC) se manda:
`/motu/fader bus canal dB`, `/motu/pan …`, `/motu/mute …`, `/motu/solo …`, `/motu/bus/fader bus dB`,
`/motu/bus/mute bus 0/1`, `/motu/main dB`, `/motu/mono 0/1`, `/motu/talkback 0/1`, `/motu/scene/current n`.

## 828es y serie AVB (v0.3)
Las direcciones son las mismas. Los números siguen el orden de la ventana:
- **Buses:** 1 = Main, luego cada Aux (un par estéreo cuenta como uno: Aux 1-2 = 2, Aux 3-4 = 3…), luego cada Group
  y al final Reverb. En la 828es simulada: 1 Main, 2-5 Aux 1-2 … 7-8, 6 Group 1-2, 7 Reverb.
- **Canales:** tiras del mezclador AVB en orden (1 = primera tira); en un par estéreo se usa el número izquierdo.
- `/motu/fader bus canal dB`: en el bus Main es el fader de la tira; en Aux/Group/Reverb es el envío.
- `/motu/mute` y `/motu/solo` son de la tira (el número de bus da igual).
- `/motu/insert canal 1 [usb]`: insert real en cualquier tira con entrada física.
- `/motu/out salida usb`: salida en el orden de la página RUTEO; `0` = la primera mezcla del DSP (Main).
- `/motu/meters`: un byte por tira (0..255 = 0..-127,5 dB).
