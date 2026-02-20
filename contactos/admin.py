from django.contrib import admin
from .models import Contacto
# Register your models here.

@admin.register(Contacto)
class ContactoAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'telefono', 'creado')
    search_fields = ('name', 'email', 'telefono')
