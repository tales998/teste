from django.urls import path
from . import views

urlpatterns = [
    path('cadastrar/', views.cadastrar,
         name='cadastrar_matricula'),
    path('listar/', views.listar, name = 'listar_matricula'),
    path('pesquisar/', views.pesquisar, name = 'pesquisar_matricula'),
    path('atualizar/<int:id>/', views.atualizar, name='atualizar_matricula'),
    path('deletar/<int:id>/', views.deletar, name='deletar_matricula'),
]