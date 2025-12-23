from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Customer
from .serializers import CustomerSerializer

class CustomerListCreateView(generics.ListCreateAPIView):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer


class CustomerDetailView(generics.RetrieveAPIView):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
# Estas vistas permiten listar y crear clientes, asi como obtener detalles de un cliente especifico.
# Utilizan las clases genericas de Django REST Framework para simplificar la implementacion de la API.
# Con estas vistas, podemos manejar solicitudes HTTP GET para listar clientes y POST para crear nuevos clientes,
# asi como solicitudes GET para obtener detalles de un cliente en particular.
