from django.urls import path
from . import views

urlpatterns = [
    path("cadastrar/", views.cadastrar, name="cadastrar_disciplinas"),
    path("listar/", views.listar, name="listar_disciplinas"),
    path("pesquisar/", views.pesquisar, name="pesquisar_disciplinas"),
    path("atualizar/<int:id>/", views.atualizar, name="atualizar_disciplina"),
    path("deletar/<int:id>/", views.deletar, name="deletar_disciplina"),
]