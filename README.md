# SmartParkingApp - Proyecto Django (Entrega)

## Descripción
SmartParkingApp es una aplicación Django para la gestión digital de parqueaderos. Permite:
- Registrar vehículos
- Registrar entradas y salidas
- Configurar tarifas por tipo de vehículo
- Calcular automáticamente el valor a pagar por registro
- Gestionar servicios adicionales

## Estructura
- usuarios/: CustomUser y perfiles
- vehiculos/: modelo Vehiculo
- tarifas/: modelo Tarifa
- registros/: Registro, Servicio, ServicioUso

## Instrucciones rápidas
1. Crear y activar un entorno virtual
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```
2. Instalar dependencias
   ```bash
   pip install -r requirements.txt
   ```
3. Migraciones y superusuario
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   ```
4. Ejecutar servidor
   ```bash
   python manage.py runserver
   ```
5. Acceder al admin: http://127.0.0.1:8000/admin

## Notas
- El proyecto usa SQLite por defecto (db.sqlite3).
- Revisa `smartparking/settings.py` para cambiar configuraciones (SECRET_KEY, DEBUG, DATABASES).
- Sube este repositorio a GitHub como entrega final y comparte el enlace con el docente.
