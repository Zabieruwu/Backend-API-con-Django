from django.db import models

# Create your models here.
from django.db import models

# este es un modelo de ejemplo para la aplicacion de customers
class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.email})"
# lo que logramos con este modelo es definir una tabla en la base de datos para almacenar informacion de clientes,
# con campos para el nombre, correo electronico y la fecha de creacion del registro.