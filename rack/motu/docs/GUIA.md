# osc[AV]lab MOTU — guía (v0.3)

App hermana del osc[AV]lab Rack. Controla el mezclador de la MOTU UltraLite-mk5 (lo mismo que CueMix 5) y, desde la v0.3,
el de la **828es** y el resto de la serie AVB (ver sección 8). Le suma lo
que CueMix no tiene: inserts de plugins del Mac, salidas directas para tener más buses, escenas con morph, DIM y control
por OSC (Maschine MK3, TouchOSC, el Rack…). Puede estar abierta a la vez que CueMix 5: los dos ven los mismos cambios.

## 1. Conexión
- Necesita el driver de MOTU instalado y la mk5 por USB. La app se conecta sola (punto turquesa arriba).
- Si el punto queda rojo con "el driver pide el número de serie": abre CueMix 5 > Discovery, copia el número
  (ULM5…) y pégalo en el campo **serie** (Enter).
- Si la interfaz tiene contraseña en CueMix, quítala (v0.1 no la soporta).
- **REGISTRO** muestra a dónde se conectó, qué falló y cuántas escrituras mandó.

## 2. Mezcla
- Pestañas = mezclas de la mk5 (Main, Out 3-4 … 9-10, Phones, Reverb). Un par estéreo es una pestaña; si lo pones
  mono en CueMix, aparecen las dos.
- Cada tira: pan, fader (doble clic = 0 dB), medidor, **M** mute, **S** solo, **INS** insert.
- A la derecha: master de la mezcla elegida, perilla **MONITOR** (la grande de la mk5), **DIM** (-20 dB), **MONO**, **TALKBACK**.

## 3. Inserts: plugins del Mac dentro de la tira (insert real)
La mk5 no puede correr plugins, pero cada entrada ya llega al Mac por USB. En **Mic 1-2 y Line 3-8** el insert es real:
la propia tira de CueMix recibe el audio que vuelve del Mac, así que conserva su EQ, compresor, gate, faders, envíos y medidor.

1. Pulsa **INS** en la tira (clic derecho o Shift = elegir el USB de vuelta; por defecto USB 15, luego 16, 17… hasta 22).
2. En el **osc[AV]lab Rack** crea un canal con **entrada** = el USB de esa entrada y **salida** = el USB de vuelta.
   La página INSERTS y el tooltip del botón lo dicen exactamente (ej. "entrada USB 1 → salida USB 15").
3. Listo: la tira suena con los plugins. Al quitar el insert la tira vuelve a tomar la entrada física; nada más cambia.

Cómo lo hace: en el ruteo interno de la mk5 cada tira del DSP tiene una fuente (de fábrica, su entrada física). El insert
cambia esa fuente por el canal USB que viene del Mac. Los USB 15-22 son las salidas ADAT del Mac: no entran al
mezclador, así que no se oye nada dos veces (si usas la salida óptica en ADAT, saldrán también por ahí).
Un canal mono usa un USB; un par estéreo, dos seguidos. Caben las 8 entradas analógicas a la vez.

**S/PDIF y ADAT** no tienen tira con EQ en el DSP, así que usan el *modo retorno*: el canal seco se silencia en todas
las mezclas y un par USB del mezclador (USB 9-10, 7-8…) toma su lugar con el mismo fader, pan, mute y solo.

Latencia: la del Mac ida y vuelta, unos 3-5 ms a 48 kHz con buffer de 64 (MOTU da 2,4 ms a 96 kHz / 32). El Rack
compensa la latencia de los plugins por grupos (A-D).

**Pendiente de comprobar en tu mk5**: que el EQ/compresor de la tira se aplique después del retorno (todo en CueMix
indica que sí: la opción "Post FX" del ruteo sale de esas mismas tiras).

## 4. Más buses: salidas directas del Mac (página RUTEO)
La mk5 tiene 6 mezclas fijas. Para más: mezcla en el Rack (8 buses con plugins) y manda cada bus a un par USB.
En RUTEO eliges, para cada salida física, si toma la **mezcla DSP** de la mk5 (lo normal) o un **par USB directo**.
Ej.: bus 3 del Rack → USB 5-6, y aquí Out 5-6 = "USB 5-6 directo". Esa salida ya no pasa por el mezclador de la mk5.

