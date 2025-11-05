from django.contrib import admin
from .models import Producto as Productos, Categoria as Categorias
# Register your models here.

class CategoriasAdmin(admin.ModelAdmin):
	readonly_fields=('created','updated')

class ProductosAdmin(admin.ModelAdmin):
	readonly_fields=('created','updated')

admin.site.register(Productos, ProductosAdmin)
admin.site.register(Categorias, CategoriasAdmin)
