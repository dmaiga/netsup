# Conventions NETSUP

> Profil : DevOps et Architecte applicatif. Régime : vivant (mis à jour dans le même commit que le code concerné).

## Paramètres du projet
Configuration choisie au démarrage, pas l'état du projet.
- Langue du code : français sans accents. Les documents Markdown gardent leurs accents.
- Vocabulaire du propriétaire : noms par défaut du skill (rules, docs, architecture) ; applications Django users, sites, controles.
- Stack : actuelle Django 4.2, templates avec Tailwind et daisyUI par CDN ; cible décidée au [journal](../docs/JOURNAL_DECISIONS.md) le 2026-12-20 : Django 5.2 LTS, Python 3.13, PostgreSQL (SQLite en développement), templates Django, django-template-partials, HTMX, Alpine.js, Tailwind CSS v4, Basecoat UI, Lucide, ECharts, Vite, Workbox, Dexie.js, Django REST Framework, file de tâches PostgreSQL, Gunicorn et Nginx.
- Lecteurs de la documentation : les agents entre les sessions, et le propriétaire en cas de problème.
- Niveau, type de projet, criticité : léger, PROFESSIONAL, standard.
- Hébergement par environnement : VPS (serveur maîtrisé).
- Données personnelles : oui (classification dans [SECURITY.md](../docs/architecture/SECURITY.md), section 1). API exposée : oui à partir de la PWA, limitée à la synchronisation, même domaine. Dépendances externes : CDN Tailwind, daisyUI, Lucide et Google Fonts aujourd'hui, embarqués par Vite à terme ; fournisseur d'e-mail transactionnel. Tâches asynchrones : oui (file PostgreSQL). Réplication : non.
- Palier de supervision : aucun (noyau minimal obligatoire).

## Objectif
Chaque site est contrôlé au moins deux fois par semaine et la direction en suit le résultat ; les demandes de devis reçues par le site vitrine sont traitées dans le backoffice. Le détail métier va dans ARCHITECTURE.md.

## Socle technique
- Configuration 12-factor : secrets et paramètres hors du code, démarrage refusé si une valeur obligatoire manque.
- Logs structurés en JSON, endpoint /health public minimal.
- Si Django : modèle User personnalisé défini avant la première migration.
- Si API exposée : versionnée (/api/v1/), schéma OpenAPI généré par le backend.
- UUID pour les identifiants exposés, dates en UTC au format ISO 8601.
- Monolithe organisé par domaines métier tant que le besoin de séparer n'est pas démontré.

## Stockage et fichiers
- Zones distinctes : assets statiques, médias publics, fichiers privés.
- Jamais de pièce d'identité ni d'export sensible dans une zone publique.
- Contrôles à l'ingestion (type, taille, nom) avant tout enregistrement.
- Système de fichiers en développement, remplacé ultérieurement par un stockage objet : le code passe par l'API de stockage de Django, jamais par des chemins disque.
- Tout média est privé : servi par `netsup.views.media_protege`, jamais directement par le serveur web. Les champs image utilisent `CheminAleatoire` et `valider_taille_image` (netsup/fichiers.py).
- Toute vue protégée porte `backoffice_requis` ou `superviseur_requis` (users/permissions.py) et a son test d'accès dans users/tests/test_permissions.py.

## Interface
- Composants Basecoat (apparence shadcn) : classes `btn`, `card`, `input`, `select`, `textarea`, `table`, `badge`, `alert`, `dialog`, variantes par `data-variant` et `data-size`. Pas de daisyUI ni de CDN.
- Éléments répétés dans users/templates/composants/ (champ, formulaire, pagination, indicateur, fiche de contrôle…), inclus avec `only`.
- Interactions locales en Alpine.js, échanges avec le serveur en HTMX (jeton CSRF ajouté automatiquement).
- Icônes Lucide : toute nouvelle icône est ajoutée à frontend/src/icones.js.
- Couleur principale et marque définies une seule fois dans frontend/src/main.css.

## Code
- La logique métier vit dans des services explicites, pas dans les vues, templates ni serializers.
- Les écritures liées sont atomiques. Les contraintes critiques sont garanties en base quand le moteur le permet.
- Une règle n'existe qu'à un endroit. Pas d'abstraction sans besoin actuel.
- Docstrings sans historique ni date : le pourquoi d'une décision va dans JOURNAL_DECISIONS.md.

## Git
- Un commit par changement logique, message court à l'impératif.
- Une branche par lot, fusionnée dans la branche de base puis supprimée.
- Jamais --no-verify. Aucun commit automatique : seul l'utilisateur ou la règle du projet le déclenche.

## Qualité minimale
- Tester les règles métier, permissions, transactions et contraintes de concurrence.
- Suite complète verte, lint et format propres (ruff), dépendances sans vulnérabilité connue (pip-audit) avant tout push. La CI GitHub Actions (.github/workflows/django.yml) relance ces contrôles, `check` et `makemigrations --check` à chaque push sur main et à chaque pull request.
- Aucun secret ni donnée personnelle réelle dans le dépôt.
- Règle métier ambiguë : la rendre visible et demander une décision plutôt que l'inventer.

## Règles promues
Règles issues du journal d'incidents (3 occurrences, ou première occurrence si sécurité ou perte de données). Chaque règle : énoncé sans date, lien vers l'entrée du journal.

## Hors de ce fichier
Règles métier et rôles : ARCHITECTURE.md. Régimes et journaux : skill regles-docs. Historique et état : ROADMAP.md et JOURNAL_DECISIONS.md.
