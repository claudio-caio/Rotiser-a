from django.shortcuts import render
from apps.catalogo.models import Categoria


def index(request):

    categorias = Categoria.objects.all()

    return render(request,"index.html",{
        "categorias":categorias
    })
""" def home(request):
    return HttpResponse("¡Bienvenido a mi blog de mascotas!") """