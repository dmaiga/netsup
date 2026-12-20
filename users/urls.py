from django.urls import path

from users import views

urlpatterns = [

    path("dashboard/superviseur/", views.dashboard_superviseur, name="dashboard_superviseur"),

    path("backoffice/", views.dashboard_direction, name="dashboard_admin"),
    path("backoffice/resoudre_incident/<int:controle_id>/", views.resoudre_incident, name="resoudre_incident"),
    path("backoffice/couverture_hebdo/", views.couverture_hebdo, name="couverture_hebdo"),

    # Rapport de présence (croisé agent × site)
    path('backoffice/rapport-presence/', views.rapport_presence, name='rapport_presence'),

    path('backoffice/rapports/', views.admin_rapport_list, name='admin_rapport_list'),
    path('backoffice/rapports/<int:pk>/', views.admin_rapport_detail, name='admin_rapport_detail'),

    # Anciennes routes affectation FK (conservées compatibilité)
#    path('backoffice/site/<int:site_id>/affecter/', views.affecter_technicien_existant, name='affecter_technicien'),
#    path('backoffice/technicien/<int:tech_id>/retirer/', views.retirer_technicien_site, name='retirer_technicien'),

    path('backoffice/incidents/', views.liste_incidents_critiques, name='liste_incidents_critiques'),
    path('personnel/list/', views.user_list, name='user_list'),
    path("personnel/detail/<int:pk>/", views.user_detail, name="user_detail"),
    
    path('personnel/create/', views.user_create, name='user_create'),
    path('personnel/update/<int:pk>/', views.user_update, name='user_update'),
    path('technicien/creer/', views.technicien_create, name='technicien_create_global'),
    path('technicien/<int:pk>/modifier/', views.technicien_update, name='technicien_update'),
    path('technicien/<int:pk>/supprimer/', views.technicien_soft_delete, name='technicien_soft_delete'),
    path('technicien/<int:pk>/', views.technicien_detail, name='admin_technicien_detail'),
    path('personnel/toggle/<int:pk>/', views.user_toggle_active, name='user_toggle_active'),
    path('personnel/delete/<int:pk>/', views.user_soft_delete, name='user_soft_delete'),

]
