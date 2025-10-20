from django.db import models
from django.utils import timezone
from django.core.validators import MinValueValidator
from vehiculos.models import Vehiculo
from tarifas.models import Tarifa
from usuarios.models import CustomUser

class Servicio(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, null=True)
    precio = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(0)])

    def __str__(self):
        return f"{self.nombre} - {self.precio}"

class Registro(models.Model):
    ESTADO_CHOICES = (
        ('activo', 'Activo'),
        ('finalizado', 'Finalizado'),
        ('cancelado', 'Cancelado'),
    )
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE, related_name='registros')
    hora_entrada = models.DateTimeField(default=timezone.now)
    hora_salida = models.DateTimeField(blank=True, null=True)
    tarifa_aplicada = models.ForeignKey(Tarifa, on_delete=models.SET_NULL, null=True, blank=True)
    valor_total = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    operador = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='activo')
    servicios = models.ManyToManyField(Servicio, through='ServicioUso', blank=True)

    class Meta:
        ordering = ['-hora_entrada']

    def __str__(self):
        return f"{self.vehiculo.placa} - {self.hora_entrada:%Y-%m-%d %H:%M}"

    def calcular_valor(self, cobrar_por_hora=True):
        if not self.hora_salida:
            return None
        import math
        delta = self.hora_salida - self.hora_entrada
        horas = delta.total_seconds() / 3600
        horas_cobradas = int(math.ceil(horas)) if cobrar_por_hora else horas
        tarifa = self.tarifa_aplicada.valor_por_hora if self.tarifa_aplicada else 0
        servicio_total = sum([uso.servicio.precio * uso.cantidad for uso in self.serviciouso_set.all()])
        total = (horas_cobradas * tarifa) + servicio_total
        self.valor_total = total
        return total

class ServicioUso(models.Model):
    registro = models.ForeignKey(Registro, on_delete=models.CASCADE)
    servicio = models.ForeignKey(Servicio, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    aplicado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('registro', 'servicio')

    def __str__(self):
        return f"{self.servicio.nombre} x{self.cantidad} ({self.registro})"
