from django.db import models
from Negocio.models import Producto

# Create your models here.

class Comentario(models.Model):
    nombre = models.CharField(max_length=64)
    descripcion = models.TextField()
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT, null=True, verbose_name="Producto")

    def __str__(self):
        if len(self.descripcion) <= 50:
            descripcion_corto = self.descripcion[:50]
        else:
            descripcion_corto = self.descripcion[:47] + "..."

        return "%s - %s" % (self.nombre, descripcion_corto)
