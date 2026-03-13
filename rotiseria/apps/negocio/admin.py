from django.contrib import admin
from .models import Negocio


@admin.register(Negocio)
class NegocioAdmin(admin.ModelAdmin):
    list_display = ["nombre", "abierto", "hora_apertura", "hora_cierre"]
    list_editable = ["abierto", "hora_apertura", "hora_cierre"]
