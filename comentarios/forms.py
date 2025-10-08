from django import forms
from .models import Comentario

class ComentarioForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = ['manicura', 'servicio', 'texto', 'calificacion']
        widgets = {
            'calificacion': forms.Select(choices=[(i, str(i)) for i in range(1, 6)]),
            'texto': forms.Textarea(attrs={'rows': 3}),
        }
