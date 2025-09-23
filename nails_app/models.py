
from django.db import models

# Modelo Cliente
class Cliente(models.Model):
	nombre = models.CharField(max_length=100)
	telefono = models.CharField(max_length=20)

	def __str__(self):
		return f"{self.nombre} ({self.telefono})"

# Modelo Servicio
class Servicio(models.Model):
	OPCIONES_SERVICIO = [
		("Semipermanente", "Semipermanente"),
		("Esculpidas", "Nails Esculpidas"),
		("Gel", "Nails en Gel"),
	]
	nombre = models.CharField(max_length=30, choices=OPCIONES_SERVICIO)

	def __str__(self):
		return self.nombre

# Modelo Turno
class Turno(models.Model):
	cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
	servicio = models.ForeignKey(Servicio, on_delete=models.CASCADE)
	dia = models.DateField()
	horario = models.TimeField()

	class Meta:
		unique_together = ("dia", "horario")  # No permite turnos duplicados en mismo día y hora

	def __str__(self):
		return f"{self.cliente} - {self.servicio} - {self.dia} {self.horario}"
