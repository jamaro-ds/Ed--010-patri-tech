from django.contrib import admin
from .models import Categoria, Unidade, Sala, Status, Bem


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "endereco")
    search_fields = ("nome",)
    ordering = ("nome",)


@admin.register(Unidade)
class UnidadeAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "endereco")
    search_fields = ("nome", "endereco")
    ordering = ("nome",)


@admin.register(Sala)
class SalaAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "unidade")
    list_filter = ("unidade",)
    search_fields = ("nome",)
    ordering = ("unidade", "nome")
    autocomplete_fields = ("unidade",)


@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "descricao")
    search_fields = ("nome",)
    ordering = ("nome",)


@admin.register(Bem)
class BemAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "nome",
        "tombo",
        "categoria",
        "status",
        "unidade",
        "sala",
        "criado_em",
    )
    list_filter = ("categoria", "status", "unidade")
    search_fields = ("nome", "tombo")
    ordering = ("-criado_em",)
    autocomplete_fields = ("categoria", "status", "unidade", "sala")
