from django import forms

from devis.models import DemandeDevis
from vitrine.anti_abus import AntiRobotMixin
from vitrine.forms import WIDGETS_COORDONNEES


class DemandeDevisForm(AntiRobotMixin, forms.ModelForm):
    class Meta:
        model = DemandeDevis
        fields = [
            "prenom",
            "nom",
            "email",
            "telephone",
            "entreprise",
            "service",
            "frequence",
            "ville",
            "surface",
            "message",
        ]
        widgets = {
            **WIDGETS_COORDONNEES,
            "entreprise": forms.TextInput(attrs={"class": "input", "autocomplete": "organization"}),
            "service": forms.Select(attrs={"class": "select w-full"}),
            "frequence": forms.Select(attrs={"class": "select w-full"}),
            "ville": forms.TextInput(attrs={"class": "input"}),
            "surface": forms.NumberInput(attrs={"class": "input", "min": "1"}),
            "message": forms.Textarea(attrs={"class": "textarea", "rows": 4}),
        }
