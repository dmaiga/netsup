# Architecture

> Profil : Architecte applicatif. Régime : vivant (mis à jour dans le même commit que le changement qu'il décrit).

## Vue d'ensemble
Monolithe Django. Aujourd'hui : les superviseurs font les visites de contrôle des sites (pointage des techniciens, qualité, incidents, photos, GPS) ; la direction suit ces contrôles par des tableaux de bord et des rapports. Cible de la V1 (décidée au [journal](../JOURNAL_DECISIONS.md) le 2026-12-20) : site vitrine avec demande de devis sur le domaine principal ; backoffice rendu côté serveur et PWA des superviseurs sur un sous-domaine. Plan de livraison : [ROADMAP.md](../ROADMAP.md). Le besoin métier détaillé est dans [SPECIFICATION_FONCTIONNELLE.md](../SPECIFICATION_FONCTIONNELLE.md).

## Composants et flux
- users : utilisateurs et rôles, connexion par téléphone (users/backend.py), techniciens, tableaux de bord, rapports, gestion du personnel.
- sites : sites (code et QR code générés à la création), affectations technicien et site.
- controles : formulaire de contrôle avec pointage nominal, historique, scan QR.
- Flux principal : le superviseur ouvre un site (liste ou QR code), saisit le contrôle et le pointage ; le contrôle alimente les vues de la direction.
- Stockage des fichiers : système de fichiers (media/) en développement, stockage objet ultérieurement.
- Apps cibles : vitrine, devis, controles, sites, rapports, puis rh. Existent : users, sites, controles, vitrine (site public, messages de contact) et devis (demandes de devis).
- Site public à la racine (`/`), connexion de l'espace pro à `/connexion/`. Contenu provisoire dans vitrine/contenu.py.
- Demande de devis ou message reçu : enregistrement, puis e-mail de notification envoyé par la file de tâches.
- PWA : seul le parcours « faire un contrôle » fonctionne hors ligne (Dexie.js), synchronisé par l'API DRF sous /api/v1/ ; le reste passe par le rendu serveur et HTMX.

## Règles métier et rôles
- Rôles : superviseur, administration, direction (champ `role` de users.User).
- <à renseigner : règles métier et droits par rôle>

## Dépendances externes
- Aucune ressource chargée depuis un CDN : Tailwind, Basecoat, HTMX, Alpine.js, Lucide, la police et le lecteur de QR code sont compilés par Vite (frontend/, sortie frontend/dist, lue par django-vite).
- Navigateur : caméra (scan des QR codes) et géolocalisation (position du contrôle).
- <à renseigner>

## Décisions structurantes
Voir [JOURNAL_DECISIONS.md](../JOURNAL_DECISIONS.md). Une décision qui engage l'architecture est remontée en ADR.
