from django.db import models
from django.core.validators import RegexValidator

placa_validator = RegexValidator(
    regex=r'^[A-Z0-9-]{4,8}$',
    message='Placa inválida. Solo mayúsculas, números y guiones, entre 4 y 8 caracteres.'
)

class Vehiculo(models.Model):
    TIPO_CHOICES = (
        ('carro', 'Carro'),
        ('moto', 'Moto'),
        ('camion', 'Camión'),
    )
    placa = models.CharField(max_length=15, unique=True, validators=[placa_validator])
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    marca = models.CharField(max_length=50, blank=True, null=True)
    modelo = models.CharField(max_length=50, blank=True, null=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.placa} ({self.get_tipo_display()})"
