from django.db import models

class Tarifa(models.Model):
    VEHICLE_TYPE_CHOICES = (
        ('carro', 'Carro'),
        ('moto', 'Moto'),
        ('camion', 'Camión'),
    )
    tipo_vehiculo = models.CharField(max_length=20, choices=VEHICLE_TYPE_CHOICES)
    valor_por_hora = models.DecimalField(max_digits=10, decimal_places=2)
    activo = models.BooleanField(default=True)

    class Meta:
        unique_together = ('tipo_vehiculo',)

    def __str__(self):
        return f"{self.get_tipo_vehiculo_display()} - {self.valor_por_hora}"
