from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Customer

@admin.register(Customer) # Registramos el modelo Customer en el admin de Django
class CustomerAdmin(admin.ModelAdmin): # Configuramos la forma en que se mostrara el modelo en el admin
    list_display = ("id", "name", "email", "created_at") # Campos que se mostraran en la lista de registros
    search_fields = ("name", "email") # Campos por los que se podra buscar en el admin
# con este codigo registramos el modelo Customer en el panel de administracion de Django,
# permitiendo asi gestionar los registros de clientes a traves de la interfaz administrativa.

# esto nos permite ver, agregar, editar y eliminar clientes desde el admin de Django.