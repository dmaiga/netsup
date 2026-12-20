"""Vues techniques : santé de l'application et médias protégés."""

import mimetypes
import posixpath

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.core.files.storage import FileSystemStorage, default_storage
from django.db import connection
from django.http import FileResponse, Http404, HttpResponse, JsonResponse
from django.shortcuts import redirect


def sante(request):
    """Endpoint public minimal pour la supervision : l'application répond et la base est joignable."""
    try:
        connection.ensure_connection()
    except Exception:
        return JsonResponse({"statut": "indisponible"}, status=503)
    return JsonResponse({"statut": "ok"})


@login_required
def media_protege(request, chemin):
    """Sert un média uniquement à un utilisateur connecté.

    En production, Nginx envoie le fichier (X-Accel-Redirect vers un emplacement interne) ;
    avec un stockage objet, redirection vers une URL signée de courte durée.
    """
    chemin = posixpath.normpath(chemin).lstrip("/")
    if chemin.startswith("..") or not default_storage.exists(chemin):
        raise Http404

    if not isinstance(default_storage, FileSystemStorage):
        return redirect(default_storage.url(chemin))

    if settings.MEDIA_X_ACCEL_PREFIX:
        reponse = HttpResponse()
        reponse["Content-Type"] = mimetypes.guess_type(chemin)[0] or "application/octet-stream"
        reponse["X-Accel-Redirect"] = f"{settings.MEDIA_X_ACCEL_PREFIX.rstrip('/')}/{chemin}"
        return reponse

    return FileResponse(default_storage.open(chemin))
