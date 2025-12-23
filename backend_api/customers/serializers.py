from rest_framework import serializers
from .models import Customer

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ["id", "name", "email", "created_at"]
# Este serializer convierte las instancias del modelo Customer a formatos como JSON o XML y viceversa.
# Esto es esencial para enviar y recibir datos a traves de una API RESTful.