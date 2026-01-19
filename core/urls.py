from django.urls import path

from .views import (
    api_login,
    CategoriaListCreateView,
    CategoriaDetailView,
    StatusListCreateView,
    StatusDetailView,
    UnidadeListCreateView,
    UnidadeDetailView,
    SalaListCreateView,
    SalaDetailView,
    BemListCreateView,
    BemDetailView,
)

urlpatterns = [
    # Autenticação
    path("login/", api_login, name="api-login"),

    # Categorias
    path("categorias/", CategoriaListCreateView.as_view()),
    path("categorias/<int:pk>/", CategoriaDetailView.as_view()),

    # Status
    path("status/", StatusListCreateView.as_view()),
    path("status/<int:pk>/", StatusDetailView.as_view()),

    # Unidades
    path("unidades/", UnidadeListCreateView.as_view()),
    path("unidades/<int:pk>/", UnidadeDetailView.as_view()),

    # Salas
    path("salas/", SalaListCreateView.as_view()),
    path("salas/<int:pk>/", SalaDetailView.as_view()),

    # Bens
    path("bens/", BemListCreateView.as_view()),
    path("bens/<int:pk>/", BemDetailView.as_view()),
]
