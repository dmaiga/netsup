#controles/urls
from django.urls import path

from controles import views

urlpatterns = [

    path(
        "controle/<int:site_id>/",
        views.controle_site,
        name="controle_site"
    ),
    path(
        "historique/",
        views.controle_list,
        name="controle_list"
    ),

    path(
        "historique/<int:pk>/",
        views.controle_detail,
        name="controle_detail"
    ),
   path(
        "scan/",
        views.scan,
        name="scan"
    ),
    path(
        "scan/<int:site_id>/",
        views.scan_redirect,
        name="scan_redirect"
    ),

]