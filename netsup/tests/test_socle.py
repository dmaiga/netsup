import shutil
import tempfile

from django.core.exceptions import ValidationError
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.test import TestCase, override_settings
from django.urls import reverse

from netsup.fichiers import TAILLE_MAX_IMAGE, CheminAleatoire, valider_taille_image
from users.models import User

MEDIA_TEST = tempfile.mkdtemp()


class SanteTest(TestCase):
    def test_sante_publique(self):
        reponse = self.client.get(reverse("sante"))
        self.assertEqual(reponse.status_code, 200)
        self.assertEqual(reponse.json(), {"statut": "ok"})


@override_settings(MEDIA_ROOT=MEDIA_TEST)
class MediaProtegeTest(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(MEDIA_TEST, ignore_errors=True)

    def setUp(self):
        self.chemin = default_storage.save("presence/test.png", ContentFile(b"png"))
        self.utilisateur = User.objects.create_user(username="u", telephone="72000001", role="superviseur")

    def test_anonyme_renvoye_vers_la_connexion(self):
        reponse = self.client.get(f"/media/{self.chemin}")
        self.assertEqual(reponse.status_code, 302)

    def test_connecte_recoit_le_fichier(self):
        self.client.force_login(self.utilisateur)
        reponse = self.client.get(f"/media/{self.chemin}")
        self.assertEqual(reponse.status_code, 200)
        self.assertEqual(b"".join(reponse.streaming_content), b"png")

    @override_settings(MEDIA_X_ACCEL_PREFIX="/media-protege/")
    def test_production_delegue_a_nginx(self):
        self.client.force_login(self.utilisateur)
        reponse = self.client.get(f"/media/{self.chemin}")
        self.assertEqual(reponse["X-Accel-Redirect"], f"/media-protege/{self.chemin}")

    def test_remontee_de_dossier_refusee(self):
        self.client.force_login(self.utilisateur)
        self.assertEqual(self.client.get("/media/../netsup/settings.py").status_code, 404)


class FichiersTest(TestCase):
    def test_nom_aleatoire_garde_l_extension(self):
        chemin = CheminAleatoire("presence")(None, "IMG_0001.JPG")
        self.assertTrue(chemin.startswith("presence/"))
        self.assertTrue(chemin.endswith(".jpg"))
        self.assertNotIn("IMG_0001", chemin)

    def test_image_trop_lourde_refusee(self):
        fichier = ContentFile(b"0" * (TAILLE_MAX_IMAGE + 1), name="x.png")
        with self.assertRaises(ValidationError):
            valider_taille_image(fichier)


class VerrouillageConnexionTest(TestCase):
    def test_verrouillage_apres_cinq_echecs(self):
        User.objects.create_user(username="v", telephone="72000002", role="superviseur", password="bon-mdp-123")
        for _ in range(5):
            self.client.post(reverse("login"), {"telephone": "72000002", "password": "faux"})
        reponse = self.client.post(reverse("login"), {"telephone": "72000002", "password": "bon-mdp-123"})
        self.assertEqual(reponse.status_code, 429)
