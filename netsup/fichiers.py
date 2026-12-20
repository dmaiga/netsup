"""Règles communes aux fichiers envoyés : noms imprévisibles et taille bornée."""

import uuid
from pathlib import PurePosixPath

from django.core.exceptions import ValidationError
from django.utils.deconstruct import deconstructible

TAILLE_MAX_IMAGE = 5 * 1024 * 1024  # 5 Mo


@deconstructible
class CheminAleatoire:
    """Range le fichier dans `dossier` sous un nom aléatoire, en gardant l'extension."""

    def __init__(self, dossier):
        self.dossier = dossier

    def __call__(self, instance, nom_fichier):
        extension = PurePosixPath(nom_fichier).suffix.lower()
        return f"{self.dossier}/{uuid.uuid4().hex}{extension}"

    def __eq__(self, autre):
        return isinstance(autre, CheminAleatoire) and autre.dossier == self.dossier


def valider_taille_image(fichier):
    if fichier.size > TAILLE_MAX_IMAGE:
        raise ValidationError(f"Image trop lourde : {TAILLE_MAX_IMAGE // (1024 * 1024)} Mo au maximum.")
