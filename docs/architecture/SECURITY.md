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

- Chaque jeu de données est rattaché à un niveau, noté par écrit : à évaluer
- Confidentiel et restreint absents des logs, messages d'erreur et URL : à évaluer
- Le niveau détermine où la donnée peut aller et comment elle est sauvegardée : à évaluer
- Le niveau détermine le chiffrement applicatif, la rétention et l'audit des accès : à évaluer

## 2. Sécurité applicative
- IDOR : contrôle d'accès sur chaque ressource : KO (voir section 9)
- Liens et tokens expirés ou invalides rejetés : à évaluer
- XSS : à évaluer
- Injection SQL (ORM, requêtes paramétrées) : à évaluer
- CSRF sur les formulaires : à évaluer
- Scan de secrets en CI ou pre-commit : à évaluer
- Chiffrement applicatif des champs sensibles (salaire, INPS, AMO) : à évaluer
- Scan de vulnérabilités des dépendances en CI : à évaluer
- Expiration de session bornée : à évaluer
- Attributs des cookies de session (SameSite, Secure, HttpOnly, CSRF_COOKIE_SECURE) : à évaluer

## 3. Accès et exposition
- Rate limiting sur la connexion : à évaluer
- MFA ou identifiants dédiés sur les accès privilégiés (/admin/, serveur) : à évaluer
- Pas de compte partagé entre deux systèmes : à évaluer

## 4. Gestion et rotation des secrets
- Inventaire des secrets (nom, emplacement, usage, rotation, révocation) : à évaluer
- Une clé par service et par environnement : à évaluer
- Rotation documentée sans coupure, SECRET_KEY comprise : à évaluer
- Exercice de rotation à blanc : à évaluer
- Secrets lus depuis l'environnement, jamais dans le code : à évaluer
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
- Hypothesis sur les calculs critiques (taux de présence, couverture) : à évaluer
- SAST (Bandit ou Semgrep) : à évaluer
- DAST (OWASP ZAP baseline) : à évaluer

## 8. Chiffrement et sauvegardes
Sauvegardes et reprise : copies 3-2-1, restauration testée, RTO et RPO mesurés (« non mesuré » tant qu'ils ne le sont pas).
- Copies 3-2-1 de la base et des médias : à évaluer
- Restauration testée périodiquement (base rechargée, médias extraits) : à évaluer
- Base chiffrée chaque jour avec une clé publique (GPG), clé privée absente du VPS : à évaluer
- Copie hors serveur tirée depuis le poste local : à évaluer
- Alerte si aucune sauvegarde récente (noyau minimal) : à évaluer
- RTO : non mesuré. RPO : non mesuré.

## 9. Registre des failles connues
Statut : ouverte, acceptée (avec responsable et échéance), corrigée.

| Faille | Emplacement | Statut |
|---|---|---|
| Vues du personnel sans `@login_required` : création, modification, activation et suppression de comptes sans connexion | users/views.py : user_detail, user_create, user_update, user_toggle_active, user_soft_delete | ouverte |
| Vues du backoffice sans contrôle de rôle : un superviseur connecté y accède | users/views.py, sites/views.py (vues backoffice) | ouverte |
