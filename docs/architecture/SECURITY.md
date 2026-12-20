# Sécurité

> Profil : Sécurité. Régime : vivant. Instance du référentiel de sécurité et de résilience : chaque point a un statut OK, KO, N/A (raison) ou à évaluer (condition de révision).

## 1. Classification des données
Niveaux : Public, Interne, Confidentiel, Restreint.

| Jeu de données | Niveau |
|---|---|
| Comptes utilisateurs (nom, téléphone, photo) | <à renseigner> |
| Techniciens (identité, date et lieu de naissance, quartier, téléphone, photo) | <à renseigner> |
| Profils RH (contrat, salaire, numéros INPS et AMO) | <à renseigner> |
| Contrôles et pointages (présences, motifs d'absence, GPS, photos) | <à renseigner> |
| Sites (nom, client, adresse, QR code) | <à renseigner> |
| Demandes de devis et messages de contact du site public (identité, e-mail, téléphone, besoin) | <à renseigner> |

- Chaque jeu de données est rattaché à un niveau, noté par écrit : à évaluer
- Confidentiel et restreint absents des logs, messages d'erreur et URL : à évaluer
- Le niveau détermine où la donnée peut aller et comment elle est sauvegardée : à évaluer
- Le niveau détermine le chiffrement applicatif, la rétention et l'audit des accès : à évaluer

## 2. Sécurité applicative
- IDOR : contrôle d'accès sur chaque ressource : OK (rôle exigé sur chaque vue par users/permissions.py, testé route par route dans [test_permissions.py](../../users/tests/test_permissions.py))
- Liens et tokens expirés ou invalides rejetés : à évaluer
- XSS : OK (échappement automatique, aucun filtre safe, [audit 2026-12-20](../audits/AUDIT_2026-12-20.md) section 2.4)
- Injection SQL (ORM, requêtes paramétrées) : OK (ORM partout, [audit 2026-12-20](../audits/AUDIT_2026-12-20.md) section 2.4)
- CSRF sur les formulaires : OK (actions d'écriture en POST seulement, testé dans [test_permissions.py](../../users/tests/test_permissions.py))
- Scan de secrets en CI ou pre-commit : à évaluer
- Chiffrement applicatif des champs sensibles (salaire, INPS, AMO) : à évaluer
- Scan de vulnérabilités des dépendances en CI : OK (pip-audit dans .github/workflows/django.yml)
- Expiration de session bornée : OK (SESSION_COOKIE_AGE, 12 h par défaut, netsup/settings.py)
- Attributs des cookies de session (SameSite, Secure, HttpOnly, CSRF_COOKIE_SECURE) : OK (netsup/settings.py ; HSTS court par défaut, sous-domaines non inclus tant que le HTTPS n'y est pas confirmé)

## 3. Accès et exposition
- API exposée uniquement là où nécessaire (synchronisation de la PWA, même domaine) : à évaluer (à la phase 5 de la ROADMAP)
- CORS strict, aucun joker en production : à évaluer (à la phase 5)
- Rate limiting sur la connexion : OK (django-axes, 5 échecs puis 30 minutes, testé dans [test_socle.py](../../netsup/tests/test_socle.py))
- MFA ou identifiants dédiés sur les accès privilégiés (/admin/, serveur) : à évaluer
- Pas de compte partagé entre deux systèmes : à évaluer

## 4. Gestion et rotation des secrets
- Inventaire des secrets (nom, emplacement, usage, rotation, révocation) : à évaluer
- Une clé par service et par environnement : à évaluer
- Rotation documentée sans coupure, SECRET_KEY comprise : à évaluer
- Exercice de rotation à blanc : à évaluer
- Secrets lus depuis l'environnement, jamais dans le code : OK (démarrage refusé sans SECRET_KEY ni URL_QR hors debug)
- Secrets de la CI : à évaluer
- Base de données non exposée publiquement : à évaluer
- Emplacement et rétention des journaux d'audit (dépôt, VPS) : à évaluer

## 5. Conformité légale
- Déclaration des traitements de données personnelles à l'APDP (Mali) : à évaluer

## 6. Détection et audit
- Alerte sur un volume anormal de lecture ou d'export par utilisateur : à évaluer
- Logs d'accès permettant de reconstituer ce qu'un compte a consulté : à évaluer
- Vérification des consultations récentes d'un compte désactivé : à évaluer

## 7. Tests de sécurité automatisés
- Schemathesis sur le schéma OpenAPI de l'API de synchronisation : à évaluer (à la phase 5)
- Hypothesis sur les calculs critiques (taux de présence, couverture) : à évaluer
- SAST (Bandit ou Semgrep) : à évaluer
- DAST (OWASP ZAP baseline) : à évaluer

## 8. Chiffrement et sauvegardes
Sauvegardes et reprise : copies 3-2-1, restauration testée, RTO et RPO mesurés (« non mesuré » tant qu'ils ne le sont pas).
- Copies 3-2-1 de la base et des médias : à évaluer (scripts prêts : deploy/sauvegarde.sh sur le VPS, deploy/rapatrier-sauvegardes.sh depuis le poste local ; à installer)
- Restauration testée périodiquement (base rechargée, médias extraits) : à évaluer
- Base chiffrée chaque jour avec une clé publique (GPG), clé privée absente du VPS : à évaluer (deploy/sauvegarde.sh chiffre base et médias ; paire de clés à générer sur le poste local)
- Copie hors serveur tirée depuis le poste local : à évaluer (deploy/rapatrier-sauvegardes.sh)
- Alerte si aucune sauvegarde récente (noyau minimal) : à évaluer (deploy/verifier-sauvegarde.sh, à brancher sur cron avec un envoi d'alerte)
- RTO : non mesuré. RPO : non mesuré.

## 9. Registre des failles connues
Statut : ouverte, acceptée (avec responsable et échéance), corrigée.

Détail et emplacement de chaque faille : [audit 2026-12-20](../audits/AUDIT_2026-12-20.md), section 2.

| Id | Faille | Gravité | Statut |
|---|---|---|---|
| F1 | Gestion des comptes sans authentification | critique | corrigée |
| F2 | Aucun contrôle de rôle sur le backoffice | critique | corrigée |
| F3 | Django 4.2 hors support, sqlparse et setuptools vulnérables (Pillow ajouté depuis) | critique | corrigée (Django 5.2.20, pip-audit sans alerte) |
| F4 | Photos (données personnelles) servies publiquement sous /media/ | élevée | corrigée (connexion exigée ; accès par ressource à décider) |
| F5 | Actions d'écriture par GET, hors protection CSRF | élevée | corrigée |
| F6 | SECRET_KEY par défaut si la variable manque | élevée | corrigée |
| F7 | Pointage falsifiable par l'identifiant caché du technicien | élevée | corrigée (à revérifier dans l'API de la PWA) |
| F8 | Réglages HTTPS et cookies sécurisés absents | élevée | corrigée |
| F9 | Pas de limite de tentatives de connexion | moyenne | corrigée |
| F10 | Scripts CDN sans version ni intégrité | moyenne | corrigée (tout est compilé par Vite, versions figées dans package-lock.json, npm audit en CI) |
| F11 | Entrées POST et GET non validées (admin_site_detail, couverture_hebdo) | moyenne | corrigée |
| F12 | Taille des fichiers envoyés non bornée | moyenne | corrigée |
| F13 | Données personnelles réelles et mot de passe faible dans les commandes d'amorçage | moyenne | corrigée (encore présentes dans l'historique Git) |
