# Architecture

> Profil : Architecte applicatif. Régime : vivant (mis à jour dans le même commit que le changement qu'il décrit).

## Vue d'ensemble
Monolithe Django. Les superviseurs font les visites de contrôle des sites (pointage des techniciens, qualité, incidents, photos, GPS) ; la direction suit ces contrôles par des tableaux de bord et des rapports. Interface direction rendue côté serveur ; une PWA est prévue pour les superviseurs. Le besoin métier détaillé est dans [SPECIFICATION_FONCTIONNELLE.md](../SPECIFICATION_FONCTIONNELLE.md).

## Composants et flux
- users : utilisateurs et rôles, connexion par téléphone (users/backend.py), techniciens, tableaux de bord, rapports, gestion du personnel.
- sites : sites (code et QR code générés à la création), affectations technicien et site.
- controles : formulaire de contrôle avec pointage nominal, historique, scan QR.
- Flux principal : le superviseur ouvre un site (liste ou QR code), saisit le contrôle et le pointage ; le contrôle alimente les vues de la direction.
- Stockage des fichiers : système de fichiers (media/) en développement, stockage objet ultérieurement.

## Règles métier et rôles
- Rôles : superviseur, administration, direction (champ `role` de users.User).
- <à renseigner : règles métier et droits par rôle>

## Dépendances externes
- CDN chargés par les templates : Tailwind, daisyUI, Lucide, Google Fonts.
- <à renseigner>

## Décisions structurantes
Voir [JOURNAL_DECISIONS.md](../JOURNAL_DECISIONS.md). Une décision qui engage l'architecture est remontée en ADR.
