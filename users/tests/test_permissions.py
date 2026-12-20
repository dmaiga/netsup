"""Contrôle d'accès : chaque route est testée pour chaque profil."""

from django.test import TestCase
from django.urls import reverse

from controles.models import ControleSite, PointageAgent
from sites.models import AffectationAgent, Site
from users.models import Technicien, User


class BaseAcces(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.superviseur = User.objects.create_user(
            username="sup", telephone="70000001", role="superviseur", password="mdp-test-1"
        )
        cls.autre_superviseur = User.objects.create_user(
            username="sup2", telephone="70000005", role="superviseur", password="mdp-test-1"
        )
        cls.admin = User.objects.create_user(username="adm", telephone="70000002", role="admin", password="mdp-test-1")
        cls.direction = User.objects.create_user(
            username="dir", telephone="70000003", role="direction", password="mdp-test-1"
        )
        cls.site = Site.objects.create(nom="Site A", nombre_techniciens_prevus=1, superviseur=cls.superviseur)
        cls.tech = Technicien.objects.create(
            nom="Traore", prenom="Awa", telephone="70000004", genre="F", superviseur=cls.superviseur
        )
        cls.affectation = AffectationAgent.objects.create(technicien=cls.tech, site=cls.site)
        cls.controle = ControleSite.objects.create(
            site=cls.site,
            superviseur=cls.superviseur,
            techniciens_prevus=1,
            techniciens_presents=1,
            techniciens_absents=0,
            etat_proprete="propre",
            incident=True,
            problemes="Fuite",
        )

    def routes_backoffice_get(self):
        return [
            reverse("dashboard_admin"),
            reverse("couverture_hebdo"),
            reverse("rapport_presence"),
            reverse("admin_rapport_list"),
            reverse("admin_rapport_detail", args=[self.controle.pk]),
            reverse("liste_incidents_critiques"),
            reverse("user_list"),
            reverse("user_detail", args=[self.superviseur.pk]),
            reverse("user_create"),
            reverse("user_update", args=[self.superviseur.pk]),
            reverse("technicien_create_global"),
            reverse("technicien_update", args=[self.tech.pk]),
            reverse("admin_technicien_detail", args=[self.tech.pk]),
            reverse("admin_site_list"),
            reverse("admin_site_create"),
            reverse("admin_site_detail", args=[self.site.pk]),
        ]

    def routes_backoffice_post(self):
        return [
            reverse("resoudre_incident", args=[self.controle.pk]),
            reverse("user_toggle_active", args=[self.autre_superviseur.pk]),
            reverse("user_soft_delete", args=[self.autre_superviseur.pk]),
            reverse("technicien_soft_delete", args=[self.tech.pk]),
            reverse("gestion_affectations", args=[self.site.pk]),
        ]

    def routes_superviseur_get(self):
        return [
            reverse("dashboard_superviseur"),
            reverse("superviseur_sites"),
            reverse("liste_site"),
            reverse("create_site"),
            reverse("site_detail", args=[self.site.pk]),
            reverse("affecter_technicien", args=[self.site.pk]),
            reverse("technicien_list"),
            reverse("create_technicien"),
            reverse("technicien_detail", args=[self.tech.pk]),
            reverse("controle_site", args=[self.site.pk]),
            reverse("controle_list"),
            reverse("controle_detail", args=[self.controle.pk]),
            reverse("scan"),
        ]


class AccesAnonymeTest(BaseAcces):
    def test_toute_route_protegee_renvoie_vers_la_connexion(self):
        routes = self.routes_backoffice_get() + self.routes_superviseur_get()
        for url in routes:
            with self.subTest(url=url):
                reponse = self.client.get(url)
                self.assertEqual(reponse.status_code, 302)
                self.assertTrue(reponse["Location"].startswith(reverse("login")))

    def test_creation_de_compte_refusee_sans_connexion(self):
        reponse = self.client.post(
            reverse("user_create"),
            {"username": "pirate", "telephone": "79999999", "role": "admin", "password": "x"},
        )
        self.assertEqual(reponse.status_code, 302)
        self.assertFalse(User.objects.filter(username="pirate").exists())

    def test_actions_d_ecriture_refusees_sans_connexion(self):
        for url in self.routes_backoffice_post():
            with self.subTest(url=url):
                self.assertEqual(self.client.post(url).status_code, 302)
        self.autre_superviseur.refresh_from_db()
        self.assertTrue(self.autre_superviseur.is_active)

    def test_scan_qr_renvoie_vers_la_connexion_puis_le_controle(self):
        reponse = self.client.get(reverse("scan_qr", args=[self.site.pk]))
        self.assertEqual(reponse.status_code, 302)
        self.assertIn(reverse("controle_site", args=[self.site.pk]), reponse["Location"])
        self.assertTrue(reponse["Location"].startswith(reverse("login")))


class AccesSuperviseurTest(BaseAcces):
    def setUp(self):
        self.client.force_login(self.superviseur)

    def test_backoffice_interdit(self):
        for url in self.routes_backoffice_get():
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 403)

    def test_actions_backoffice_interdites(self):
        for url in self.routes_backoffice_post():
            with self.subTest(url=url):
                self.assertEqual(self.client.post(url).status_code, 403)
        self.controle.refresh_from_db()
        self.assertFalse(self.controle.incident_resolu)

    def test_ses_ecrans_accessibles(self):
        for url in self.routes_superviseur_get():
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)

    def test_site_d_un_autre_superviseur_introuvable(self):
        self.client.force_login(self.autre_superviseur)
        self.assertEqual(self.client.get(reverse("site_detail", args=[self.site.pk])).status_code, 404)
        self.assertEqual(self.client.get(reverse("controle_site", args=[self.site.pk])).status_code, 404)

    def test_retrait_d_affectation_uniquement_en_post(self):
        url = reverse("retirer_technicien", args=[self.affectation.pk])
        self.assertEqual(self.client.get(url).status_code, 405)
        self.assertEqual(self.client.post(url).status_code, 302)
        self.affectation.refresh_from_db()
        self.assertFalse(self.affectation.actif)


