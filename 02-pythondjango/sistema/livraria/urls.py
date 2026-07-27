from django.urls import path
#importa as funções
from . import views

#monta as rotas
urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('sobre', views.sobre, name='sobre'),
    path('livros', views.livros, name='livros'),
    path('livros/criar', views.criar, name='criar'),
    path('livros/alterar', views.alterar, name='alterar'),
]
