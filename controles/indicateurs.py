"""Définitions uniques des indicateurs de contrôle : semaine, quota, taux."""

from datetime import date, timedelta

# Nombre minimal de visites de contrôle par site et par semaine (spécification V1.1, section 5)
VISITES_MIN_SEMAINE = 2


def bornes_semaine(jour: date) -> tuple[date, date]:
    """Semaine civile contenant `jour` : du lundi au dimanche inclus."""
    lundi = jour - timedelta(days=jour.weekday())
    return lundi, lundi + timedelta(days=6)


def taux(partie, total):
    """Pourcentage arrondi, ou None si le total est nul."""
    if not total:
        return None
    return round(partie / total * 100)
