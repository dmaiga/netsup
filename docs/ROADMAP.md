# Feuille de route

> Profil : tous. Régime : vivant. Seul document avec des cases à cocher.

## En cours
Ordre issu de l'[audit 2026-12-20](audits/AUDIT_2026-12-20.md), section 5.
- [ ] Failles critiques F1 et F2, avec tests de permission ([SECURITY.md](architecture/SECURITY.md), section 9)
- [ ] Faille F3 : passer à Django 5.2 LTS, mettre à jour sqlparse et setuptools
- [ ] Failles élevées F4 à F8
- [ ] QR code et scan : URL encodée, lien vers la page de scan, redirection vers la connexion (audit section 1)
- [ ] Photo de la fiche de présence dans le formulaire de contrôle
- [ ] Création et modification de technicien côté backoffice (champ `type_contrat` inexistant)
- [ ] Décider et écrire les définitions de la semaine, de la couverture et du taux de présence, puis les appliquer partout

## Ensuite
- [ ] Failles moyennes F9 à F13
- [ ] Refactorisation en services et contrôle d'accès centralisé (audit section 3)
- [ ] Lint ruff et audit des dépendances dans la CI
- [ ] Export des rapports (CSV ou PDF)
- [ ] Écran d'activité des superviseurs
- [ ] PWA pour les superviseurs ([décision](JOURNAL_DECISIONS.md))
- [ ] Configuration 12-factor complète : `URL_QR` sorti de settings.py, démarrage refusé sans `SECRET_KEY` hors debug
- [ ] Préparer le passage au stockage objet : séparer médias publics et fichiers privés
- [ ] Endpoint /health et logs JSON (socle de [CONVENTIONS.md](../rules/CONVENTIONS.md))
- [ ] Renseigner la classification des données et les statuts de [SECURITY.md](architecture/SECURITY.md)
- [ ] Avant la mise en production : créer docs/GO_LIVE.md et docs/RUNBOOK_INCIDENT.md

## Reporté
- V2 gestion RH (profils RH, congés) : hors périmètre V1, voir [SPECIFICATION_FONCTIONNELLE.md](SPECIFICATION_FONCTIONNELLE.md), section 9.
- Remplacement du système de fichiers par un stockage objet : ultérieurement, le système de fichiers suffit en développement.
