# Paneles dark osc[AV]lab — vinilo v0.2

Ahora son dos plots separados, cada uno a escala 1:1:

| Carpeta | Qué lleva | Tamaño |
|---|---|---|
| `neutron/` | Neutron | 418 × 140,5 mm |
| `eurorack/` | Just Friends, brainž, quantižer, ORN8, Pamela'ž y Pexp-1 | 365,1 × 140,5 mm |

Las placas son las de la v0.1, separadas, con un arreglo en el Neutron: el botón KEY TRK y su cinta "G: MODO" estaban 10 mm corridos. Ahora están donde va el botón real (medido con la foto).

## Qué pedir en la imprenta (en cada carpeta)
- Vinilo polimérico mate con laminado mate.
- Imprimir `tira-impresion.pdf` al 100 %. Lleva 2 mm de sangrado por placa.
- Cortar por contorno con `tira-corte.pdf`. La línea magenta de 0,25 pt (CutContour) marca el contorno de cada placa y los agujeros, con la holgura de +0,4 mm ya incluida.
- `tira-completa.svg` tiene las dos capas (Impresion y CutContour), por si la imprenta lo pide en un solo archivo.

## Antes de mandar a imprimir
1. Imprime `prueba-papel-A4.pdf` al 100 % ("tamaño real", sin ajustar). La regla de abajo debe medir 100 mm. El Neutron va en dos hojas A4 que comparten 12 mm.
2. Recorta cada placa en papel y ponla sobre el módulo. Si algún agujero no calza, avisa cuál y cuántos mm se corre.

## Al pegar
Saca perillas y tuercas, pega el vinilo y vuelve a montar todo.

`paneles.py` genera las dos carpetas: `python3 paneles.py <salida>`.
