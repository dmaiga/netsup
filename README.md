# NETSUP

Application Django qui permet aux superviseurs de faire les visites de contrôle des sites, et à la direction de les suivre par des rapports.

## Installer et lancer
Prérequis : Python 3.13 (version de la CI). Avec `DEBUG=True`, la base est SQLite ; sinon PostgreSQL via les variables `DB_*`.

```
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
echo "DEBUG=True" > .env
python manage.py migrate
python manage.py runserver
```

Tests : `DEBUG=True coverage run manage.py test && coverage report`.

## Quel document ouvrir

| Tu veux | Ouvre |
|---|---|
| Savoir comment on code ici | [rules/CONVENTIONS.md](rules/CONVENTIONS.md) |
| Savoir ce qui reste à faire | [docs/ROADMAP.md](docs/ROADMAP.md) |
| Comprendre le besoin métier (V1.1) | [docs/SPECIFICATION_FONCTIONNELLE.md](docs/SPECIFICATION_FONCTIONNELLE.md) |
| Comprendre comment c'est construit | [docs/architecture/ARCHITECTURE.md](docs/architecture/ARCHITECTURE.md) |
| Vérifier la sécurité, les sauvegardes | [docs/architecture/SECURITY.md](docs/architecture/SECURITY.md) |
| Retrouver pourquoi on a décidé X | [docs/JOURNAL_DECISIONS.md](docs/JOURNAL_DECISIONS.md) |
| Voir les erreurs déjà rencontrées | [docs/JOURNAL_INCIDENTS.md](docs/JOURNAL_INCIDENTS.md) |
| Lire les audits (figés, datés) | [docs/audits/](docs/audits/) |

## Correspondance avec le skill
- Arborescence du skill reprise telle quelle (rules/, docs/, docs/architecture/, docs/audits/).
- docs/SPECIFICATION_FONCTIONNELLE.md = ancien README.md (documentation V1.1), propre au projet, sans équivalent dans le skill. Figé daté.
