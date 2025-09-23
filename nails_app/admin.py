from django.contrib import admin
from .models import Cliente, Servicio, Turno

# Register your models here.

admin.site.register(Cliente)
admin.site.register(Servicio)

@admin.register(Turno)
class TurnoAdmin(admin.ModelAdmin):
    list_display = ("cliente", "servicio", "dia", "horario")
    search_fields = ("cliente__nombre", "servicio__nombre", "dia")
