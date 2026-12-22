# Acciones escritas (v0.21)

Sistema propio de osc[AV]lab, parecido en idea a ClyphX pero con su propia sintaxis.

Escribe acciones entre llaves en el NOMBRE de un locator o de un clip (un clip "dummy" vacio
sirve). Se ejecutan cuando el cabezal pasa por el locator, o cuando el clip empieza a sonar.

```
Drop {tempo 128; mute BASS off; scene 5}
{vol PAD 70; send PAD A 40; dev PAD "Auto Filter" on}
```

Acciones (separadas por ;). PISTA = nombre (sin mayusculas/minusculas; con espacios entre
comillas) o #numero. Valores en % (0-100) salvo que se diga otra cosa.

```
  tempo 128 | tempo +2 | tempo -2       play | stop | stopall | metro on/off/toggle
  scene 5 | scene "Drop"                launch PISTA 3 | stop PISTA
  mute|solo|arm PISTA [on|off|toggle]   sel PISTA
  vol PISTA 70 | vol PISTA 0db          pan PISTA -50..50     send PISTA A 40
  dev PISTA "Device" on|off|toggle      param PISTA "Device" "Parametro" 60
  snap 3 (foto SNAP 1-16)               marker "Intro" (saltar a ese locator)
  bar 33 (saltar al compas)             loop on|off           msg "texto" (mensaje en Live)
  groove 50                             undo | redo
```

## Cuándo se ejecutan

- **Locator**: cuando el cabezal pasa por él tocando (también al saltar a él con los pads SONG si después lo cruza).
- **Clip**: cuando ese clip empieza a sonar. Un clip MIDI vacío con nombre `{...}` en una pista "dummy" sirve de botón: lánzalo desde la MK3 o desde una escena.
- Lo que se hizo sale 2,5 s en las pantallas (en rojo si alguna acción no se entendió; el resto sigue).

## Ejemplos

| Nombre | Qué hace |
|---|---|
| `Drop {tempo 128; scene Drop; metro off}` | locator: a 128, lanza la escena Drop, apaga el metrónomo |
| `{mute BASS off; vol "Pad Lead" 70; send PAD A 40}` | clip dummy: desmutea BASS, pone volumen y envío |
| `{dev BASS "Auto Filter" on; param BASS "Auto Filter" Frequency 30}` | enciende el filtro y lo cierra |
| `Break {snap 3; msg "break!"}` | recupera la foto SNAP 3 y avisa en Live |
| `{bar 65; loop on}` | salta al compás 65 y activa el loop |
