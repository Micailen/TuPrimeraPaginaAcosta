from django.db import models
from django.conf import settings
from django.apps import apps



class Cliente(models.Model):
	nombre = models.CharField(max_length=100)
	telefono = models.CharField(max_length=20)

	def __str__(self):
		return f"{self.nombre} ({self.telefono})"


class Servicio(models.Model):
	OPCIONES_SERVICIO = [
		("Semipermanente", "Semipermanente"),
		("Esculpidas Acrilico", "Esculpidas Acrilico"),
		(" Esculpidas Gel", " Esculpidas Gel"),
	]
	nombre = models.CharField(max_length=30, choices=OPCIONES_SERVICIO)

	def __str__(self):
		return self.nombre


class Turno(models.Model):
	cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
	servicio = models.ForeignKey(Servicio, on_delete=models.CASCADE)
	manicura = models.ForeignKey('Manicura', on_delete=models.SET_NULL, null=True, blank=True)
	dia = models.DateField()
	horario = models.TimeField()


	def __str__(self):
		return f"{self.cliente} - {self.servicio} - {self.dia} {self.horario}"



class Manicura(models.Model):
	usuario = models.OneToOneField('cuentas.UsuarioPersonalizado', on_delete=models.CASCADE, related_name='manicura', null=True, blank=True)
	nombre = models.CharField(max_length=100)
	especialidad = models.CharField(max_length=100, blank=True)
	email = models.EmailField(blank=True)
	telefono = models.CharField(max_length=20, blank=True)
	bio = models.TextField(blank=True, null=True)

	def __str__(self):
		return self.nombre
