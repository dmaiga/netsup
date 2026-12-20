# Feuille de route

> Profil : tous. Régime : vivant. Seul document avec des cases à cocher.

Périmètre de la V1 et choix techniques : [JOURNAL_DECISIONS.md](JOURNAL_DECISIONS.md) (entrées du 2026-12-20). Failles citées (F1 à F13) : [SECURITY.md](architecture/SECURITY.md), section 9. Détail des constats : [audit 2026-12-20](audits/AUDIT_2026-12-20.md).

Ordre des phases : du moins risqué au plus risqué. Une phase ne commence que si la précédente est livrée, sauf mention contraire.

## En cours

### Phase 0 : sécuriser l'existant
- [x] F1 : `@login_required` sur les vues de gestion des comptes
- [x] F2 : contrôle de rôle centralisé (décorateur ou mixin) sur tout le backoffice
- [x] Tests de permission par rôle sur chaque vue (anonyme, superviseur, administration, direction)
- [x] F5 : actions d'écriture en POST (désactivation, suppression, retrait d'affectation, résolution d'incident)
- [x] F6 : démarrage refusé sans `SECRET_KEY` hors debug ; `URL_QR` lu dans l'environnement
- [x] F8 : réglages HTTPS (HSTS, redirection SSL, cookies sécurisés)
- [x] F11 : validation par formulaire dans `admin_site_detail` et `couverture_hebdo`
- [x] F13 : retirer les données personnelles réelles et le mot de passe faible des commandes d'amorçage ; supprimer les commandes `old_seed_*`

## Ensuite

### Phase 1 : socle technique
- [x] F3 : Django 5.2 LTS, sqlparse, setuptools et Pillow à jour ; `check --deploy` propre (sauf HSTS des sous-domaines, volontaire)
- [x] `ruff check --fix` sur tout le code, retrait de `tomlkit`
- [x] CI : ruff et pip-audit en plus des tests
- [x] pytest-django
- [x] Couche de services par domaine ; enregistrement d'un contrôle dans une transaction atomique
- [x] Une seule définition de la semaine et du quota (controles/indicateurs.py)
- [ ] Décider le plafonnement de la couverture et le dénominateur du taux de présence
- [x] `STORAGES` avec django-storages (système de fichiers en développement)
- [x] F4 : médias privés servis par Nginx (X-Accel-Redirect) après contrôle de connexion
- [ ] Décider l'accès aux médias par ressource (superviseur limité aux photos de ses sites)
- [x] F12 : taille maximale des fichiers envoyés
- [x] F9 : django-axes sur la connexion
- [x] Endpoint /health, logs JSON sans donnée confidentielle
- [x] Suivi des erreurs : SDK installé (SENTRY_DSN)
- [ ] Choisir le serveur de suivi des erreurs : Sentry hébergé ou GlitchTip sur le VPS
- [x] File de tâches : django-q2 (service deploy/netsup-qcluster.service)
- [x] Scripts de sauvegarde chiffrée, de rapatriement et de vérification (deploy/)
- [ ] Sur le VPS : générer la paire GPG sur le poste local, installer les scripts en cron, tester une restauration (SECURITY section 8)

### Phase 2 : socle frontend
- [x] Vite avec django-vite, Tailwind CSS v4, Basecoat UI
- [x] Lucide embarqué, version figée (F10)
- [x] HTMX, Alpine.js, django-template-partials
- [x] Gabarits de base Basecoat : racine, backoffice, superviseur (le gabarit du site public vient en phase 3)
- [x] Réécriture des templates daisyUI existants en Basecoat (coût accepté au journal)

### Phase 3 : site vitrine et demande de devis
- [x] Apps `vitrine` et `devis` ; site public à la racine, connexion déplacée à `/connexion/`
- [x] Pages accueil, devis, contact, remerciement, données personnelles
- [x] Formulaires de devis et de contact : prénom, nom, e-mail, téléphone, besoin ; champ piège anti-robots, 5 envois par heure et par adresse IP
- [x] Notification par e-mail via la file de tâches (destinataires : NOTIFICATIONS_EMAIL)
- [ ] Remplacer le contenu provisoire de vitrine/contenu.py (coordonnées, textes, services) par les informations de NETSUP
- [ ] Remplacer l'illustration de l'accueil par une photo NETSUP (IMAGE_ACCUEIL dans vitrine/contenu.py)
- [ ] Valider le texte de la page « Données personnelles »
- [ ] Choisir le fournisseur d'e-mail transactionnel et renseigner les variables EMAIL_*
- [ ] Classer les données de devis et de contact dans SECURITY section 1
- [ ] Servir le site public sur le domaine principal et l'espace pro sur un sous-domaine (configuration Nginx)

### Phase 4 : backoffice d'exploitation
- [ ] Backoffice sur un sous-domaine, en HTMX
- [ ] Traitement des devis reçus : écran du backoffice ; statuts provisoires nouvelle, en cours, traitée (consultables dès maintenant dans /admin/) <à renseigner : circuit de traitement>
- [ ] Tableaux rendus par le serveur (tri, filtres, pagination)
- [ ] Tableaux de bord ECharts (couverture, présence, incidents, qualité)
- [ ] Écran d'activité des superviseurs
- [ ] Export des rapports (CSV ou PDF), généré par la file de tâches
- [x] Création et modification de technicien (formulaire du backoffice)

### Phase 5 : PWA des superviseurs
- [ ] Recenser les téléphones des superviseurs (Android ou iPhone) : Background Sync n'existe pas sur iOS
- [ ] Manifeste et service worker Workbox, application installable
- [ ] API de synchronisation DRF sous /api/v1/ (session Django et CSRF), schéma OpenAPI
- [ ] Parcours « faire un contrôle » hors ligne en Alpine.js avec Dexie.js
- [ ] UUID généré sur l'appareil, envois rejoués sans doublon, revalidation serveur du pointage (F7)
- [ ] Photos compressées sur l'appareil, photo de la fiche de présence
- [ ] QR code et scan : URL encodée correcte, accès à la page de scan, redirection vers la connexion
- [ ] Tests Playwright du parcours hors ligne
- [ ] Mettre à jour SECURITY.md pour l'API exposée (périmètre, CORS, tests du schéma)

### Avant la mise en production
- [ ] Créer docs/GO_LIVE.md et docs/RUNBOOK_INCIDENT.md
- [ ] Renseigner les statuts de SECURITY.md, dont la classification des données
- [ ] Déclaration des traitements de données personnelles à l'APDP

## Reporté
- Gestion administrative et RH (profils RH, contrats, congés) : après la V1, voir [SPECIFICATION_FONCTIONNELLE.md](SPECIFICATION_FONCTIONNELLE.md), section 9.
- Remplacement du système de fichiers par un stockage objet en production : le moment reste à décider ; le code y est préparé en phase 1.
- Tabulator : seulement pour une vraie grille éditable de plusieurs milliers de lignes.
- Celery et Redis : seulement si le volume de tâches dépasse la file PostgreSQL.
