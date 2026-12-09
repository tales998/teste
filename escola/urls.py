from django.contrib import admin
from django.urls import path, include
from . import views


urlpatterns = [
    path("admin/", admin.site.urls),
    path('', views.index, name='index'),
    path("alunos/", include("alunos.urls")),
    path("professor/", include("professor.urls")),
    path("livros/", include("livros.urls")),
    path("matriculas/", include("matriculas.urls")),
    path("disciplinas/", include("disciplinas.urls")),
]