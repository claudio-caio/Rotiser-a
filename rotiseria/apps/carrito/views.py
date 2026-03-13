from django.contrib import messages
from django.shortcuts import redirect, render, get_object_or_404

from apps.catalogo.models import Producto
from .cart import Cart
from .context_processors import rotiseria_abierta


def agregar_carrito(request, producto_id):
    """Agrega un producto al carrito solo si la rotisería está abierta."""

    if not rotiseria_abierta():
        messages.error(
            request,
            "La rotisería está cerrada. No se pueden agregar productos al carrito en este momento.",
        )
        return redirect(request.META.get("HTTP_REFERER", "ver_carrito"))

    cart = Cart(request)
    cantidad = int(request.POST.get("cantidad", 1))
    cart.add(producto_id, cantidad)

    return redirect(request.META.get("HTTP_REFERER"))


def eliminar_item(request, producto_id):

    cart = Cart(request)

    cart.remove(producto_id)

    return redirect("ver_carrito")


def ver_carrito(request):

    cart = Cart(request)

    productos = Producto.objects.filter(
        id__in=cart.cart.keys()
    )

    items = []
    total = 0

    for producto in productos:

        cantidad = cart.cart[str(producto.id)]

        subtotal = producto.precio * cantidad

        items.append({
            "producto": producto,
            "cantidad": cantidad,
            "subtotal": subtotal
        })

        total += subtotal

    return render(
        request,
        "carrito/carrito.html",
        {
            "items": items,
            "total": total
        }
    )