## 5. Escenas
16 escenas abajo. Vacía: clic = guardar. Llena: clic = recuperar; clic derecho o Shift = guardar encima, renombrar, borrar.
**morph**: tiempo de la transición (faders y pan viajan; mutes, solos y estéreo cambian al empezar). Las escenas
guardan toda la mezcla DSP (faders, pan, mute, solo, EQ, compresor, gate, reverb) y los inserts (al recuperar,
las tiras con insert real cambian su fuente solas).
No guardan ganancias de preamp, 48V ni ruteo (por seguridad).

## 6. OSC
Entrada 9020, salida 127.0.0.1:9021 (botón **OSC** para cambiarlo). Lista completa en `docs/OSC.md`.
Ejemplos: `/motu/fader 1 1 -6` (Mic 1 a -6 dB en Main), `/motu/scene 3 2000` (escena 3 con 2 s de morph),
`/motu/insert 1 1` (insert en Mic 1), `/motu/dim`.

## 7. Archivos
`~/Library/Application Support/osc[AV]lab MOTU/`: `ajustes.json` (serie, morph, inserts), `escenas.json`, `osc.json`,
`interfaz.json` (qué modelo se abrió la última vez). La 828es guarda sus ajustes y escenas aparte, en la subcarpeta `avb/`.

## 8. MOTU 828es (y serie AVB)
Arriba, junto a la dirección, elige **828es / MOTU AVB** en la lista de modelos. La ventana se rehace con los canales y
buses que tenga tu interfaz (los lee de ella misma), así que sirve también para 1248, 8M, 16A, 624, 8A o UltraLite AVB.

**Conexión.** La 828es habla la API web oficial de MOTU (HTTP + JSON), no hace falta ningún número de serie:
1. Abre **MOTU Pro Audio Control** (o **MOTU Discovery**), elige la 828es y pulsa **Launch**.
2. Se abre el navegador con una dirección parecida a `http://localhost:1280/0001f2fffe00xxxx/`. Cópiala.
3. Pégala en el campo **dirección** de osc[AV]lab MOTU y pulsa Enter. El punto se pone turquesa.
Si la 828es está en la red por Ethernet también vale su IP o su nombre `.local`.

**Mezcla.** Pestañas = Main, cada Aux (o par estéreo), cada Group y Reverb. El fader de la pestaña Main es el fader de
la tira; en las demás es el envío a esa mezcla. Mute y solo son de la tira (valen para todas las mezclas, como en la
web app de MOTU). La perilla **MONITOR** mueve el bus Monitor; **DIM** baja 20 dB; **TALKBACK** como en la web app.
No hay botón MONO (el mezclador AVB no lo tiene).

**Insert real en cualquier entrada.** En la 828es todas las tiras con entrada física (Mic, Analog, S/PDIF, Optical…)
admiten insert real: su "Mix In" pasa a tomar un canal USB del Mac, así conserva EQ, compresor, gate, envíos y
medidor. Por defecto usa los últimos canales USB del Mac que no alimentan ninguna salida (p. ej. USB 28, 27…), así el
audio nunca se oye dos veces. En el Rack: entrada USB que indica la página INSERTS → salida USB de vuelta.
Si una entrada no va al Mac (no está ruteada al banco Computer) la página INSERTS lo avisa.

**Ruteo.** Cada salida física (Main, Analog, Phones, S/PDIF, Optical…) puede tomar cualquier mezcla del DSP (Main,
Monitor, Aux, Group, Reverb) o un par USB directo del Mac (buses extra del Rack).

**OSC.** Las mismas direcciones que con la mk5; los números de bus y canal siguen el orden de la ventana
(ver `docs/OSC.md`, sección 828es).

## Límites de v0.3
- Sin EQ/compresor/gate/reverb en pantalla (en la mk5 se guardan en escenas; se editan en CueMix o la web app de MOTU).
- Sin contraseña de interfaz. Sin MIDI directo (usa OSC; la Maschine lo tendrá en un modo propio).
- El protocolo no es público: una actualización de firmware de MOTU podría cambiar algo. Si pasa, el REGISTRO lo muestra.
- 828es: probada contra una 828es simulada con la API oficial. Falta confirmar en la tuya los medidores (orden de
  `mix/level`) y el volumen del bus Monitor.
