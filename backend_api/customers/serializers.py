from rest_framework import serializers
from .models import Customer

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ["id", "name", "email", "created_at"]

    def validate_email(self, value):
        if Customer.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already exists")
        return value
# Este serializer convierte las instancias del modelo Customer a formatos como JSON o XML y viceversa.
# Esto es esencial para enviar y recibir datos a traves de una API RESTful.
# Ademas, incluye una validacion personalizada para asegurar que el correo electronico sea unico
# al crear un nuevo cliente, evitando asi duplicados en la base de datos.