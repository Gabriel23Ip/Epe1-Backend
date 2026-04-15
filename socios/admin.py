from django.contrib import admin
from .models import Organizacion
class OrganizacionAdmin(admin.ModelAdmin):
    list_display = ("nombre", "tipo", "direccion", "contacto", "descripcion")
    search_fields = ("nombre",)

admin.site.register(Organizacion, OrganizacionAdmin)

# Register your models here.
