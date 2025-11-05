from django.db import models

# Create your models here.

class Categoria(models.Model):
    nombre = models.CharField(max_length=64, verbose_name="Nombre")
    created=models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    updated=models.DateTimeField(auto_now=True, verbose_name="Fecha de Edición")

    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    nombre = models.CharField(max_length=64)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, null=True, verbose_name="Categoria")
    precio = models.PositiveIntegerField(verbose_name="Precio")
    stock = models.PositiveIntegerField(verbose_name="Stock")
    imagen = models.ImageField(upload_to="productos", verbose_name="Imagen")
    descripcion = models.TextField(verbose_name="Descripción")
    created=models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    updated=models.DateTimeField(auto_now=True, verbose_name="Fecha de Edición")

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"

    def __str__(self):
        return self.nombre

