# Parcours utilisateurs et cadrage UX

> Profil : Architecte applicatif. Régime : vivant (mis à jour quand un rôle, un parcours ou un écran change). Contenu validé par le propriétaire le 2026-12-21, à partir de questions par rôle ; décisions correspondantes dans le [journal](JOURNAL_DECISIONS.md).

Ce document fixe pour qui on construit, ce que chacun vient faire, et dans quel ordre. Il précède la logique métier : un écran ou une règle qui ne sert aucun parcours ci-dessous n'a pas de raison d'exister.

## 1. Rôles

| Rôle | Compte | Qui | Usage principal |
|---|---|---|---|
| Superviseur | oui | Responsable de ses sites et de leurs équipes | Gérer ses sites et ses techniciens, pointer sur place |
| Direction | oui | Membres de la direction, par fonction | Selon la fonction (section 1.2) |
| Admin | oui | L'équipe technique, qui administre l'application | Tout le backoffice, plus un paramétrage réservé |
| Technicien | non | Agent de surface affecté aux sites | Donnée centrale, exploitée par les développements futurs |
| Prospect | non | Visiteur du site public | Demander un devis, contacter NETSUP |

### 1.1 Superviseur

- Crée, gère et affecte lui-même ses sites et ses techniciens : il en répond et il est évalué dessus.
- Chaque site a une fréquence de visite obligatoire. À chaque visite, il pointe les techniciens censés être présents ; ce pointage fait foi de son passage.
- Photo, incident, observations : des compléments, saisis seulement s'il y a lieu.
- Travaille sur son téléphone, avec un réseau incertain : le pointage doit pouvoir se faire hors ligne.

### 1.2 Direction, par fonction

Les droits se règlent par fonction (groupes ou permissions). Fonctions ouvertes en premier :

| Fonction | Rôle dans l'application |
|---|---|
| Responsable des opérations | Observe et suit : ne gère ni les sites ni les équipes, qui relèvent des superviseurs. Traite la liste « À traiter », relance les superviseurs, valide les résumés et alertes envoyés aux dirigeants |
| Commercial | Reçoit les demandes de devis et de contact, les marque traitées et répond depuis sa messagerie professionnelle |
| Dirigeant informé | Reçoit un résumé périodique et des alertes, après validation du responsable des opérations ; consulte la synthèse s'il veut creuser |

Les autres fonctions (RH, comptabilité, stock…) viendront plus tard.

### 1.3 Admin

- L'équipe technique : les mêmes personnes administrent et développent l'application.
- Accède à tout le backoffice.
- Dispose d'un espace de paramétrage visible et accessible par lui seul : comptes, rôles et fonctions, paramètres, santé technique.

### 1.4 Technicien

- N'a pas de compte. Le nom « technicien » est conservé.
- Sa fiche doit être complète et exploitable pour la suite (RH, paie, stock) : identité, contact, affectations et leur historique, historique de pointage.

### 1.5 Prospect

- Arrive surtout sur téléphone ; veut savoir si NETSUP couvre son besoin et être recontacté vite.
- Moyens de contact : formulaire de devis, formulaire de contact, appel, WhatsApp.

## 2. Parcours

Légende : **existe**, **partiel** (en place mais incomplet), **absent**.

### A. Superviseur : visiter un site

