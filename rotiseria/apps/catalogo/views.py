from django.shortcuts import render, get_object_or_404
from .models import Producto, Categoria


def catalogo(request):

    productos = Producto.objects.filter(activo=True)

    return render(
        request,
        "catalogo/catalogo.html",
        {"productos":productos}
    )


def categoria(request, id):

    categoria = get_object_or_404(Categoria, id=id)

    productos = Producto.objects.filter(categoria=categoria, activo=True)

    return render(
        request,
        "catalogo/categoria.html",
        {"categoria": categoria, "productos": productos}
    )