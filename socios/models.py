from django.db import models

class Organizacion(models.Model):
    nombre = models.CharField(max_length=50)
    tipo = models.CharField(choices=[("FUND", "Fundación"), ("JV", "Junta de Vecinos"), 
    ("CD", "Club Deportivo")])
    direccion = models.CharField(max_length=100)
    contacto = models.CharField(max_length=30)
    descripcion = models.TextField(null=True, blank=True)
    
    def __str__(self):
        return self.nombre

# Create your models here.
