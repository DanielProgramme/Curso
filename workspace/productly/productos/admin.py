from django.contrib import admin
from .models import Categoria, Producto


class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre')


class ProductosAdmin(admin.ModelAdmin):
    # hay que colocarle una coma al final para que python reconozcoc que es una tupla
    exclude = ('creado_en', )
    list_display = ('id', 'nombre', 'stock', 'creado_en')


# Register your models here.
admin.site.register(Categoria, CategoriaAdmin)
admin.site.register(Producto, ProductosAdmin)
