from django.db import models
from django.utils import timezone


class Negocio(models.Model):

    nombre = models.CharField(max_length=200)

    telefono_whatsapp = models.CharField(max_length=20)

    abierto = models.BooleanField(default=True)

    hora_apertura = models.TimeField()

    hora_cierre = models.TimeField()

    def __str__(self):
        return self.nombre

    def esta_abierto(self, ahora=None):
        """Determina si el negocio está abierto en el momento dado."""

        if not self.abierto:
            return False

        ahora = ahora or timezone.localtime().time()

        if self.hora_apertura <= self.hora_cierre:
            return self.hora_apertura <= ahora < self.hora_cierre

        # Cruza medianoche (p.ej. 19:00 - 00:30)
        return ahora >= self.hora_apertura or ahora < self.hora_cierre

    @classmethod
    def obtener_activo(cls):
        """Devuelve el primer negocio configurado (o None)."""
        return cls.objects.first()