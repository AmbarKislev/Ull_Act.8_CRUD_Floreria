from django.contrib import admin

# Register your models here.
from .models import Cliente # Importa el modelo Cliente en lugar de Estudiante

admin.site.register(Cliente) # Registra el modelo Cliente