from django.contrib import admin
from .models import Categoria, Producto


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "ver_imagen")

    def ver_imagen(self, obj):
        if obj.imagen:
            return f"<img src='{obj.imagen.url}' width='50'>"
        return "Sin imagen"

    ver_imagen.allow_tags = True


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):

    list_display = ("nombre", "categoria", "precio", "activo")

    list_filter = ("categoria", "activo")

    search_fields = ("nombre",)