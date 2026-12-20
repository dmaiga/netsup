"""
URL configuration for netsup project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import include, path

from controles.views import scan_redirect
from netsup.views import media_protege, sante
from users.views import login_view, logout_view

urlpatterns = [
    path("admin/", admin.site.urls),
    path("health/", sante, name="sante"),
    path("media/<path:chemin>", media_protege, name="media_protege"),
    path("connexion/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    # Cible des QR codes déjà imprimés (URL_QR/<id>)
    path("scan/<int:site_id>/", scan_redirect, name="scan_qr"),
    path("user/", include("users.urls")),
    path("site/", include("sites.urls")),
    path("controles/", include("controles.urls")),
    path("", include("vitrine.urls")),
    path("superviseur/", include("sites.urls_superviseur")),
    path("superviseur/", include("users.urls_superviseur")),
]
