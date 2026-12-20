# Journal d'incidents

> Profil : DevOps. Régime : journal (ajout seul, sauf le compteur n et les règles actives).

Index de toutes les erreurs : développement, outillage, production. Une erreur de développement, même mineure, est un incident, sans post-mortem. Le journal démarre vide.

## Comment écrire
- Ajouter la ligne au moment de l'erreur, pas en fin de session.
- Format d'une ligne : `date | motif | symptôme | cause | correctif | n`
- `motif` : identifiant court en kebab-case. Chercher d'abord le motif existant : s'il existe, incrémenter `n` au lieu de créer une ligne.
- Une cellule ne contient jamais le caractère `|` : écrire « pipe » ou décrire la commande.
- En écrivant une ligne, ajouter une règle active d'une ligne (« ne pas faire X, faire Y ») s'il n'y en a pas déjà une pour ce motif.
- Promotion : à `n = 3`, la règle passe dans rules/CONVENTIONS.md, section « Règles promues », écrite sans date avec un lien vers la ligne, la ligne est marquée « promu » et la règle active est retirée d'ici. Incident de sécurité ou de perte de données : promu dès la première occurrence.
- Incident de production : en plus, un post-mortem daté dans le dossier des audits du projet, sans coupable, et une ligne ici qui y renvoie.

## Règles actives
- ruff-tri-imports-masquage : ne pas appliquer `ruff check --fix` sans relire les modules qui importent deux fois le même nom, lancer les tests juste après.
- commit-index-preexistant : ne pas commiter une partie des changements sans vérifier l'index ; lancer `git diff --cached --name-status` et lire chaque ligne avant chaque commit, et éviter `git rm` avant le commit qui le concerne.

## Historique
| date | motif | symptôme | cause | correctif | n |
|---|---|---|---|---|---|
| 2026-12-20 | commit-index-preexistant | le commit de requirements.txt a emporté le renommage du README et la suppression de models.txt | ces changements étaient déjà indexés, git commit prend tout l'index | commits refaits sur la branche locale non poussée ; 2e occurrence le 2026-12-20 (suppression d'un template partie dans le commit Vite), laissée en l'état | 2 |
| 2026-12-20 | ruff-tri-imports-masquage | après `ruff check --fix`, `from tomlkit import datetime` passait après `from datetime import datetime` dans users/models.py | le tri automatique des imports a inversé deux imports du même nom ; le second masque le premier | import tomlkit supprimé, dépendance retirée | 1 |
