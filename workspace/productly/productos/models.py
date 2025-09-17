from django.db import models
from django.utils import timezone
# Create your models here.

#siempre hay que crearlo asi usar este mismo modelo
class Categoria(models.Model):
    nombre = models.CharField(max_length=255)


    def __str__(self):
        return self.nombre


class Producto(models.Model):
    nombre = models.CharField(max_length=255)
    stock = models.IntegerField()
    puntaje = models.FloatField()
    # cascade: eliminar el producto
    # protect:lanza un error
    # restrict: solo elimina si no existen productos
    # set_null: actualiza a valor nulo
    # set_default: asigna valor por defecto default=1
    categoria = models.ForeignKey(Categoria,
                                  on_delete=models.CASCADE
                                  )
  


    creado_en = models.DateTimeField(default=timezone.now)

    
    def __str__(self):
        return self.nombre