from unittest import mock

from django.core import mail
from django.core.cache import cache
from django.test import TestCase, override_settings
from django.urls import reverse

from devis.models import DemandeDevis
from devis.taches import notifier_demande_devis
from vitrine.anti_abus import ENVOIS_MAX_PAR_HEURE
from vitrine.models import MessageContact

COORDONNEES = {"prenom": "Aminata", "nom": "Cissé", "email": "aminata@example.com", "telephone": "70 00 00 00"}
DEVIS = {**COORDONNEES, "service": "bureaux", "frequence": "quotidienne", "ville": "Bamako, Hamdallaye"}


@mock.patch("vitrine.views.planifier")
class SitePublicTest(TestCase):
    def setUp(self):
        cache.clear()

    def test_pages_publiques_accessibles_sans_connexion(self, _planifier):
        for nom in ["vitrine_accueil", "vitrine_devis", "vitrine_contact", "vitrine_merci", "vitrine_confidentialite"]:
            with self.subTest(page=nom):
                self.assertEqual(self.client.get(reverse(nom)).status_code, 200)

    def test_demande_de_devis_enregistree_et_notifiee(self, planifier):
        reponse = self.client.post(reverse("vitrine_devis"), DEVIS)
        self.assertRedirects(reponse, reverse("vitrine_merci"))
        demande = DemandeDevis.objects.get()
        self.assertEqual((demande.nom_complet, demande.statut), ("Aminata Cissé", "nouvelle"))
        planifier.assert_called_once_with("notifier_demande_devis", demande.pk)

    def test_champs_de_base_obligatoires(self, _planifier):
        reponse = self.client.post(reverse("vitrine_devis"), {"service": "bureaux"})
        self.assertEqual(reponse.status_code, 200)
        for champ in ["prenom", "nom", "email", "telephone", "ville"]:
            self.assertIn(champ, reponse.context["form"].errors)
        self.assertFalse(DemandeDevis.objects.exists())

    def test_message_de_contact(self, planifier):
        reponse = self.client.post(reverse("vitrine_contact"), {**COORDONNEES, "message": "Bonjour"})
        self.assertRedirects(reponse, reverse("vitrine_merci"))
        self.assertEqual(MessageContact.objects.get().message, "Bonjour")
        planifier.assert_called_once()

    def test_robot_ignore_sans_le_savoir(self, planifier):
        reponse = self.client.post(reverse("vitrine_contact"), {**COORDONNEES, "message": "Spam", "site_web": "x"})
        self.assertRedirects(reponse, reverse("vitrine_merci"))
        self.assertFalse(MessageContact.objects.exists())
        planifier.assert_not_called()

    def test_limite_d_envois_par_heure(self, _planifier):
        for _ in range(ENVOIS_MAX_PAR_HEURE):
            self.client.post(reverse("vitrine_contact"), {**COORDONNEES, "message": "Bonjour"})
        reponse = self.client.post(reverse("vitrine_contact"), {**COORDONNEES, "message": "Encore"})
        self.assertEqual(reponse.status_code, 200)
        self.assertEqual(MessageContact.objects.count(), ENVOIS_MAX_PAR_HEURE)

    def test_connexion_deplacee(self, _planifier):
        self.assertEqual(reverse("login"), "/connexion/")


class NotificationTest(TestCase):
    @override_settings(NOTIFICATIONS_EMAIL=["direction@example.com"])
    def test_e_mail_envoye_a_la_direction(self):
        demande = DemandeDevis.objects.create(**DEVIS)
        notifier_demande_devis(demande.pk)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn("Nettoyage de bureaux", mail.outbox[0].subject)
        self.assertIn("70 00 00 00", mail.outbox[0].body)

    @override_settings(NOTIFICATIONS_EMAIL=[])
    def test_aucun_destinataire_aucun_envoi(self):
        demande = DemandeDevis.objects.create(**DEVIS)
        notifier_demande_devis(demande.pk)
        self.assertEqual(len(mail.outbox), 0)
