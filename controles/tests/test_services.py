from datetime import date
from unittest import mock

from django.test import TestCase

from controles.forms import ControleSiteForm
from controles.indicateurs import bornes_semaine, taux
from controles.models import ControleSite, PointageAgent
from controles.services import enregistrer_controle
from sites.models import AffectationAgent, Site
from users.models import Technicien, User


class IndicateursTest(TestCase):
    def test_semaine_civile_du_lundi_au_dimanche(self):
        self.assertEqual(bornes_semaine(date(2026, 12, 20)), (date(2026, 12, 14), date(2026, 12, 20)))
        self.assertEqual(bornes_semaine(date(2026, 12, 14)), (date(2026, 12, 14), date(2026, 12, 20)))

    def test_taux(self):
        self.assertEqual(taux(1, 3), 33)
        self.assertIsNone(taux(0, 0))


class EnregistrerControleTest(TestCase):
    def setUp(self):
        self.sup = User.objects.create_user(username="s", telephone="71000001", role="superviseur")
        self.site = Site.objects.create(nom="Site B", nombre_techniciens_prevus=2, superviseur=self.sup)
        self.techs = [
            Technicien.objects.create(nom=f"N{i}", prenom="P", telephone=f"7100001{i}", genre="M") for i in range(2)
        ]
        for t in self.techs:
            AffectationAgent.objects.create(technicien=t, site=self.site)

    def enregistrer(self, **kwargs):
        form = ControleSiteForm({"etat_proprete": "propre"}, site=self.site)
        self.assertTrue(form.is_valid())
        pointages = [
            {"technicien_id": self.techs[0].id, "present": True},
            {"technicien_id": self.techs[1].id, "present": False, "motif_absence": "maladie"},
        ]
        return enregistrer_controle(
            site=self.site, superviseur=self.sup, form=form, pointages=pointages, agents=self.techs, **kwargs
        )

    def test_controle_et_pointages_crees(self):
        controle = self.enregistrer(gps_lat="12.6", gps_long="pas-un-nombre")
        self.assertEqual((controle.techniciens_presents, controle.techniciens_absents), (1, 1))
        self.assertEqual(controle.gps_lat, 12.6)
        self.assertIsNone(controle.gps_long)
        self.assertEqual(controle.pointages.count(), 2)

    def test_tout_ou_rien(self):
        with (
            mock.patch.object(PointageAgent.objects, "bulk_create", side_effect=RuntimeError),
            self.assertRaises(RuntimeError),
        ):
            self.enregistrer()
        self.assertEqual(ControleSite.objects.count(), 0)
