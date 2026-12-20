from django.contrib import messages
from django.shortcuts import redirect, render

from devis.forms import DemandeDevisForm
from devis.taches import planifier
from vitrine import contenu
from vitrine.anti_abus import limite_atteinte
from vitrine.forms import MessageContactForm

MESSAGE_LIMITE = "Trop d'envois depuis votre connexion. Réessayez dans une heure ou appelez-nous."


def _contexte(**extra):
    return {
        "entreprise": contenu.ENTREPRISE,
        "services": contenu.SERVICES,
        "image_accueil": contenu.IMAGE_ACCUEIL,
        "engagements": contenu.ENGAGEMENTS,
        "etapes": contenu.ETAPES,
        **extra,
    }


def accueil(request):
    return render(request, "vitrine/accueil.html", _contexte())


def _traiter(request, form_classe, nom, gabarit, tache):
    form = form_classe(request.POST or None)
    if request.method == "POST" and form.is_valid():
        if form.est_un_robot():
            return redirect("vitrine_merci")
        if limite_atteinte(request, nom):
            messages.error(request, MESSAGE_LIMITE)
        else:
            objet = form.save()
            planifier(tache, objet.pk)
            return redirect("vitrine_merci")
    return render(request, gabarit, _contexte(form=form))


def demande_devis(request):
    return _traiter(request, DemandeDevisForm, "devis", "vitrine/devis.html", "notifier_demande_devis")


def contact(request):
    return _traiter(request, MessageContactForm, "contact", "vitrine/contact.html", "notifier_message_contact")


def merci(request):
    return render(request, "vitrine/merci.html", _contexte())


def confidentialite(request):
    return render(request, "vitrine/confidentialite.html", _contexte())
