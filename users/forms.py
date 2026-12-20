from django import forms
from django.contrib.auth import password_validation

from users.models import Technicien, User


class UserForm(forms.ModelForm):
    """Compte utilisateur. Le mot de passe n'est modifié que s'il est saisi."""

    password = forms.CharField(
        label="Mot de passe",
        widget=forms.PasswordInput(attrs={"class": "input", "autocomplete": "new-password"}),
        required=False,
        help_text="Laisser vide pour conserver le mot de passe actuel.",
    )

    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "telephone", "role", "photo"]
        widgets = {
            "username": forms.TextInput(attrs={"class": "input"}),
            "first_name": forms.TextInput(attrs={"class": "input"}),
            "last_name": forms.TextInput(attrs={"class": "input"}),
            "telephone": forms.TextInput(attrs={"class": "input"}),
            "role": forms.Select(attrs={"class": "select w-full"}),
            "photo": forms.FileInput(attrs={"class": "input"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk is None:
            self.fields["password"].required = True
            self.fields["password"].help_text = ""

    def clean_password(self):
        mot_de_passe = self.cleaned_data.get("password")
        if mot_de_passe:
            password_validation.validate_password(mot_de_passe, self.instance)
        return mot_de_passe

    def save(self, commit=True):
        compte = super().save(commit=False)
        if self.cleaned_data.get("password"):
            compte.set_password(self.cleaned_data["password"])
        if commit:
            compte.save()
        return compte


class TechnicienForm(forms.ModelForm):
    """Technicien géré depuis le backoffice."""

    class Meta:
        model = Technicien
        fields = ["nom", "prenom", "telephone", "genre", "date_naissance", "quartier", "superviseur", "photo"]
        widgets = {
            "nom": forms.TextInput(attrs={"class": "input"}),
            "prenom": forms.TextInput(attrs={"class": "input"}),
            "telephone": forms.TextInput(attrs={"class": "input"}),
            "genre": forms.Select(attrs={"class": "select w-full"}),
            "date_naissance": forms.DateInput(attrs={"class": "input", "type": "date"}, format="%Y-%m-%d"),
            "quartier": forms.TextInput(attrs={"class": "input"}),
            "superviseur": forms.Select(attrs={"class": "select w-full"}),
            "photo": forms.FileInput(attrs={"class": "input"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["superviseur"].queryset = User.objects.filter(role="superviseur", is_active=True)


# users/forms_technicien.py


class TechnicienTerrainForm(forms.ModelForm):
    class Meta:
        model = Technicien

        fields = [
            "nom",
            "prenom",
            "telephone",
            "genre",
            "photo",
        ]
        widgets = {
            "nom": forms.TextInput(attrs={"class": "input"}),
            "prenom": forms.TextInput(attrs={"class": "input"}),
            "telephone": forms.TextInput(attrs={"class": "input"}),
            "genre": forms.Select(attrs={"class": "select w-full"}),
            "photo": forms.FileInput(attrs={"class": "input"}),
        }


class AffectationTechnicienForm(forms.Form):
    technicien = forms.ModelChoiceField(
        queryset=Technicien.objects.none(), widget=forms.Select(attrs={"class": "select w-full"})
    )

    def __init__(self, *args, superviseur=None, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields["technicien"].queryset = Technicien.objects.filter(superviseur=superviseur, actif=True)
