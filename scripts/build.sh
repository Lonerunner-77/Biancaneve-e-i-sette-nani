#!/usr/bin/env bash
# Rigenera agents/ dalle schede e gli zip per claude.ai.
# La fonte è una sola: skills/biancaneve-e-i-sette-nani/. Non modificare agents/ a mano.
set -euo pipefail
cd "$(dirname "$0")/.."
SKILL=skills/biancaneve-e-i-sette-nani
EN=en/skills/snow-white-and-the-seven-dwarfs   # edizione inglese, stessa struttura

rm -f agents/*.md
for f in "$SKILL"/schede/*.md; do
  case "$(basename "$f")" in biancaneve-bianca.md) continue ;; esac  # BIANCANEVE non è un agente
  cp "$f" agents/
done
mkdir -p en/agents
rm -f en/agents/*.md
for f in "$EN"/cards/*.md; do
  case "$(basename "$f")" in snow-white.md) continue ;; esac
  cp "$f" en/agents/
done

# Crea dist/<nome>.zip dalla cartella <genitore>/<nome>.
# - Lo zip contiene anche le voci delle cartelle: senza, claude.ai rifiuta il caricamento
#   («lo zip deve contenere un file SKILL.md»). Provato il 10 novembre 2026.
# - Date fisse e nomi in ordine: lo stesso contenuto dà sempre lo stesso zip.
# - I file nascosti (.DS_Store e simili) restano fuori.
zip_skill() {
  local genitore=$1 nome=$2 tmp
  tmp=$(mktemp -d)
  cp -r "$genitore/$nome" "$tmp/"
  find "$tmp/$nome" -name '.*' -prune -exec rm -rf {} +
  find "$tmp/$nome" -exec touch -t 202601010000.00 {} +
  rm -f "dist/$nome.zip"
  (cd "$tmp" && find "$nome" | LC_ALL=C sort | TZ=UTC zip -X -q -@ "$OLDPWD/dist/$nome.zip")
  rm -rf "$tmp"
}

mkdir -p dist
zip_skill skills biancaneve-e-i-sette-nani
zip_skill en/skills snow-white-and-the-seven-dwarfs
zip_skill strumenti/skills nani-strumenti
zip_skill en/tools/skills dwarves-tools          # nani-strumenti in inglese   # il secondo plugin: una skill sola, un file per strumento
echo "agents/: $(ls agents | wc -l) file · en/agents/: $(ls en/agents | wc -l) file · zip: $(ls dist/*.zip | xargs -n1 basename | tr '\n' ' ')"
