from django.contrib import admin

from devis.models import DemandeDevis


@admin.register(DemandeDevis)
class DemandeDevisAdmin(admin.ModelAdmin):
    list_display = ["nom_complet", "entreprise", "service", "ville", "recu_le", "statut"]
    list_filter = ["statut", "service", "frequence"]
    search_fields = ["nom", "prenom", "email", "telephone", "entreprise", "ville"]
    readonly_fields = ["recu_le"]
