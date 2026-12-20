from django.contrib import admin

from vitrine.models import MessageContact


@admin.register(MessageContact)
class MessageContactAdmin(admin.ModelAdmin):
    list_display = ["nom_complet", "telephone", "email", "recu_le", "traite"]
    list_filter = ["traite"]
    search_fields = ["nom", "prenom", "email", "telephone"]
    readonly_fields = ["recu_le"]
