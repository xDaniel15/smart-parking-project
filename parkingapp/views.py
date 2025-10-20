from django.shortcuts import render, redirect
from .models import Vehiculo
from django.utils import timezone

# Create your views here.
def home(request):
    return render(request, 'home.html')

def registrar_vehiculo(request):
    if request.method == 'POST':
        placa = request.POST.get('placa')
        tipo = request.POST.get('tipo')

        # Crear y guardar el vehículo
        Vehiculo.objects.create(
            placa=placa,
            tipo=tipo,
            hora_ingreso=timezone.now()
        )
        return redirect('lista_vehiculos')

    return render(request, 'parkingapp/registrar_vehiculo.html')

def lista_vehiculos(request):
    vehiculos = Vehiculo.objects.all().order_by('-hora_ingreso')
    return render(request, 'parkingapp/lista_vehiculos.html', {'vehiculos': vehiculos})