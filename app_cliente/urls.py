from django.urls import path
from app_cliente import views # Asumiendo que tus vistas de cliente están en app_cliente/views.py

urlpatterns = [
    path('', views.index, name='inicio'), # O puedes cambiarlo a views.listar_clientes, etc.
    path('<int:id>', views.ver_cliente, name='ver_cliente'),
    path('agregar/', views.agregar_cliente, name='agregar_cliente'),
    path('editar/<int:id>/', views.editar_cliente, name='editar_cliente'),
    path('borrar/<int:id>/', views.borrar_cliente, name='borrar_cliente'),
]