#!/usr/bin/env bash
# Noyau minimal de supervision : code de sortie non nul si la dernière sauvegarde a plus de 26 h.
# À brancher sur cron avec un envoi d'alerte (mail, webhook).
set -euo pipefail
TEMOIN="${SAUVEGARDE_DOSSIER:-/srv/netsup/sauvegardes}/derniere-sauvegarde"
[ -f "$TEMOIN" ] || { echo "Aucune sauvegarde trouvée" >&2; exit 1; }
AGE=$(( $(date -u +%s) - $(cat "$TEMOIN") ))
[ "$AGE" -le $((26 * 3600)) ] || { echo "Dernière sauvegarde trop ancienne : ${AGE}s" >&2; exit 1; }
