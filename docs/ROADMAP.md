# Feuille de route

> Profil : tous. Régime : vivant. Seul document avec des cases à cocher.

## En cours
- [ ] Corriger les failles ouvertes du registre ([SECURITY.md](architecture/SECURITY.md), section 9)
- [ ] Corriger la redirection du scan QR pour un superviseur non connecté (`scan_redirect` renvoie vers /login/, la connexion est à /)

## Ensuite
- [ ] PWA pour les superviseurs ([décision](JOURNAL_DECISIONS.md))
- [ ] Configuration 12-factor complète : `URL_QR` sorti de settings.py, démarrage refusé sans `SECRET_KEY` hors debug
- [ ] Préparer le passage au stockage objet : séparer médias publics et fichiers privés
- [ ] Endpoint /health et logs JSON (socle de [CONVENTIONS.md](../rules/CONVENTIONS.md))
- [ ] Renseigner la classification des données et les statuts de [SECURITY.md](architecture/SECURITY.md)
- [ ] Avant la mise en production : créer docs/GO_LIVE.md et docs/RUNBOOK_INCIDENT.md

## Reporté
- V2 gestion RH (profils RH, congés) : hors périmètre V1, voir [SPECIFICATION_FONCTIONNELLE.md](SPECIFICATION_FONCTIONNELLE.md), section 9.
- Remplacement du système de fichiers par un stockage objet : ultérieurement, le système de fichiers suffit en développement.
