#!/usr/bin/env bash
# Lancé depuis le poste local : tire les sauvegardes chiffrées du VPS (le serveur ne pousse rien).
# Usage : rapatrier-sauvegardes.sh utilisateur@vps /chemin/local
set -euo pipefail
SOURCE="${1:?utilisateur@vps}"
DESTINATION="${2:?dossier local}"
rsync -av --ignore-existing "$SOURCE:/srv/netsup/sauvegardes/" "$DESTINATION/"
