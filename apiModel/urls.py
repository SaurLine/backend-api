from django.urls import path
from . import views

app_name = 'trabajadores'

urlpatterns = [
    path('',views.index, name='agregar'),
    path('listar/', views.listar_empleados, name='empleados'),
    path('eliminarEmpleado/', views.eliminar_empleado, name='eliminar'),
    path('actualizarEmpleado/<int:id>/', views.editar_empleado, name='editar')
]