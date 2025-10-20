from django.contrib import admin
from .models import Tarifa

@admin.register(Tarifa)
class TarifaAdmin(admin.ModelAdmin):
    list_display = ('tipo_vehiculo', 'valor_por_hora', 'activo')
    list_filter = ('tipo_vehiculo', 'activo')
    search_fields = ('tipo_vehiculo',)
