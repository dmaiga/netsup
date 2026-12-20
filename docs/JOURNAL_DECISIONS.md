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
