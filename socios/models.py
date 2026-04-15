from django.db import models

class Organizacion(models.Model):
    nombre = models.CharField(max_length=50)
    tipo = models.CharField(choices=[("Fundación", "Fundación"), ("Junta de Vecinos", "Junta de Vecinos"), 
    ("Club Deportivo", "Club Deportivo")])
    direccion = models.CharField(max_length=100)
    contacto = models.CharField(max_length=30)
    descripcion = models.TextField(null=True, blank=True)
    
    def __str__(self):
        return self.nombre

# Create your models here.
