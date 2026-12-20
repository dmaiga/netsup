from django.urls import path

from vitrine import views

urlpatterns = [
    path("", views.accueil, name="vitrine_accueil"),
    path("devis/", views.demande_devis, name="vitrine_devis"),
    path("contact/", views.contact, name="vitrine_contact"),
    path("merci/", views.merci, name="vitrine_merci"),
    path("confidentialite/", views.confidentialite, name="vitrine_confidentialite"),
]
