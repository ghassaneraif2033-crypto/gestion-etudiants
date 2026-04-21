from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.liste_etudiants, name='liste'),
    path('ajouter/', views.ajouter_etudiant, name='ajouter'),
    path('modifier/<int:pk>/', views.modifier_etudiant, name='modifier'),
    path('supprimer/<int:pk>/', views.supprimer_etudiant, name='supprimer'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('login/', auth_views.LoginView.as_view(template_name='etudiants/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
]
