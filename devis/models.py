from django.db import models

from vitrine.models import Coordonnees


class DemandeDevis(Coordonnees):
    SERVICES = [
        ("bureaux", "Nettoyage de bureaux"),
        ("commerces", "Commerces et établissements recevant du public"),
        ("sante", "Établissements de santé"),
        ("apres_travaux", "Nettoyage après travaux"),
        ("vitrerie", "Vitrerie"),
        ("autre", "Autre besoin"),
    ]
    FREQUENCES = [
        ("ponctuelle", "Intervention ponctuelle"),
        ("hebdomadaire", "Plusieurs fois par semaine"),
        ("quotidienne", "Tous les jours"),
        ("a_definir", "À définir ensemble"),
    ]
    # Statuts provisoires : le circuit de traitement sera fixé avec le backoffice (phase 4)
    STATUTS = [
        ("nouvelle", "Nouvelle"),
        ("en_cours", "En cours"),
        ("traitee", "Traitée"),
    ]

    entreprise = models.CharField("Entreprise ou organisation", max_length=200, blank=True)
    service = models.CharField("Service souhaité", max_length=20, choices=SERVICES)
    frequence = models.CharField("Fréquence", max_length=20, choices=FREQUENCES, default="a_definir")
    ville = models.CharField("Ville ou quartier", max_length=150)
    surface = models.PositiveIntegerField("Surface approximative (m²)", null=True, blank=True)
    message = models.TextField("Précisions", max_length=2000, blank=True)
    statut = models.CharField("Statut", max_length=20, choices=STATUTS, default="nouvelle")

    class Meta(Coordonnees.Meta):
        verbose_name = "demande de devis"
        verbose_name_plural = "demandes de devis"

    def __str__(self):
        return f"Devis {self.get_service_display()} pour {self.nom_complet} ({self.recu_le:%d/%m/%Y})"
