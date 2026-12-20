from django import forms

from vitrine.anti_abus import AntiRobotMixin
from vitrine.models import MessageContact

WIDGETS_COORDONNEES = {
    "prenom": forms.TextInput(attrs={"class": "input", "autocomplete": "given-name"}),
    "nom": forms.TextInput(attrs={"class": "input", "autocomplete": "family-name"}),
    "email": forms.EmailInput(attrs={"class": "input", "autocomplete": "email"}),
    "telephone": forms.TextInput(attrs={"class": "input", "autocomplete": "tel", "inputmode": "tel"}),
}


class MessageContactForm(AntiRobotMixin, forms.ModelForm):
    class Meta:
        model = MessageContact
        fields = ["prenom", "nom", "email", "telephone", "message"]
        widgets = {**WIDGETS_COORDONNEES, "message": forms.Textarea(attrs={"class": "textarea", "rows": 5})}
