from django.urls import path
from . import views

urlpatterns = [

    path(
        "agregar/<int:producto_id>/",
        views.agregar_carrito,
        name="agregar_carrito"
    ),

    path(
        "eliminar/<int:producto_id>/",
        views.eliminar_item,
        name="eliminar_item"
    ),

    path(
        "ver/",
        views.ver_carrito,
        name="ver_carrito"
    ),

]