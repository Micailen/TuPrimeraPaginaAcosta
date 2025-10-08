
from django.shortcuts import render, redirect, get_object_or_404
from .models import Comentario
from .forms import ComentarioForm
from django.contrib.auth.decorators import login_required
from nails_app.models import Manicura

def dejar_comentario(request):
    if request.method == 'POST':
        form = ComentarioForm(request.POST)
        if form.is_valid():
            comentario = form.save(commit=False)
            # No se asigna usuario, es anónimo
            comentario.aprobado = True  # Se publica automáticamente
            comentario.save()
            return redirect('index')
    else:
        form = ComentarioForm()
    return render(request, 'comentarios/dejar_comentario.html', {'form': form})

def comentarios_principales(request):
	comentarios = Comentario.objects.filter(aprobado=True).order_by('-fecha')[:10]
	return render(request, 'nails_app/index.html', {'comentarios': comentarios})

@login_required
def borrar_comentario(request, comentario_id):
	comentario = get_object_or_404(Comentario, id=comentario_id)
	# Verifica si el usuario logueado es una manicura
	es_manicura = hasattr(request.user, 'manicura') and request.user.manicura is not None
	if es_manicura:
		comentario.delete()
		return redirect('index')
	else:
		return render(request, 'comentarios/no_permiso.html')
