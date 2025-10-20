from django.contrib import admin
from django.urls import path
from parkingapp import views
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('registrar/', views.registrar_vehiculo, name='registrar_vehiculo'),
    path('vehiculos/', views.lista_vehiculos, name='lista_vehiculos'),
]
