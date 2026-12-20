"""Protection des formulaires publics : champ piège et limite d'envois par adresse IP."""

from django import forms
from django.core.cache import cache

ENVOIS_MAX_PAR_HEURE = 5


class AntiRobotMixin(forms.Form):
    """Champ invisible pour un humain : s'il est rempli, l'envoi vient d'un robot."""

    site_web = forms.CharField(required=False, widget=forms.TextInput(attrs={"tabindex": "-1", "autocomplete": "off"}))

    def est_un_robot(self):
        return bool(self.cleaned_data.get("site_web"))


def adresse_ip(request):
    transmise = request.META.get("HTTP_X_FORWARDED_FOR", "")
    return transmise.split(",")[0].strip() if transmise else request.META.get("REMOTE_ADDR", "")


def limite_atteinte(request, formulaire):
    """Compte les envois de l'adresse IP sur une heure glissante pour ce formulaire."""
    cle = f"envois:{formulaire}:{adresse_ip(request)}"
    cache.add(cle, 0, timeout=3600)
    return cache.incr(cle) > ENVOIS_MAX_PAR_HEURE
