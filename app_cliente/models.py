from django.db import models

# Create your models here.
class Cliente(models.Model):
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50) # Nuevo campo
    telefono = models.CharField(max_length=15) # Aumenté el max_length para teléfonos
    email = models.EmailField(max_length=100, unique=True) # Nuevo campo, email es único
    direccion = models.CharField(max_length=200) # Nuevo campo

    def __str__(self):
        return f'Cliente: {self.nombre} {self.apellido} - {self.email}'