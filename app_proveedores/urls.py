from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('<int:id>', views.ver_proveedores, name='ver_proveedores'),
    path('agregar/', views.agregar_proveedores, name='agregar_proveedores'),
    path('editar/<int:id>/', views.editar_proveedores, name='editar_proveedores'),
    path('borrar/<int:id>/', views.borrar_proveedores, name='borrar_proveedores'),
]