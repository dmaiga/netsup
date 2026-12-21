# Brief Claude Design — 2026-12-21

> Profil : Architecte applicatif. Régime : figé daté (prompt transmis à Claude Design le 2026-12-21 pour une première ébauche du design system et des écrans ; jamais réécrit, un nouveau brief donne un nouveau fichier). Fondé sur [PARCOURS_UTILISATEURS.md](PARCOURS_UTILISATEURS.md).

Pièces jointes au prompt : le logo (`users/static/images/logonetsup.png`) et les codes couleur d'Antares. Site public hors périmètre de cette ébauche.

---

Bonjour. J'aimerais construire avec toi l'identité visuelle et les écrans de NETSUP. Pars des bases et propose une première ébauche simple : nous l'affinerons ensemble, étape par étape. Je ne t'impose aucune mise en page. Les pages ci-dessous décrivent les utilisateurs et leurs besoins, à toi de proposer comment les servir.

**Le contexte**
NETSUP est une entreprise de nettoyage et d'entretien de locaux au Mali (Bamako). Elle gère une vingtaine de sites clients (banques, cliniques, hôtels, bureaux) et plus de 200 techniciens de surface. Des superviseurs visitent les sites, pointent les techniciens présents et signalent les problèmes. La direction suit l'activité depuis un backoffice. L'application est en français.

**La direction visuelle**
- Un style moderne, en lignes fines, avec un look SaaS dans l'esprit de Stripe ou de Claude : beaucoup d'air, une typographie soignée, des contours discrets plutôt que des ombres lourdes.
- Un fond neutre (blanc ou gris très léger), qui contraste bien avec le contenu. Pas de fond bleu clair.
- Les couleurs : pars de la palette d'Antares jointe (bleu et orange), qui va bien avec le logo, mais donne à NETSUP son propre caractère. Ce n'est pas une copie d'Antares.
- Le logo est joint : « NET » en bleu avec une touche rouge-orangé, et « Supérieur SARL » en arc.

**Ce que j'attends en premier : un design system de base**
Palette (avec des couleurs d'état : conforme, en retard, absent, incident), typographie, espacements, rayons, et les composants de base : boutons, champs, interrupteurs, badges, cartes, listes, tableaux, navigation, pastilles de compteur, états vides. Un statut doit garder la même couleur partout.

**Ensuite, les écrans, pour trois utilisateurs.**

**Page 1 — Le superviseur (sur téléphone)**
Il est sur le terrain, d'une main, souvent pressé, parfois en plein soleil, avec un réseau incertain. Il crée et gère lui-même ses sites et ses techniciens, et il est évalué là-dessus. Chaque site a une fréquence de visite obligatoire. À chaque visite, il pointe les techniciens attendus : ce pointage prouve son passage (l'heure et la position GPS sont enregistrées). Photo, incident et observations sont facultatifs, seulement s'il y a lieu.
Écrans :
- **À visiter** : ses sites dont une visite est due, les plus urgents d'abord.
- **Scanner** : un QR code est affiché sur chaque site ; le scanner ouvre directement le pointage du site.
- **Pointage** : les techniciens attendus, tous présents par défaut, un motif pour chaque absent ; les compléments facultatifs ; un envoi qui fonctionne aussi hors ligne, avec l'état de l'envoi visible (envoyé, en attente, échec).
- **Historique** : ses visites passées et l'état de ses incidents.
- **Sites et équipes** : créer et modifier un site (avec sa fréquence de visite), créer un technicien, affecter ou retirer un technicien d'un site.

**Page 2 — La direction (backoffice, sur ordinateur d'abord)**
La direction regroupe des fonctions, et chacune ne voit que ce qui la concerne :
- **Le responsable des opérations** est l'utilisateur principal. Il observe sans gérer les sites ni les équipes, qui relèvent des superviseurs. Son écran d'entrée est **À traiter** : sites en retard de visite, absences à couvrir, incidents ouverts, pointages suspects (position loin du site). Depuis chaque élément, il peut relancer le superviseur concerné. Il valide aussi les résumés et les alertes envoyés aux dirigeants.
- **Le commercial** a une boîte de réception des demandes de devis et des messages du site public. Il les marque comme traitées et répond depuis sa propre messagerie (l'adresse du prospect doit être cliquable).
- **Le dirigeant** consulte une **Synthèse** de l'activité, avec l'évolution par rapport à la période précédente, et peut descendre du chiffre vers le site, puis vers la visite et sa photo.
Autres écrans : rapports de visite, sites, personnel (fiches techniciens). Signale la nouveauté par des compteurs (éléments à traiter, nouvelles demandes), mis à jour régulièrement.

**Page 3 — L'admin (même backoffice)**
L'admin est l'équipe technique. Il utilise le backoffice comme la direction, avec un accès complet. En plus, une petite section de la barre latérale, invisible pour la direction et discrète (par exemple derrière un menu « … »), donne accès à quelques réglages légers : comptes, rôles et fonctions, paramètres simples. Tout le reste de l'administration passe par l'interface d'administration native de Django : inutile de la redessiner.

**Les principes à respecter**
- Une action principale par écran.
- Ce qui est dû ou urgent passe en premier.
- Le moins de saisie possible.
- Chaque indicateur mène à son détail.
- Côté terrain : de grandes cibles tactiles, des pages légères, une bonne lisibilité dehors.

**Pour information, la technique**
L'application est construite avec Django, Tailwind CSS v4, des composants de style shadcn (bibliothèque Basecoat) et les icônes Lucide. Ce n'est pas une contrainte de design : seulement de quoi garder l'ébauche réalisable.

**Comment je souhaite avancer**
Commence par le design system, puis une première version simple de chaque écran, avec des données réalistes (noms maliens, sites de Bamako). Pose-moi des questions quand un choix m'appartient, et propose plusieurs pistes quand plusieurs se valent. On affinera ensemble.
