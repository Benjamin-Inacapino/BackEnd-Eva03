from django.db import models

# Create your models here.

class LinkRed(models.Model):
    nombre = models.CharField(verbose_name="Red Social", max_length=50)

    url = models.URLField(verbose_name="Enlace",max_length=200, null=True, blank=True)

    icono = models.ImageField(upload_to="redes",verbose_name="Ícono", null=True)

    creado = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")

    actualizado = models.DateTimeField(auto_now=True, verbose_name="Fecha de Actualización")

    class Meta:
        verbose_name = "Link"
        verbose_name_plural = "Links"

    def __str__(self):
        return self.nombre
