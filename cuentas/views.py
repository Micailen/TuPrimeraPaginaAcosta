from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegistroUsuarioForm, LoginUsuarioForm, EditarPerfilForm
from nails_app.forms import ManicuraForm
from django.urls import reverse
from django.http import HttpResponseRedirect

def registro_usuario(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST, request.FILES)
        if form.is_valid():
            usuario = form.save()
            from nails_app.models import Manicura
            Manicura.objects.create(
                usuario=usuario,
                nombre=usuario.username,
                email=usuario.email,
                telefono="",
                especialidad="",
                bio=usuario.bio if hasattr(usuario, 'bio') else ""
            )
            login(request, usuario)

            messages.success(request, "Registro exitoso. ¡Bienvenido!")
            return redirect('index')
        else:
            messages.error(request, "Error en el registro. Por favor, corrige los errores.")
    else:
        form = RegistroUsuarioForm()
    return render(request, 'cuentas/registro.html', {'form': form})

@login_required
def profile_view(request):
    from nails_app.models import Manicura
    manicura = Manicura.objects.filter(usuario=request.user).first()
    manicura_form = None
    manicura_message = ""
    if manicura:
        if request.method == 'POST' and 'manicura_submit' in request.POST:
            manicura_form = ManicuraForm(request.POST, instance=manicura)
            if manicura_form.is_valid():
                manicura_form.save()
                manicura_message = "Datos de manicura actualizados con éxito."
        else:
            manicura_form = ManicuraForm(instance=manicura)
    # Perfil de usuario
    if request.method == 'POST' and 'user_submit' in request.POST:
        form = EditarPerfilForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Perfil actualizado con éxito.")
            return redirect('profile')
        else:
            form = EditarPerfilForm(instance=request.user)
            messages.error(request, "Error al actualizar el perfil. Por favor, corrige los errores.")
    else:
        form = EditarPerfilForm(instance=request.user)
    return render(request, 'cuentas/profile.html', {
        'form': form,
        'manicura': manicura,
        'manicura_form': manicura_form,
        'manicura_message': manicura_message
    })

def custom_logout(request):
    if request.method in ["GET", "POST"]:
        logout(request)
        return HttpResponseRedirect(reverse('index'))
    return render(request, 'cuentas/logout_error.html')
