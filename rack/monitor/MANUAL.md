# osc[AV]lab Monitor — manual de uso (v0.3)

Una sola pantalla con el estado de todo lo que hemos modificado: si está conectado, qué versión tiene puesta y si hay una más nueva,
actividad MIDI por canal del set, reloj (BPM) y el OSC que llega. Hay dos versiones con la misma pantalla:

- **App nativa** (recomendada): sin navegador y sin esperas. Se entera al instante cuando conectas un USB o abres una app.
- **Web**: la misma vista en `http://localhost:8490`, útil para mirarla desde otro equipo de la red.

## Instalar y abrir

App nativa (compila e instala en `/Applications`):

```sh
cd "$HOME/_LAB/Devices/labRack" && git pull && zsh monitor/app/mac/Compilar.command
```

Si una compilación se cortó a medias y da errores raros de enlace, borra la carpeta de compilación y vuelve a empezar:

```sh
cd "$HOME/_LAB/Devices/labRack" && rm -rf monitor/app/build && zsh monitor/app/mac/Compilar.command
```

Versión web (se abre sola en Chrome; Safari no tiene Web MIDI):

```sh
cd "$HOME/_LAB/Devices/labRack" && git pull && zsh monitor/mac/Monitor.command
```

Probar sin el estudio (datos de ejemplo):

```sh
open "/Applications/osc[AV]lab Monitor.app" --args --demo
```

## La pantalla

Arriba: logo, firma ž, el **(?)** que abre este manual, cuántos devices están vivos, la hora y los botones **Encima** (ventana siempre encima) y **Pantalla** (pantalla completa).

En el centro, los devices por grupo: Eurorack, Synths, Interfaces, Controladores y Apps Mac. Cada fila tiene:

| Parte | Qué dice |
|---|---|
| Luz | estado (ver abajo) |
| Nombre | y un cuadradito que se enciende con actividad MIDI de ese device |
| **(?)** | abre su manual de uso en GitHub Pages |
| Versión | la que tienes puesta; debajo "al día", "hay vX" o "última vX" |
| Estado | conectado, abierto, modo carga… y de dónde salió la versión |
| Señales | lo que lo delató: USB, puerto MIDI, proceso, puerto OSC |

Abajo: el reloj MIDI con BPM y transporte, los 16 canales del set con su nombre (se iluminan con cada nota o CC) y el OSC entrante.

### Las luces

| Luz | Significa |
|---|---|
| Llena turquesa | conectado o abierto |
| Parpadea | modo carga / DFU (brainž en brain_surgery, Pamela'ž en DFU) |
| Aro gris | instalada pero cerrada |
| Punteada | no tiene USB: la versión se marca a mano |
| Apagada | no está |

## Ayuda (?) de cada device

Cada device con manual muestra un **(?)** junto al nombre. Un clic abre su página en el navegador. Todos juntos están en **https://oscavlab.github.io/manuales/**:

| Device | Manual |
|---|---|
| o_C osc[AV]lab | oscavlab.github.io/manuales/oc |
| brainž | oscavlab.github.io/manuales/brains |
| QuantiZer | oscavlab.github.io/manuales/quantizer |
| Maschine MK3 y Live | oscavlab.github.io/manuales/mk3 |
| Rack, MOTU, UltraLite, 828es, Monitor | oscavlab.github.io/manuales/rack |
| LTC | oscavlab.github.io/LTC_FilesGen |
| NatureMIDI | oscavlab.github.io/NatureMIDI_v2 |

El enlace sale del campo `ayuda` de `catalogo.json`: cuando un device estrene su página basta con añadirlo ahí (llega con `git pull`, sin recompilar).

## Marcar la versión a mano

o_C, brainž, QuantiZer y Pamela'ž no le dicen al Mac qué firmware llevan. Haz clic en su versión (subrayada con puntos), escribe la que instalaste y pulsa Enter. Esc cancela.
Se guarda en `~/Library/Application Support/osc[AV]lab Monitor/instalados.json` (la app y la web usan el mismo archivo).

## Ajustar la pantalla

- El texto crece o encoge con la ventana. La app elige cuántas columnas usar para que el texto quede lo más grande posible sin cortarse.
- **Arrastra** las líneas entre columnas, la línea del pie y las del pie (reloj | canales | OSC) para repartir el espacio.
- **Doble clic** en una línea la devuelve a automático.
- Todo se recuerda por número de columnas, junto con la posición de la ventana.

## OSC entrante

Lo que llegue a `127.0.0.1:9030` aparece abajo a la derecha: sirve para ver qué mandan Live, TouchOSC o el Rack.

## Catálogo y versiones nuevas

Las "últimas" versiones viven en `monitor/catalogo.json`. Cada entrega nueva lo actualiza; con `git pull` el Monitor lo lee sin recompilar
(si existe `$HOME/_LAB/Devices/labRack/monitor/catalogo.json` se usa ese; si no, el que va dentro de la app).
