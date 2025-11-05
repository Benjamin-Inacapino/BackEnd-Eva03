from django.contrib import admin
from .models import LinkRed

# Register your models here.

class LinkRedAdmin(admin.ModelAdmin):
    readonly_fields=('creado', 'actualizado')

admin.site.register(LinkRed,LinkRedAdmin)