class AccesBackofficeTest(BaseAcces):
    def test_admin_et_direction_accedent_au_backoffice(self):
        for utilisateur in (self.admin, self.direction):
            self.client.force_login(utilisateur)
            for url in self.routes_backoffice_get():
                with self.subTest(role=utilisateur.role, url=url):
                    self.assertEqual(self.client.get(url).status_code, 200)

    def test_ecrans_superviseur_interdits(self):
        self.client.force_login(self.admin)
        for url in self.routes_superviseur_get():
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 403)

    def test_actions_d_ecriture_uniquement_en_post(self):
        self.client.force_login(self.admin)
        for url in self.routes_backoffice_post():
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 405)

    def test_resolution_d_incident(self):
        self.client.force_login(self.direction)
        self.client.post(reverse("resoudre_incident", args=[self.controle.pk]))
        self.controle.refresh_from_db()
        self.assertTrue(self.controle.incident_resolu)
        self.assertIsNotNone(self.controle.date_resolution)

    def test_reglages_de_site_invalides_refuses(self):
        self.client.force_login(self.admin)
        url = reverse("admin_site_detail", args=[self.site.pk])
        reponse = self.client.post(url, {"nb_prevus": "abc", "superviseur_id": self.admin.pk})
        self.assertEqual(reponse.status_code, 302)
        self.site.refresh_from_db()
        self.assertEqual(self.site.nombre_techniciens_prevus, 1)
        self.assertEqual(self.site.superviseur, self.superviseur)

    def test_couverture_avec_date_invalide(self):
        self.client.force_login(self.admin)
        self.assertEqual(self.client.get(reverse("couverture_hebdo"), {"date": "pas-une-date"}).status_code, 200)


