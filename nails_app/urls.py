from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('turnos/', views.turnos, name='turnos'),
    path('clientes/', views.clientes, name='clientes'),
    path('servicios/', views.servicios, name='servicios'),
    path('crear_cliente/', views.crear_cliente, name='crear_cliente'),
    path('crear_servicio/', views.crear_servicio, name='crear_servicio'),
    path('crear_turno/', views.crear_turno, name='crear_turno'),
    path('buscar_cliente/', views.buscar_cliente, name='buscar_cliente'),
]