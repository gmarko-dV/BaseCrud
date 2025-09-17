from django.db import models

# Create your models here.
class  Mascota(models.Model):
    nombre = models.CharField(verbose_name="nombre",max_length=50)
    especie = models.CharField(verbose_name="especie",max_length=50)
    edad = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.nombre} ({self.especie})"
    

