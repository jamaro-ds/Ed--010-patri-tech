from django.db import models


class Categoria(models.Model):
    nome = models.CharField(max_length=120)
    endereco = models.TextField(blank=True)

    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"

    def __str__(self):
        return self.nome


class Unidade(models.Model):
    nome = models.CharField(max_length=120)
    endereco = models.CharField(max_length=200, blank=True)

    class Meta:
        verbose_name = "Unidade"
        verbose_name_plural = "Unidades"

    def __str__(self):
        return self.nome


class Sala(models.Model):
    unidade = models.ForeignKey(
        Unidade,
        on_delete=models.CASCADE,
        related_name="salas"
    )
    nome = models.CharField(max_length=120)

    class Meta:
        verbose_name = "Sala"
        verbose_name_plural = "Salas"
        unique_together = ("unidade", "nome")

    def __str__(self):
        return f"{self.unidade.nome} - {self.nome}"


class Status(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)

    class Meta:
        verbose_name = "Status"
        verbose_name_plural = "Status"

    def __str__(self):
        return self.nome


class Bem(models.Model):
    nome = models.CharField(max_length=200)
    tombo = models.CharField(max_length=50, unique=True)

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name="bens",
        null=True,
        blank=True
    )

    unidade = models.ForeignKey(
        Unidade,
        on_delete=models.PROTECT,
        related_name="bens"
    )

    sala = models.ForeignKey(
        Sala,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    status = models.ForeignKey(
        Status,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Bem"
        verbose_name_plural = "Bens"
        ordering = ["-criado_em"]

    def __str__(self):
        return f"{self.nome} ({self.tombo})"
