from django.db import models
from apps.catalogo.models import Producto


class Pedido(models.Model):

    nombre = models.CharField(max_length=200)

    telefono = models.CharField(max_length=20)

    modalidad = models.CharField(
        max_length=20,
        choices=[('domicilio', 'Domicilio'), ('retiro', 'Retiro')],
        default='domicilio'
    )

    direccion = models.CharField(max_length=300)

    fecha = models.DateTimeField(auto_now_add=True)

    total = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Pedido {self.id} - {self.nombre}"


class ItemPedido(models.Model):

    pedido = models.ForeignKey(
        Pedido,
        on_delete=models.CASCADE,
        related_name="items"
    )

    producto = models.ForeignKey(
        Producto,
        on_delete=models.CASCADE
    )

    cantidad = models.IntegerField()

    precio = models.DecimalField(max_digits=10, decimal_places=2)