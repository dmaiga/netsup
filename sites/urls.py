from django.urls import path

from sites import views

urlpatterns = [

    path(
        "superviseur/sites/",
        views.superviseur_sites,
        name="superviseur_sites"
    ),
    path('backoffice/sites/', views.admin_site_list, name='admin_site_list'),
    path('backoffice/sites/nouveau/', views.admin_site_create, name='admin_site_create'),
    path('backoffice/sites/<int:pk>/', views.admin_site_detail, name='admin_site_detail'),

    # Nouvelle route affectations M2M
    path('backoffice/sites/<int:site_id>/affectations/', views.gestion_affectations, name='gestion_affectations'),

]

