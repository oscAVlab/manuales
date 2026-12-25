# Novedades v0.26 a v0.34

Lo que cambió desde el [Mapa de controles](#mapa) (v0.24-v0.25). Todo se ha probado solo en simulación, aún no con la MK3 real.

## Tocar clips
- **SLIP** (v0.26, v0.31): en LOOP, SCRUB, CHOP y POLY, al soltar el pad el clip sigue donde estaría si no lo hubieras tocado, como en Arsenal.
- **LOOP como Arsenal** (v0.32): el loop se parte en 16 pads. Mantén **dos pads** = loop entre ellos. Al soltar vuelve el loop original (con SLIP).

## Live responde al instante
- **Aviso por MIDI** (v0.28): el puente avisa a Live por el puerto virtual **oscAVlab MK3 Control** (canal 16, CC 119) y Live aplica los comandos al momento. Ponlo como **Input** del Control Surface oscAVlab_MK3. Si falta, la pantalla lo avisa; sin él todo funciona igual con unos 100 ms de retraso.
- **Reconexión sola** (v0.27): si Live o el puente se reinician, se vuelven a encontrar sin quitar y poner el Control Surface.
- **Cabezal rápido** (v0.29): la posición de la canción llega al instante y las pantallas van a 30 fps.
- **Barra de estado de Live** (v0.31): abajo en Live se ve lo que estás controlando (el knob y su valor, el pad del clip).

## Colores
- **Temas** (v0.30): **LILA** (por defecto), MARCA (turquesa), MORADO, GLOW (color de la pista) y MONO. También colorean los pads.
- Grises neutros y fondos negros en las pantallas; la onda del audio va en gris (v0.26.1, v0.29.1, v0.30).
- Si el dibujo va lento, la pantalla lo avisa (v0.30).

## Nombre nuevo y JAM (v0.33, v0.34)
- El MK3 ahora se llama **Ableton Live Script (maschine mk3)**.
- Hay una versión para la **Maschine JAM**, con su propio script de Live (**oscAVlab_JAM**) y su propio manual. Las dos pueden ir a la vez.
