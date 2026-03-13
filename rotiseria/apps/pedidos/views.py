from django.shortcuts import render, redirect
from urllib.parse import quote_plus

from .models import Pedido, ItemPedido
from apps.catalogo.models import Producto
from apps.carrito.cart import Cart


WHATSAPP_PHONE = "3734530064"


def _build_whatsapp_message(nombre, telefono, modalidad, direccion, items, total):
    """Construye el texto del mensaje para enviar por WhatsApp."""

    lines = [
        "Nuevo pedido - Rotisería",
        f"Nombre: {nombre}",
        f"Teléfono: {telefono}",
        f"Modalidad: {modalidad}",
    ]

    if direccion:
        lines.append(f"Dirección: {direccion}")

    lines.append("")
    lines.append("Productos:")

    for item in items:
        prod = item["producto"]
        cantidad = item["cantidad"]
        subtotal = item["subtotal"]
        lines.append(f"- {prod.nombre} x{cantidad} = ${subtotal}")

    lines.append("")
    lines.append(f"Total: ${total}")

    # WhatsApp requiere URL-encoding; adicionamos saltos de línea con %0A.
    return quote_plus("\n".join(lines))


def confirmar_pedido(request):

    cart = Cart(request)

    productos = Producto.objects.filter(id__in=cart.cart.keys())

    items = []
    total = 0

    for producto in productos:

        cantidad = cart.cart[str(producto.id)]

        subtotal = producto.precio * cantidad

        total += subtotal

        items.append({
            "producto": producto,
            "cantidad": cantidad,
            "subtotal": subtotal
        })

    if request.method == "POST":

        nombre = request.POST["nombre"]
        telefono = request.POST["telefono"]
        modalidad = request.POST["modalidad"]
        direccion = request.POST.get("direccion", "")

        pedido = Pedido.objects.create(
            nombre=nombre,
            telefono=telefono,
            modalidad=modalidad,
            direccion=direccion,
            total=total
        )

        for item in items:

            ItemPedido.objects.create(
                pedido=pedido,
                producto=item["producto"],
                cantidad=item["cantidad"],
                precio=item["producto"].precio
            )

        request.session["cart"] = {}

        whatsapp_text = _build_whatsapp_message(
            nombre=nombre,
            telefono=telefono,
            modalidad=modalidad,
            direccion=direccion,
            items=items,
            total=total,
        )

        whatsapp_url = f"https://wa.me/{WHATSAPP_PHONE}?text={whatsapp_text}"

        return redirect(whatsapp_url)

    return render(request, "pedidos/confirmar.html", {
        "items": items,
        "total": total
    })