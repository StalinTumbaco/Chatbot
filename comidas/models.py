from django.db import models
from cloudinary.models import CloudinaryField

# Create your models here.
class Comida(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    categoria = models.CharField(max_length=50)
    calorias = models.IntegerField()
    precio = models.DecimalField(max_digits=6, decimal_places=2, default=0.00)

    def __str__(self):
        return self.nombre


class ImagenComida(models.Model):
    comida = models.OneToOneField(Comida, on_delete=models.CASCADE, related_name='imagen')
    imagen = CloudinaryField('image', null=True)

    def __str__(self):
        return f"Imagen de {self.comida.nombre}"


class Ingrediente(models.Model):
    comida = models.ForeignKey(Comida, on_delete=models.CASCADE, related_name='ingredientes')
    nombre = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.nombre} ({self.comida.nombre})"