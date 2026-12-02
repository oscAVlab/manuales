#!/bin/bash
# Copia los manuales de los repos privados a este repo público (sólo las páginas, nunca el código).
# Uso: bash actualizar.sh /ruta/a/la/carpeta/con/los/repos   (por defecto: la carpeta de arriba)
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"
REPOS="${1:-$(dirname "$AQUI")}"

copia_md () {   # destino repo  (manual/ + lo listado en manual/incluir.txt)
  local dest="$AQUI/$1" src="$REPOS/$2"
  rm -rf "$dest"; mkdir -p "$dest"
  cp -r "$src/manual/." "$dest/"
  if [ -f "$src/manual/incluir.txt" ]; then
    grep -v '^\s*#' "$src/manual/incluir.txt" | while read -r p; do
      [ -z "$p" ] && continue
      mkdir -p "$dest/$(dirname "$p")"; cp -r "$src/$p" "$dest/$p"
    done
    rm -f "$dest/incluir.txt"
  fi
  # el repo de origen es privado: sin botón de GitHub ni enlaces al código
  python3 - "$dest/manual.json" <<'PY'
import json,sys
import os
p=sys.argv[1]; c=json.load(open(p,encoding='utf-8')); c['repo']=''
open(p,'w',encoding='utf-8').write(json.dumps(c,indent=2,ensure_ascii=False)+'\n')
# sólo se publican los .md que el manual usa (nada de notas internas como ARQUITECTURA o PROTOCOLO)
base=os.path.dirname(p); usados={os.path.normpath(d['archivo']) for d in c['docs']}
for r,_,fs in os.walk(base):
    for f in fs:
        rel=os.path.normpath(os.path.relpath(os.path.join(r,f),base))
        if f.endswith('.md') and rel not in usados: os.remove(os.path.join(r,f))
PY
}

rm -rf "$AQUI/brains"; mkdir -p "$AQUI/brains"; cp "$REPOS/brains-osc-av-lab/manual/index.html" "$AQUI/brains/"
rm -rf "$AQUI/oc"; mkdir -p "$AQUI/oc"; cp "$REPOS/oc-xuzu/manual/index.html" "$AQUI/oc/"
rm -rf "$AQUI/quantizer"; mkdir -p "$AQUI/quantizer"; cp "$REPOS/quantizer-osc-av-lab/manual/index.html" "$AQUI/quantizer/"
copia_md mk3  oscavlab-maschine-osc-av-lab
copia_md rack rack-osc-av-lab
echo "Listo: oc/ brains/ quantizer/ mk3/ rack/"
