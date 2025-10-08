from django.db import models
from nails_app.models import Manicura, Servicio
from cuentas.models import UsuarioPersonalizado

class Comentario(models.Model):
    usuario = models.ForeignKey(UsuarioPersonalizado, on_delete=models.SET_NULL, null=True, blank=True)
    manicura = models.ForeignKey(Manicura, on_delete=models.SET_NULL, null=True, blank=True)
    servicio = models.ForeignKey(Servicio, on_delete=models.SET_NULL, null=True, blank=True)
    texto = models.TextField("Comentario", max_length=500)
    calificacion = models.PositiveSmallIntegerField("Calificación", choices=[(i, str(i)) for i in range(1, 6)])
    fecha = models.DateTimeField(auto_now_add=True)
    aprobado = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.usuario} - {self.calificacion} estrellas"
    
    class Meta:
        app_label = 'comentarios'
