from django.urls import path
from . import views 

urlpatterns = [
    path('', views.index, name='index'),
    path('turnos/', views.turnos, name='turnos'),
    path('clientes/', views.clientes, name='clientes'),
    # path('servicios/', views.servicios, name='servicios'),
    path('crear_cliente/', views.crear_cliente, name='crear_cliente'),
    path('crear_servicio/', views.crear_servicio, name='crear_servicio'),
    path('crear_turno/', views.crear_turno, name='crear_turno'),
    path('buscar_cliente/', views.buscar_cliente, name='buscar_cliente'),
    path('buscar_servicio/', views.buscar_servicio, name='buscar_servicio'),
    path('editar_turno/<int:pk>/', views.editar_turno, name='editar_turno'),
    path('eliminar_turno/<int:pk>/', views.eliminar_turno, name='eliminar_turno'),
    path('registrar_manicura/', views.registrar_manicura, name='registrar_manicura'),
    path('crear_manicura/', views.crear_manicura, name='crear_manicura'),
    path('manicuras/crear/', views.crear_manicura, name='manicuras_crear'),
    path('editar_manicura/<int:pk>/', views.editar_manicura, name='editar_manicura'),
    path('eliminar_manicura/<int:pk>/', views.eliminar_manicura, name='eliminar_manicura'),
    path('manicuras/', views.manicuras, name='manicuras'),
    path('nosotras/', views.nosotras, name='nosotras'),
]