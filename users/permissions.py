"""Contrôle d'accès par rôle, appliqué à chaque vue protégée."""

from functools import wraps

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied

ROLE_SUPERVISEUR = "superviseur"
ROLES_BACKOFFICE = ("admin", "direction")


def role_requis(*roles):
    """Exige une connexion et l'un des rôles donnés. Un superutilisateur passe toujours."""

    def decorateur(vue):
        @wraps(vue)
        @login_required
        def enveloppe(request, *args, **kwargs):
            utilisateur = request.user
            if not (utilisateur.is_superuser or utilisateur.role in roles):
                raise PermissionDenied
            return vue(request, *args, **kwargs)

        return enveloppe

    return decorateur


backoffice_requis = role_requis(*ROLES_BACKOFFICE)
superviseur_requis = role_requis(ROLE_SUPERVISEUR)
