from django.db import models


class Categoria(models.Model):

    nombre = models.CharField(max_length=100)

    imagen = models.ImageField(upload_to="categorias/", blank=True, null=True)

    def __str__(self):
        return self.nombre


class Producto(models.Model):

    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)

    nombre = models.CharField(max_length=200)

    descripcion = models.TextField(blank=True)

    precio = models.DecimalField(max_digits=10, decimal_places=2)

    imagen = models.ImageField(upload_to="productos/")

    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre