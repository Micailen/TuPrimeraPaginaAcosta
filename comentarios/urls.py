
from django.urls import path
from . import views

urlpatterns = [
    path('dejar/', views.dejar_comentario, name='dejar_comentario'),
    path('borrar/<int:comentario_id>/', views.borrar_comentario, name='borrar_comentario'),
]
