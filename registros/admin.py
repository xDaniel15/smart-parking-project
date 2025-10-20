from django.contrib import admin
from .models import Registro, Servicio, ServicioUso
from tarifas.models import Tarifa

class ServicioUsoInline(admin.TabularInline):
    model = ServicioUso
    extra = 0

@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio')
    search_fields = ('nombre',)

@admin.register(Registro)
class RegistroAdmin(admin.ModelAdmin):
    list_display = ('vehiculo', 'hora_entrada', 'hora_salida', 'valor_total', 'estado', 'tarifa_aplicada')
    search_fields = ('vehiculo__placa', 'operador__username')
    list_filter = ('estado', 'tarifa_aplicada__tipo_vehiculo',)
    inlines = [ServicioUsoInline]
    readonly_fields = ('valor_total',)

    actions = ['finalizar_registro']

    def finalizar_registro(self, request, queryset):
        import datetime
        updated = 0
        for reg in queryset.filter(estado='activo'):
            reg.hora_salida = reg.hora_salida or datetime.datetime.now(tz=reg.hora_entrada.tzinfo)
            if not reg.tarifa_aplicada:
                try:
                    reg.tarifa_aplicada = Tarifa.objects.get(tipo_vehiculo=reg.vehiculo.tipo, activo=True)
                except Tarifa.DoesNotExist:
                    reg.tarifa_aplicada = None
            reg.calcular_valor()
            reg.estado = 'finalizado'
            reg.save()
            updated += 1
        self.message_user(request, f"Registros finalizados: {updated}")
    finalizar_registro.short_description = "Finalizar registros seleccionados"
