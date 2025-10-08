from django.contrib import admin
from .models import Comentario

@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
	list_display = ('usuario', 'manicura', 'servicio', 'calificacion', 'fecha', 'aprobado')
	search_fields = ('usuario__username', 'manicura__nombre', 'servicio__nombre', 'texto')
	list_filter = ('aprobado', 'calificacion', 'fecha')
