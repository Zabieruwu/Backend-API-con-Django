from django.urls import path
from .views import CustomerListCreateView, CustomerDetailView, HealthCheckView

urlpatterns = [
    path("customers/", CustomerListCreateView.as_view()),
    path("customers/<int:pk>/", CustomerDetailView.as_view()),
    path("health/", HealthCheckView.as_view()),
]
# Estas rutas URL permiten acceder a las vistas para listar/crear clientes y obtener detalles de un cliente especifico.
# Con estas rutas, podemos manejar solicitudes HTTP GET y POST en /customers/ y solicitudes GET en /customers/<id>/.
# Esto es fundamental para exponer la funcionalidad de gestion de clientes a traves de una API RESTful.
# Estas rutas se integran con el enrutador principal del proyecto Django para que sean accesibles desde el exterior.
# Al definir estas rutas, facilitamos la interaccion con los datos de clientes desde aplicaciones frontend u otros servicios.
# Por ejemplo, un cliente frontend puede hacer una solicitud GET a /customers/ para obtener una lista de clientes,
# o una solicitud POST a la misma URL para crear un nuevo cliente.
# De igual manera, puede hacer una solicitud GET a /customers/1/ para obtener los detalles del cliente con ID 1.
# En resumen, estas rutas son esenciales para habilitar la comunicacion entre el cliente y el servidor
# en una aplicacion web basada en Django y Django REST Framework.
