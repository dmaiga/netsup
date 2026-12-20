"""Notifications envoyées par la file de tâches (django-q2) à la réception d'une demande."""

from django.conf import settings
from django.core.mail import send_mail
from django_q.tasks import async_task

from devis.models import DemandeDevis
from vitrine.models import MessageContact


def _notifier(sujet, corps):
    if settings.NOTIFICATIONS_EMAIL:
        send_mail(sujet, corps, None, settings.NOTIFICATIONS_EMAIL)


def notifier_demande_devis(demande_id):
    demande = DemandeDevis.objects.get(pk=demande_id)
    _notifier(
        f"Nouvelle demande de devis : {demande.get_service_display()}",
        f"{demande.nom_complet} ({demande.entreprise or 'particulier'})\n"
        f"Téléphone : {demande.telephone}\nE-mail : {demande.email}\n"
        f"Ville : {demande.ville}\nFréquence : {demande.get_frequence_display()}\n"
        f"Surface : {demande.surface or 'non précisée'} m²\n\n{demande.message}",
    )


def notifier_message_contact(message_id):
    message = MessageContact.objects.get(pk=message_id)
    _notifier(
        f"Nouveau message de {message.nom_complet}",
        f"Téléphone : {message.telephone}\nE-mail : {message.email}\n\n{message.message}",
    )


def planifier(fonction, identifiant):
    async_task(f"devis.taches.{fonction}", identifiant)
