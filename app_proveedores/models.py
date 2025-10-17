from django.db import models

# Create your models here.

class Proveedores(models.Model):
    nombre=models.CharField(max_length=50)
    contacto=models.CharField(max_length=50)
    telefono=models.CharField(max_length=50)
    email=models.EmailField(max_length=254)
    direccion=models.CharField(max_length=100)
    def __str__(self):
        return f'proveedores: {self.nombre}{self.contacto}{self.telefono}{self.email}{self.direccion}'
