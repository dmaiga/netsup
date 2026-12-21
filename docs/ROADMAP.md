# Feuille de route

> Profil : tous. Régime : vivant. Seul document avec des cases à cocher.

Rôles, parcours et priorités : [PARCOURS_UTILISATEURS.md](PARCOURS_UTILISATEURS.md). Choix techniques et décisions : [JOURNAL_DECISIONS.md](JOURNAL_DECISIONS.md). Failles citées (F1 à F13) : [SECURITY.md](architecture/SECURITY.md), section 9. Constats de départ : [audit 2026-12-20](audits/AUDIT_2026-12-20.md).

## En cours

### Phase 4 : rôles, fonctions et parcours
Ordre des [priorités du cadrage](PARCOURS_UTILISATEURS.md#5-priorités) du 2026-12-21.

Design
- [ ] Ébauche du design system et des écrans terrain et backoffice avec Claude Design ([brief](BRIEF_DESIGN_2026-12-21.md)), puis intégration dans les templates
- [ ] Compteurs de nouveautés : context processor et rafraîchissement HTMX périodique (pas d'ASGI nécessaire)

Fonctions de la direction
- [ ] Fonctions par groupes et permissions : responsable des opérations, commercial, dirigeant informé
- [ ] Navigation et accès filtrés par fonction ; admin : tout le backoffice
- [ ] Responsable des opérations en lecture seule sur les sites, les équipes et les affectations
- [ ] Espace de paramétrage réservé à l'admin (comptes, rôles, fonctions)

Visites et indicateurs
- [ ] Fréquence de visite obligatoire par site, saisie par le superviseur, à la place du quota fixe
- [ ] Indicateurs recalculés sur cette fréquence (couverture, retards, tableau de bord)
- [ ] Décider le dénominateur du taux de présence (techniciens prévus ou pointés)

Superviseur
- [ ] Écran « À visiter » : sites dont une visite est due en tête, bouton Pointer
- [ ] Barre d'onglets mobile : À visiter · Pointer · Historique · Sites et équipes
- [ ] Fréquence de visite dans la création et la modification d'un site
- [ ] Fiche technicien complète côté superviseur (identité, contact, historique)
- [ ] État de ses incidents visible dans l'historique

Responsable des opérations
- [ ] Écran « À traiter » : sites en retard, absences à couvrir, incidents ouverts, pointages suspects
- [ ] Comparaison de la position du pointage avec celle du site, seuil d'écart à fixer
- [ ] Contact du superviseur depuis chaque ligne à traiter
- [ ] Clôture d'un incident avec commentaire et auteur

Commercial
- [ ] Boîte de réception des devis et des messages, nouvelles demandes en tête, marquage « traitée »
- [ ] Adresse du prospect cliquable pour répondre depuis la messagerie professionnelle
- [ ] Notifications des nouvelles demandes envoyées aux membres de la fonction commercial

Dirigeant informé
- [ ] Résumé périodique et alertes préparés par l'application, envoyés après validation du responsable des opérations
- [ ] Écran Synthèse avec comparaison à la période précédente (ECharts)

Site public
- [ ] Bouton WhatsApp (numéro à fournir)

Organisation du code (accord du 2026-12-20, à mener au fil de la phase)
- [ ] App `rapports` : tableaux de bord, couverture, présence, rapports, incidents, « À traiter », synthèse
- [ ] Adresses regroupées en `/backoffice/` et `/terrain/`, avec redirection des anciennes
- [ ] Notifications des messages de contact déplacées de `devis` vers `vitrine`

## Ensuite

### Phase 5 : PWA des superviseurs, pointage hors ligne
- [ ] Recenser les téléphones des superviseurs (Android ou iPhone) : Background Sync n'existe pas sur iOS
- [ ] Manifeste et service worker Workbox, application installable
- [ ] API de synchronisation DRF sous /api/v1/ (session Django et CSRF), schéma OpenAPI
- [ ] Pointage hors ligne en Alpine.js avec Dexie.js, heure réelle du passage conservée, état de l'envoi visible
- [ ] UUID généré sur l'appareil, envois rejoués sans doublon, revalidation serveur du pointage (F7)
- [ ] Compléments facultatifs hors ligne : photos compressées sur l'appareil, photo de la fiche de présence, incident
- [ ] Tests Playwright du parcours hors ligne
- [ ] Mettre à jour SECURITY.md pour l'API exposée (périmètre, CORS, tests du schéma)

### Site public : contenu et mise en ligne
- [ ] Remplacer le contenu provisoire de vitrine/contenu.py (coordonnées, textes, services) par les informations de NETSUP
- [ ] Remplacer l'illustration de l'accueil par une photo NETSUP (IMAGE_ACCUEIL dans vitrine/contenu.py)
- [ ] Valider le texte de la page « Données personnelles »
- [ ] Choisir le fournisseur d'e-mail transactionnel et renseigner les variables EMAIL_*
- [ ] Servir le site public sur le domaine principal et l'espace pro sur un sous-domaine (configuration Nginx)

### Exploitation et sécurité
- [ ] Décider l'accès aux médias par ressource (superviseur limité aux photos de ses sites)
- [ ] Choisir le serveur de suivi des erreurs : Sentry hébergé ou GlitchTip sur le VPS
- [ ] Sur le VPS : générer la paire GPG sur le poste local, installer les scripts de sauvegarde en cron, tester une restauration (SECURITY section 8)
- [ ] Classer les données dans SECURITY section 1, dont les demandes de devis et de contact
- [ ] Export des rapports (CSV ou PDF), généré par la file de tâches

### Avant la mise en production
- [ ] Créer docs/GO_LIVE.md et docs/RUNBOOK_INCIDENT.md
- [ ] Renseigner les statuts de SECURITY.md
- [ ] Déclaration des traitements de données personnelles à l'APDP

## Fait

- [x] Phase 0, sécuriser l'existant : rôle exigé sur chaque vue, actions d'écriture en POST, secrets obligatoires, réglages HTTPS, validation des entrées, pointage limité aux techniciens du site, commandes d'amorçage sans données réelles, tests de permission (F1, F2, F5 à F8, F11, F13)
- [x] Phase 1, socle technique : Django 5.2 LTS (F3), ruff, pytest et pip-audit en CI, services et indicateurs centralisés, stockage via STORAGES, médias privés (F4), taille des envois (F12), django-axes (F9), /health, logs JSON, SDK Sentry, file de tâches django-q2, scripts de déploiement et de sauvegarde
- [x] Phase 2, socle frontend : Vite, Tailwind CSS v4, Basecoat, HTMX, Alpine.js, Lucide embarqué (F10), toutes les pages réécrites ; création de technicien et modification de compte corrigées
- [x] Phase 3, site vitrine : pages publiques, formulaires de devis et de contact protégés, notification par e-mail, connexion déplacée à `/connexion/`
- [x] QR codes imprimés pris en charge (`/scan/<id>/`, retour au pointage après connexion)
- [x] Cadrage des rôles et des parcours utilisateurs (2026-12-21)

## Reporté
- CRM commercial (suivi, relances, montants) : V2, la boîte de réception suffit pour démarrer.
- Fonctions RH, comptabilité et stock de la direction ; gestion administrative et RH des techniciens : après la V1, voir [SPECIFICATION_FONCTIONNELLE.md](SPECIFICATION_FONCTIONNELLE.md), section 9.
- App `personnel` pour les techniciens : à reconsidérer quand les fonctions RH arrivent ; le superviseur gère ses techniciens dans l'existant.
- Remplacement du système de fichiers par un stockage objet en production : le code y est préparé.
- Tabulator : seulement pour une vraie grille éditable de plusieurs milliers de lignes.
- Celery et Redis : seulement si le volume de tâches dépasse la file django-q2.