| Étape | Besoin | Statut |
|---|---|---|
| A1. Ouvrir l'application | Voir d'abord ses sites dont une visite est due selon leur fréquence, chacun avec un bouton Pointer ; les autres sites ensuite | absent : l'accueil affiche des totaux ; la fréquence par site n'existe pas (quota fixe aujourd'hui) |
| A2. Arriver sur le site | Ouvrir le pointage du site depuis la liste ou par le QR code | existe |
| A3. Pointer | Les techniciens attendus sur le site, tous présents par défaut, absents décochés avec un motif | existe |
| A4. Prouver son passage | Heure du pointage et position GPS enregistrées ; un écart avec la position du site est signalé au backoffice sans bloquer la saisie | partiel : heure et GPS enregistrés, aucune comparaison |
| A5. Compléter s'il y a lieu | Photo, incident, observations, facultatifs | existe ; la photo de la fiche de présence manque |
| A6. Envoyer | Hors ligne : enregistré sur le téléphone avec l'heure réelle, envoyé dès le retour du réseau ; l'état de l'envoi reste visible | absent : sans réseau, la saisie est perdue |
| A7. Retrouver | Ses pointages passés et l'état de ses incidents | partiel : historique présent, état des incidents non visible |

### B. Superviseur : gérer ses sites et ses équipes

| Étape | Besoin | Statut |
|---|---|---|
| B1. Créer et modifier un site | Nom, client, adresse, position, fréquence de visite | partiel : fréquence absente |
| B2. Créer un technicien | Fiche complète, exploitable plus tard | partiel : fiche courte côté superviseur |
| B3. Affecter, retirer un technicien | Depuis la fiche du site | existe |

### C. Responsable des opérations : suivre

| Étape | Besoin | Statut |
|---|---|---|
| C1. Ouvrir le backoffice | Liste « À traiter » : sites en retard de visite, absences à couvrir (dont absences répétées), incidents ouverts, pointages suspects (position loin du site) | absent : informations dispersées entre plusieurs écrans |
| C2. Relancer un superviseur | Depuis une ligne à traiter, voir le superviseur concerné et le contacter | absent |
| C3. Suivre un incident | Voir photo et description, le clôturer avec un commentaire | partiel : clôture sans commentaire |
| C4. Consulter | Sites, équipes, pointages, rapports, en lecture : il ne gère pas | partiel : le backoffice permet aujourd'hui de modifier |
| C5. Valider les envois aux dirigeants | Relire le résumé périodique et les alertes, puis autoriser l'envoi | absent |

### D. Commercial : traiter les demandes

| Étape | Besoin | Statut |
|---|---|---|
| D1. Être prévenu | Notification d'une nouvelle demande | partiel : e-mail vers une liste fixe |
| D2. Lire | Boîte de réception des devis et des messages, les nouvelles en tête | partiel : visible seulement dans /admin/ |
| D3. Répondre | Depuis sa messagerie professionnelle : adresse du prospect cliquable | absent |
| D4. Classer | Marquer la demande traitée | partiel : seulement dans /admin/ |

Un CRM (suivi commercial, relances, montants) est reporté à la V2.

### E. Dirigeant informé : être tenu au courant

| Étape | Besoin | Statut |
|---|---|---|
| E1. Recevoir un résumé | Résumé périodique, envoyé après validation du responsable des opérations | absent |
| E2. Recevoir une alerte | Alerte sur un fait grave, après validation du responsable des opérations | absent |
| E3. Creuser | Écran de synthèse et accès en lecture aux rapports | partiel : tableau de bord existant, sans comparaison dans le temps |

### F. Admin : administrer

| Étape | Besoin | Statut |
|---|---|---|
| F1. Gérer les comptes | Rôle, et pour la direction la ou les fonctions | partiel : rôle seulement |
| F2. Paramétrer | Espace réservé à l'admin | absent |
| F3. Surveiller | Santé de l'application, file de tâches, erreurs | partiel : /health en place |

### G. Prospect : prendre contact

| Étape | Besoin | Statut |
|---|---|---|
| G1. Découvrir | Comprendre l'offre en un coup d'œil | existe (contenu provisoire) |
| G2. Contacter | Formulaire de devis, formulaire de contact, appel, WhatsApp | partiel : WhatsApp absent |
| G3. Être recontacté | Confirmation à l'écran, réponse du commercial | partiel : dépend du parcours D |

## 3. Principes d'interface

1. **Une action principale par écran**, visible sans défiler, en bas d'écran sur téléphone.
2. **Ce qui est dû passe en premier** : listes triées par urgence.
3. **Le pointage d'abord, le reste s'il y a lieu** : aucun complément obligatoire.
4. **Terrain** : utilisable d'une main, grandes cibles tactiles, lisible en plein soleil, pages légères.
5. **Hors ligne assumé** pour le pointage : l'état de l'envoi est toujours visible.
6. **Chaque indicateur mène à son détail.**
7. **On ne voit que ce que son rôle et sa fonction ouvrent.**
8. **Français simple**, dates et heures au format local.
9. **Un statut a une couleur et une seule.**

## 4. Organisation des espaces

| Espace | Rôles | Appareil | Navigation |
|---|---|---|---|
| Terrain | Superviseur | Téléphone d'abord | Barre d'onglets en bas : À visiter · Pointer · Historique · Sites et équipes |
| Backoffice | Direction (selon fonction), admin | Ordinateur d'abord | À traiter · Synthèse · Rapports · Sites · Personnel · Demandes ; chaque entrée n'apparaît que si la fonction l'ouvre |
| Paramétrage | Admin seulement | Ordinateur | Comptes, rôles et fonctions, paramètres, santé technique |
| Site public | Prospect | Téléphone d'abord | Accueil, Devis, Contact ; appel et WhatsApp toujours accessibles |

## 5. Priorités

1. Fonctions de la direction (responsable des opérations, commercial, dirigeant informé) et filtrage des écrans par fonction ; responsable en lecture sur les sites et les équipes.
2. Fréquence de visite par site, à la place du quota fixe, et indicateurs recalculés.
3. Écran « À visiter » du superviseur et barre d'onglets mobile.
4. Écran « À traiter » du responsable des opérations, dont les pointages suspects (comparaison GPS).
5. Boîte de réception des demandes pour le commercial.
6. Résumé et alertes des dirigeants, avec validation du responsable des opérations.
7. Bouton WhatsApp sur le site public.
8. Pointage hors ligne (PWA).
