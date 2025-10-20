from django.contrib import admin
from .models import Vehiculo
from registros.models import Registro

class RegistroInline(admin.TabularInline):
    model = Registro
    fields = ('hora_entrada', 'hora_salida', 'valor_total', 'estado')
    readonly_fields = ('hora_entrada', 'hora_salida', 'valor_total')
    extra = 0
    show_change_link = True

@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ('placa', 'tipo', 'marca', 'modelo', 'creado_en')
    search_fields = ('placa', 'marca', 'modelo')
    list_filter = ('tipo',)
    inlines = [RegistroInline]
