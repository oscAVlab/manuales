# osc[AV]lab Monitor — manual de uso (v0.4.1)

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

## Actualizar desde el Monitor

Cuando una app o script tiene versión nueva en GitHub, en vez de **hay vX** sale un botón turquesa **actualizar a vX**.

1. Clic en **actualizar a vX**.
2. Sale un aviso con lo que va a pasar (qué script corre, que la app se cierra, y lo propio de cada una: la MK3 y el script de Live piden la contraseña del Mac y hay que reiniciar Live; con plugins abiertos en Live conviene guardar el set). **Actualizar** sigue, **Cancelar** no hace nada.
3. Se abre **Terminal** y corre el `Actualizar.command` de esa app: `git pull`, compila e instala en `/Applications`. Todo lo que pasa se ve ahí. No cierres Terminal hasta que termine.

Arriba a la derecha:

- **actualizar Monitor a vX**: aparece cuando hay un Monitor nuevo. Se cierra, se compila y se vuelve a abrir solo.
- **refrescar**: vuelve a leer ya las versiones instaladas y mira GitHub (si no, lo hace solo: las instaladas cada 10 s, al volver a la ventana y cada 5 s mientras corre una actualización; GitHub al abrir y cada 30 minutos).

Cómo sabe que hay versión nueva: en la carpeta de cada app en `$HOME/_LAB/Devices` hace `git fetch` (con tu propio git, igual que cuando actualizas a mano; el Monitor no guarda ninguna clave) y lee la versión en la rama que sigue esa carpeta. Lo que hay en GitHub manda sobre el catálogo.

| App | Carpeta en el Mac | Script |
|---|---|---|
| Rack, MOTU, Bus, Monitor | `labRack` | `mac/`, `motu/mac/`, `bus/mac/`, `monitor/app/mac/Actualizar.command` |
| FIR | `FIR/codigo` (o `labRack`) | `fir/mac/Actualizar.command` |
| Maschine MK3 y script de Live | `Maschine MOD` | `mac/Actualizar.command` |
| EUCL x4 | `EUCL` | `desktop/mac/Actualizar.command` |
| Bomba del Chota | `Bomba` | `mac/Actualizar.command` |
| LTC | `LTC generator` (o `LTC`) | `app/mac/Actualizar.command` |
| NatureMIDI | `NatureMIDI` | `mac/Actualizar.command` |

Si la carpeta no está o no es un repo de git, sigue saliendo **hay vX** (sin botón) con la versión del catálogo.
Los firmwares tienen su propio botón: ver abajo.

## Instalar firmware desde el Monitor

o_C, ORN8, brainž, QuantiZer, Pamela'ž y Neutron muestran **instalar vX** (con borde, no relleno) cuando no están marcados al día.
Es una opción aparte porque **escribe en el aparato**: tiene dos confirmaciones.

1. Clic en **instalar vX**. En el o_C eliges cuál: **o_C viejo (Teensy 3.2)** u **ORN8 (Teensy 4.1)**.
2. Aviso con la versión, cómo se instala, el archivo, qué preparar antes y los riesgos. **Abrir Terminal** sigue.
3. Terminal (`monitor/firmware/Instalar-firmware.command`) baja el archivo a la carpeta del aparato en `$HOME/_LAB/Devices` si no está (con tu `gh`), muestra su SHA-256, explica cada paso y **no escribe nada hasta que escribas SI** (en el brainž, el nombre del disco).
4. Al final pregunta si arrancó bien; si dices que sí, anota la versión en el Monitor.

| Aparato | Cómo | Carpeta | Ojo |
|---|---|---|---|
| o_C viejo | `teensy_loader_cli --mcu=TEENSY32` | `o_C` | si espera, botón de la Teensy |
| ORN8 | `teensy_loader_cli --mcu=TEENSY41` | `ORN8` | no mezclar el .hex del otro o_C |
| brainž | disco USB + `sudo dd` | `Brains MOD` | encender con IZQUIERDO, USB directo (sin hub OWC), nunca Inicializar; copia los presets antes; solo sigue si hay un único disco de ~2 MB y el archivo tiene la cabecera de brainž |
| QuantiZer | copia `image.hex` a un pendrive FAT32 | `QuantiZer mod` | encender el módulo con C apretada |
| Pamela'ž | `dfu-util` | `Pamz` | fuera del rack, sin expansor, solo USB; exige el backup |
| Neutron | `dfu-util` | `Neutron MOD` | botón BOOT; guarda el original la primera vez; después autotune y guardar |

Hace falta (una vez): `brew install gh teensy_loader_cli dfu-util && gh auth login`.
Las versiones y de dónde se bajan están en el campo `firmware` de `catalogo.json`: cada entrega nueva lo actualiza.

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