class PointageTest(BaseAcces):
    def donnees(self, technicien_id):
        return {
            "etat_proprete": "propre",
            "pointage-TOTAL_FORMS": "1",
            "pointage-INITIAL_FORMS": "1",
            "pointage-0-technicien_id": str(technicien_id),
            "pointage-0-present": "on",
        }

    def test_pointage_d_un_technicien_non_affecte_refuse(self):
        etranger = Technicien.objects.create(nom="X", prenom="Y", telephone="70000009", genre="M")
        self.client.force_login(self.superviseur)
        avant = ControleSite.objects.count()
        reponse = self.client.post(reverse("controle_site", args=[self.site.pk]), self.donnees(etranger.pk))
        self.assertEqual(reponse.status_code, 200)
        self.assertEqual(ControleSite.objects.count(), avant)
        self.assertFalse(PointageAgent.objects.filter(technicien=etranger).exists())

    def test_pointage_valide_enregistre(self):
        self.client.force_login(self.superviseur)
        reponse = self.client.post(reverse("controle_site", args=[self.site.pk]), self.donnees(self.tech.pk))
        self.assertEqual(reponse.status_code, 302)
        self.assertTrue(PointageAgent.objects.filter(technicien=self.tech, present=True).exists())


class ConnexionTest(BaseAcces):
    def test_retour_vers_la_page_demandee_apres_connexion(self):
        suivant = reverse("controle_site", args=[self.site.pk])
        reponse = self.client.post(
            reverse("login"), {"telephone": "70000001", "password": "mdp-test-1", "next": suivant}
        )
        self.assertRedirects(reponse, suivant, fetch_redirect_response=False)

    def test_redirection_externe_ignoree(self):
        reponse = self.client.post(
            reverse("login"), {"telephone": "70000001", "password": "mdp-test-1", "next": "https://pirate.example"}
        )
        self.assertRedirects(reponse, reverse("dashboard_superviseur"), fetch_redirect_response=False)

    def test_deconnexion_uniquement_en_post(self):
        self.client.force_login(self.superviseur)
        self.assertEqual(self.client.get(reverse("logout")).status_code, 405)
        self.assertEqual(self.client.post(reverse("logout")).status_code, 302)


class GestionComptesTest(BaseAcces):
    def setUp(self):
        self.client.force_login(self.admin)

    def test_modifier_un_compte_sans_mot_de_passe_le_conserve(self):
        self.client.post(
            reverse("user_update", args=[self.superviseur.pk]),
            {
                "username": "sup",
                "first_name": "Awa",
                "last_name": "Diarra",
                "telephone": "70000001",
                "role": "superviseur",
            },
        )
        self.superviseur.refresh_from_db()
        self.assertTrue(self.superviseur.check_password("mdp-test-1"))

    def test_creer_un_compte_avec_mot_de_passe(self):
        self.client.post(
            reverse("user_create"),
            {
                "username": "nouveau",
                "first_name": "A",
                "last_name": "B",
                "telephone": "70000099",
                "role": "direction",
                "password": "Mot-de-passe-solide-42",
            },
        )
        self.assertTrue(User.objects.get(username="nouveau").check_password("Mot-de-passe-solide-42"))

    def test_creer_un_technicien(self):
        self.client.post(
            reverse("technicien_create_global"),
            {"nom": "Keita", "prenom": "Sali", "telephone": "70000098", "genre": "F"},
        )
        self.assertTrue(Technicien.objects.filter(nom="Keita", matricule__startswith="TECH-").exists())


class AffectationBackofficeTest(BaseAcces):
    def test_retirer_puis_reaffecter(self):
        self.client.force_login(self.admin)
        url = reverse("gestion_affectations", args=[self.site.pk])
        self.client.post(url, {"action": "retirer", "affectation_id": self.affectation.pk})
        self.affectation.refresh_from_db()
        self.assertFalse(self.affectation.actif)
        reponse = self.client.post(url, {"action": "affecter", "technicien_id": self.tech.pk})
        self.assertRedirects(reponse, reverse("admin_site_detail", args=[self.site.pk]), fetch_redirect_response=False)
        self.affectation.refresh_from_db()
        self.assertTrue(self.affectation.actif)
