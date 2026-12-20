"""Enregistrement d'un contrôle de site et de son pointage nominal."""

from django.db import transaction

from controles.models import ControleSite, PointageAgent


def _coordonnee(valeur):
    try:
        return float(valeur)
    except (TypeError, ValueError):
        return None


@transaction.atomic
def enregistrer_controle(*, site, superviseur, form, pointages, agents, gps_lat=None, gps_long=None) -> ControleSite:
    """Crée le contrôle et un pointage par agent, tout ou rien.

    `pointages` : données nettoyées du formset, chacune pour un agent de `agents`.
    """
    agents_par_id = {agent.id: agent for agent in agents}
    nb_presents = sum(1 for p in pointages if p.get("present"))
    nb_prevus = site.nombre_techniciens_prevus or len(agents_par_id)

    controle = form.save(commit=False)
    controle.site = site
    controle.superviseur = superviseur
    controle.techniciens_prevus = nb_prevus
    controle.techniciens_presents = nb_presents
    controle.techniciens_absents = nb_prevus - nb_presents
    controle.gps_lat = _coordonnee(gps_lat)
    controle.gps_long = _coordonnee(gps_long)
    controle.save()

    PointageAgent.objects.bulk_create(
        PointageAgent(
            controle=controle,
            technicien=agents_par_id[p["technicien_id"]],
            present=p.get("present", False),
            motif_absence=p.get("motif_absence", ""),
            commentaire=p.get("commentaire", ""),
        )
        for p in pointages
    )
    return controle
