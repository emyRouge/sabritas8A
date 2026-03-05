from django.db import models

class Sabrita(models.Model):
    nombre = models.CharField(max_length=100)
    marca = models.CharField(max_length=100)
    sabor = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    cantidad = models.PositiveIntegerField()
    payload_cifrado = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} - {self.marca}"