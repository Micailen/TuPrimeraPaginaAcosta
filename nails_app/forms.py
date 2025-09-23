from django import forms
from .models import Cliente, Servicio, Turno
from django.core.exceptions import ValidationError
import datetime

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ["nombre", "telefono"]


class ServicioForm(forms.ModelForm):
    class Meta:
        model = Servicio
        fields = ["nombre"]


class TurnoForm(forms.ModelForm):
    class Meta:
        model = Turno
        fields = ["cliente", "servicio", "dia", "horario"]
        widgets = {
            "dia": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['cliente'].label_from_instance = lambda obj: obj.nombre
        horarios = [(f"{h:02d}:{m:02d}", f"{h:02d}:{m:02d}") for h in range(9, 19) for m in (0, 30) if not (h == 18 and m > 0)]
        self.fields['horario'].widget = forms.Select(choices=horarios)

    def clean_dia(self):
        dia = self.cleaned_data.get("dia")
        if dia and dia.weekday() > 4:
            raise ValidationError("El día debe ser de lunes a viernes.")
        return dia

class ClienteBusquedaForm(forms.Form):
    nombre = forms.CharField(label="Nombre", max_length=100, required=False)

