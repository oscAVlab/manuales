# Instalar, actualizar y solucionar problemas

Todo vive en el Mac, en `"$HOME/_LAB/Devices/Maschine MOD"`.

## Primera vez
```
brew install gh libusb
gh auth login
mkdir -p "$HOME/_LAB/Devices" && cd "$HOME/_LAB/Devices"
gh repo clone oscAVlab/oscAVlab-maschine-osc-av-lab "Maschine MOD"
cd "Maschine MOD" && git checkout claude/project-thread-94nerk
/opt/homebrew/bin/python3 -m venv .venv
zsh mac/Actualizar.command
```
`Actualizar.command` hace tres cosas:
- instala lo que necesita Python: pillow, hidapi, pyusb, python-rtmidi y pyobjc-framework-Quartz;
- copia el Remote Script **dentro** de cada Live que tengas (11, 12.3, 12.4…), y por eso pide la contraseña del Mac;
- deja ejecutables los lanzadores.

En Live: Preferencias > Link, Tempo & MIDI > Control Surface = **oscAVlab_MK3**, Input = **oscAVlab MK3 Control** (desde v0.28; el puente debe estar abierto para que aparezca), Output = None. Ese puerto solo avisa a Live de que hay un comando: con él los pads responden al instante; sin él funcionan igual, con ~100 ms de retraso.
Para los pads: en la entrada MIDI "osc[AV]lab MK3" activa **Track**.

## Actualizar a una versión nueva
Abre una **ventana nueva** de Terminal con Cmd + N. La ventana donde corre el puente está ocupada y ahí los comandos no hacen nada.
```
cd "$HOME/_LAB/Devices/Maschine MOD" && git pull && zsh mac/Actualizar.command
```
Después reinicia Live y abre `mac/osc[AV]lab MK3.command`.

## Uso diario
- Doble clic en `mac/osc[AV]lab MK3.command`. Cierra el software de NI, abre el puente y abre la vista web en http://localhost:8480.
- `mac/Restaurar NI.command` vuelve a dejar la Maschine con el software de NI.

## Ver la GUI de los plugins en la MK3
1. Abre la página de permisos:
   `open "x-apple.systempreferences:com.apple.preference.security?Privacy_ScreenCapture"`
2. Activa **Terminal**. Si no aparece, añádela con **+** desde Aplicaciones > Utilidades. Acepta reabrir Terminal.
3. En Live: Preferencias > Plug-Ins > **Auto-Open Plug-In Windows** activado, para que la ventana se abra sola.
4. En la MK3: DEVICE, elige el plugin y aprieta **VER GUI**.

## Problemas comunes
| Síntoma | Solución |
|---|---|
| Franja roja "El script de Live es viejo" | Corre `Actualizar.command` y reinicia Live |
| "no llega nada al puerto 9001" | En Live, apaga y vuelve a encender el Control Surface oscAVlab_MK3 |
| "Address already in use" | Ya hay otro puente abierto: ciérralo (Ctrl + C) o usa el lanzador, que lo cierra solo |
| El script no aparece en Live | Hay que copiarlo dentro de la app (lo hace `Actualizar.command`) y repetirlo después de cada actualización de Live |
| El EQ no muestra audio | Falta el device `m4l/oscAVlab Tap.amxd` con rol RTA después del EQ |
| Un botón no hace nada | Mira la terminal: escribe `boton: NOMBRE` cada vez que aprietas uno. Si no sale, rehaz el mapa con `.venv/bin/python mk3/learn.py` |
| VER GUI dice "Grabación de pantalla" | Falta el permiso de Terminal (ver arriba) |
| Pantallas de la MK3 con poco brillo | Pendiente. Opciones de prueba: `--luz`, `--luzbyte 6` |
