from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_traiteurs, name = 'liste_traiteur'),
    path('<int:id>', views.detail_traiteur, name="detail_traiteur"),
    path('formulaire/', views.ajouter_traiteur, name='ajouter_traiteur')
]