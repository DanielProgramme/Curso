from django.http import Http404, HttpResponse
from django.shortcuts import render, get_object_or_404

from .forms import ProductoForm
from .models import Producto

# Create your views here.

# /productos


def index(request):

    # .values()
    productos = Producto.objects.all()
    # productos  = Producto.objects.filter(puntaje)
    # productos  = Producto.objects.get(id = 3)
    # print(productos)
    # return JsonResponse(list(productos), safe = False)
    return render(

        request,
        'index.html',
        context={'productos': productos}
    )


def detalle(request, producto_id):

    producto = get_object_or_404(Producto, id=producto_id)

    # producto = Producto.objects.get(id=producto_id)

    return render(
        request,
        'detalle.html',
        context={'producto': producto})


def formulario(request):
    form = ProductoForm() # instancia de la clase formulario

    return render(
        request,
        'producto_form.html',
        {'form': form}
    )

