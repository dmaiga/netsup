# Journal de décisions

> Profil : Architecte applicatif. Régime : journal (ajout seul, jamais réécrit).

Une entrée par décision : date, décision, raison en une ligne, renvoi vers l'ADR ou le document concerné. Une décision consignée après coup porte sa date réelle et la mention « consignée le » suivi de la date. Une décision renversée donne une nouvelle entrée, pas une modification de l'ancienne. Une décision qui engage l'architecture est remontée en ADR.

## Entrées

- 2026-12-20 : adoption du squelette de documentation, niveau léger. L'ancien README.md devient [SPECIFICATION_FONCTIONNELLE.md](SPECIFICATION_FONCTIONNELLE.md), models.txt est supprimé. Raison : une carte des documents à la racine et une seule source de vérité (models.txt recopiait le code). Voir [README.md](../README.md).
- 2026-12-20 : le projet reste sur Django. Raison : choix du propriétaire. Voir [ARCHITECTURE.md](architecture/ARCHITECTURE.md).
- 2026-12-20 : interface direction rendue côté serveur (SSR). Raison : choix du propriétaire. Voir [ARCHITECTURE.md](architecture/ARCHITECTURE.md).
- 2026-12-20 : une PWA est retenue pour les superviseurs. Raison : choix du propriétaire, usage terrain sur mobile. Voir [ROADMAP.md](ROADMAP.md).
- 2026-12-20 : configuration 12-factor. Raison : choix du propriétaire. Voir [CONVENTIONS.md](../rules/CONVENTIONS.md).
- 2026-12-20 : stockage des fichiers sur le système de fichiers en développement, remplacé ultérieurement par un stockage objet. Raison : choix du propriétaire. Voir [CONVENTIONS.md](../rules/CONVENTIONS.md).
- 2026-12-20 : hébergement sur VPS. Raison : choix du propriétaire. Voir [CONVENTIONS.md](../rules/CONVENTIONS.md).
- 2026-12-20 : périmètre de la V1 : site vitrine avec demande de devis, PWA des superviseurs pour les contrôles, backoffice d'exploitation des données (devis, contrôles, rapports). La gestion administrative et RH vient ensuite. Raison : choix du propriétaire ; ce périmètre élargit celui de [SPECIFICATION_FONCTIONNELLE.md](SPECIFICATION_FONCTIONNELLE.md), centrée sur le contrôle. Voir [ROADMAP.md](ROADMAP.md).
- 2026-12-20 : monolithe Django, une app par domaine (vitrine, devis, controles, sites, rapports, puis rh). Site vitrine sur le domaine principal, backoffice et PWA sur un sous-domaine. Raison : un seul développeur, cookies et exposition séparés. Voir [ARCHITECTURE.md](architecture/ARCHITECTURE.md).
- 2026-12-20 : montée de Django 4.2 vers Django 5.2 LTS, avec PostgreSQL. Raison : la 4.2 n'a plus de correctifs de sécurité depuis avril 2026, la 5.2 est supportée jusqu'en avril 2028. Voir [audit 2026-12-20](audits/AUDIT_2026-12-20.md), faille F3.
- 2026-12-20 : rendu serveur par les templates Django, HTMX pour les interactions avec le serveur, Alpine.js pour les interactions locales, pour le backoffice et le site vitrine. Raison : une seule logique côté serveur, peu de JavaScript à maintenir. Voir [ARCHITECTURE.md](architecture/ARCHITECTURE.md).
- 2026-12-20 : fragments réutilisables avec django-template-partials et `{% include ... only %}`, pas django-components. Raison : HTMX a besoin de fragments, pas d'une couche de composants dont l'API change encore souvent.
- 2026-12-20 : Tailwind CSS v4 et Basecoat UI. Raison : choix du propriétaire pour l'apparence shadcn ; le coût accepté est la réécriture de tous les templates actuels en daisyUI, et une bibliothèque jeune à petite communauté.
- 2026-12-20 : Lucide embarqué dans le build avec une version figée, plus de chargement depuis un CDN. Raison : audit 2026-12-20, faille F10.
- 2026-12-20 : Apache ECharts pour les graphiques, importé partiellement via Vite. Raison : tableaux de bord riches sans charger toute la librairie.
- 2026-12-20 : tableaux du backoffice rendus par le serveur avec HTMX (tri, filtres, pagination) ; Tabulator reporté. Raison : un seul modèle de tableau ; Tabulator seulement pour une vraie grille éditable de plusieurs milliers de lignes.
- 2026-12-20 : Vite pour la compilation frontend. Raison : nécessaire pour bundler la PWA (Workbox, Dexie) et ECharts.
- 2026-12-20 : PWA des superviseurs avec Workbox et IndexedDB via Dexie.js ; le hors-ligne est limité au parcours « faire un contrôle », écrit en Alpine.js côté navigateur ; tout le reste demande le réseau. Raison : réseau incertain sur les sites, HTMX ne fonctionne pas hors ligne, la synchronisation est la partie la plus risquée du projet.
- 2026-12-20 : synchronisation par Django REST Framework, quelques routes sous /api/v1/, authentification par la session Django et le jeton CSRF (pas de JWT), UUID généré sur l'appareil pour chaque contrôle, revalidation complète côté serveur, photos compressées sur l'appareil. Raison : même domaine, envois rejoués sans doublon, faille F7 de l'audit.
- 2026-12-20 : tâches asynchrones par une file stockée dans PostgreSQL (librairie à choisir entre Procrastinate et django-q2) ; Celery et Redis reportés. Raison : pas de Redis à exploiter ni à sauvegarder sur un seul VPS pour le volume de la V1.
- 2026-12-20 : déploiement Gunicorn et Nginx ; médias privés servis par Nginx (X-Accel-Redirect) après contrôle d'accès dans Django. Raison : audit 2026-12-20, faille F4.
- 2026-12-20 : stockage par django-storages compatible S3, branché via STORAGES dès maintenant (système de fichiers en développement). Raison : préparer le stockage objet décidé plus haut sans toucher au code métier.
- 2026-12-20 : outillage de base : django-axes (tentatives de connexion), pytest-django, Playwright pour le parcours hors ligne, ruff et pip-audit dans la CI, suivi des erreurs (Sentry ou GlitchTip, à choisir). Raison : failles F3 et F9 de l'audit, et un parcours hors ligne impossible à tester à la main de façon fiable.
- 2026-12-20 : « la semaine » des indicateurs est la semaine civile, du lundi au dimanche, partout (tableau de bord, couverture, détail d'un site, rapport de présence) ; le quota reste de 2 visites par site. Raison : alignement sur la couverture hebdomadaire existante, qui était le seul calcul conforme ; le tableau de bord excluait le lundi avant l'heure courante et le détail d'un site comptait sur 7 jours glissants. Décision prise par délégation du propriétaire pour les phases 0 à 2. Le plafonnement de la couverture et le dénominateur du taux de présence restent à décider. Voir [audit 2026-12-20](audits/AUDIT_2026-12-20.md), section 1.
