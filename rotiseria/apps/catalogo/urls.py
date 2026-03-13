from django.urls import path
from .views import catalogo, categoria

urlpatterns = [

    path("",catalogo,name="catalogo"),
    path("categoria/<int:id>/", categoria, name="categoria"),

]