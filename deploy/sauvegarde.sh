#!/usr/bin/env bash
# Sauvegarde quotidienne sur le VPS : base et médias, chiffrés avec une clé publique GPG.
# La clé privée n'est jamais sur le serveur (vérifier : gpg --list-secret-keys ne renvoie rien).
# Variables lues dans l'environnement : DB_NAME, DB_USER, DB_HOST, DB_PORT, GPG_DESTINATAIRE,
# SAUVEGARDE_DOSSIER (défaut /srv/netsup/sauvegardes), MEDIA_DOSSIER (défaut /srv/netsup/app/media),
# SAUVEGARDE_JOURS (rétention locale, défaut 14). Mot de passe de la base : ~/.pgpass.
set -euo pipefail

: "${DB_NAME:?}" "${DB_USER:?}" "${GPG_DESTINATAIRE:?}"
DOSSIER="${SAUVEGARDE_DOSSIER:-/srv/netsup/sauvegardes}"
MEDIA="${MEDIA_DOSSIER:-/srv/netsup/app/media}"
JOURS="${SAUVEGARDE_JOURS:-14}"
HORODATAGE="$(date -u +%Y%m%dT%H%M%SZ)"

mkdir -p "$DOSSIER"
umask 077

pg_dump --format=custom --host="${DB_HOST:-localhost}" --port="${DB_PORT:-5432}" \
        --username="$DB_USER" "$DB_NAME" \
  | gpg --batch --yes --encrypt --recipient "$GPG_DESTINATAIRE" \
        --output "$DOSSIER/base-$HORODATAGE.dump.gpg"

tar -C "$(dirname "$MEDIA")" -cf - "$(basename "$MEDIA")" \
  | gpg --batch --yes --encrypt --recipient "$GPG_DESTINATAIRE" \
        --output "$DOSSIER/media-$HORODATAGE.tar.gpg"

# Témoin lu par la supervision : alerte si absent ou trop ancien
date -u +%s > "$DOSSIER/derniere-sauvegarde"

find "$DOSSIER" -name '*.gpg' -mtime +"$JOURS" -delete
