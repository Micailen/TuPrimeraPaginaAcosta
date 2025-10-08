from django.shortcuts import render, redirect, get_object_or_404
from .forms import ClienteForm, ServicioForm, TurnoForm, ClienteBusquedaForm
from .models import Cliente, Servicio, Turno
from .forms import ManicuraForm
from .models import Manicura


def manicuras(request):
    manicuras = Manicura.objects.all()
    manicura_usuario = None
    mensaje = request.GET.get('mensaje', '')
    if request.user.is_authenticated:
        manicura_usuario = Manicura.objects.filter(usuario=request.user).first()
    return render(request, 'nails_app/manicuras.html', {'manicuras': manicuras, 'manicura_usuario': manicura_usuario, 'mensaje': mensaje})


def crear_manicura(request):
    mensaje = ""
    if request.method == 'POST':
        form = ManicuraForm(request.POST)
        if form.is_valid():
            form.save()
            mensaje = "¡Manicura agregada con éxito!"
    else:
        form = ManicuraForm()
    return render(request, 'nails_app/crear_manicura.html', {'form': form, 'mensaje': mensaje})


def editar_manicura(request, pk):
    manicura = get_object_or_404(Manicura, pk=pk)
    if request.method == 'POST':
        form = ManicuraForm(request.POST, instance=manicura)
        if form.is_valid():
            form.save()
            return redirect('manicuras')
    else:
        form = ManicuraForm(instance=manicura)
    return render(request, 'nails_app/editar_manicura.html', {'form': form, 'manicura': manicura})


def eliminar_manicura(request, pk):
    manicura = get_object_or_404(Manicura, pk=pk)
    if request.method == 'POST':
        manicura.delete()
        return redirect('manicuras')
    return render(request, 'nails_app/eliminar_manicura.html', {'manicura': manicura})

def buscar_servicio(request):
    resultados = []
    nombre = request.GET.get('nombre', '')
    info = None
    nombre_busqueda = nombre.strip().lower()
    if nombre:
        if nombre_busqueda == 'semipermanente':
            info = 'semipermanente'
        elif 'esculpida' in nombre_busqueda:
            info = 'esculpidas'
        elif 'gel' in nombre_busqueda:
            info = 'gel'
        resultados = Servicio.objects.filter(nombre__icontains=nombre)
    if info == 'semipermanente':
        return render(request, 'nails_app/info_semipermanente.html', {'nombre': nombre})
    elif info == 'esculpidas':
        return render(request, 'nails_app/info_esculpidas.html', {'nombre': nombre})
    elif info == 'gel':
        return render(request, 'nails_app/info_gel.html', {'nombre': nombre})
    return render(request, 'nails_app/buscar_servicio.html', {'resultados': resultados, 'nombre': nombre})
def editar_turno(request, pk):
    turno = get_object_or_404(Turno, pk=pk)
    if request.method == 'POST':
        form = TurnoForm(request.POST, instance=turno)
        if form.is_valid():
            form.save()
            return redirect('turnos')
    else:
        form = TurnoForm(instance=turno)
    return render(request, 'nails_app/editar_turno.html', {'form': form, 'turno': turno})

def eliminar_turno(request, pk):
    turno = get_object_or_404(Turno, pk=pk)
    if request.method == 'POST':
        turno.delete()
        return redirect('turnos')
    return render(request, 'nails_app/eliminar_turno.html', {'turno': turno})


def index(request):
    manicuras = Manicura.objects.all()
    servicios_destacados = []
    mensaje = ""
    if request.method == 'POST':
        form = ManicuraForm(request.POST)
        if form.is_valid():
            form.save()
            mensaje = "¡Manicura registrada con éxito!"
            form = ManicuraForm()
    else:
        form = ManicuraForm()
    from comentarios.models import Comentario
    comentarios = Comentario.objects.filter(aprobado=True).order_by('-fecha')[:10]
    return render(request, 'nails_app/index.html', {
        'manicuras': manicuras,
        'form': form,
        'mensaje': mensaje,
        'servicios_destacados': servicios_destacados,
        'comentarios': comentarios
    })

def turnos(request):
    turnos = Turno.objects.select_related('cliente', 'servicio').all()
    return render(request, 'nails_app/turnos.html', {'turnos': turnos})

def clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'nails_app/clientes.html', {'clientes': clientes})


def crear_cliente(request):
    mensaje = ""
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            mensaje = "¡Cliente guardado con éxito! Ahora selecciona un servicio y luego reserva un turno."
    else:
        form = ClienteForm()
    return render(request, 'nails_app/crear_cliente.html', {'form': form, 'mensaje': mensaje})

def crear_servicio(request):
    mensaje = ""
    if request.method == 'POST':
        form = ServicioForm(request.POST)
        if form.is_valid():
            form.save()
            mensaje = "¡Servicio guardado con éxito!"
    else:
        form = ServicioForm()
    return render(request, 'nails_app/crear_servicio.html', {'form': form, 'mensaje': mensaje})

def crear_turno(request):
    mensaje = ""
    if request.method == 'POST':
        form = TurnoForm(request.POST)
        if form.is_valid():
            form.save()
            mensaje = "¡Turno guardado con éxito!"
    else:
        form = TurnoForm()
    return render(request, 'nails_app/crear_turno.html', {'form': form, 'mensaje': mensaje})

def buscar_cliente(request):
    resultados = []
    form = ClienteBusquedaForm(request.GET or None)
    if form.is_valid() and form.cleaned_data['nombre']:
        nombre = form.cleaned_data['nombre']
        resultados = Cliente.objects.filter(nombre__icontains=nombre)
    return render(request, 'nails_app/buscar_cliente.html', {'form': form, 'resultados': resultados})

from .registro_forms import RegistroManicuraForm

def registrar_manicura(request):
    mensaje = ""
    if request.method == 'POST':
        form = RegistroManicuraForm(request.POST)
        if form.is_valid():
            user = form.save()
            manicura = Manicura.objects.filter(email=form.cleaned_data["email"]).first()
            if manicura:
                mensaje = "¡Manicura registrada con éxito!"
                from django.urls import reverse
                return redirect(f'{reverse("manicuras")}?mensaje={mensaje}')
            else:
                mensaje = "Error: La manicura no se guardó correctamente."
    else:
        form = RegistroManicuraForm()
    return render(request, 'nails_app/registrar_manicura.html', {'form': form, 'mensaje': mensaje})

def nosotras(request):
    return render(request, 'nails_app/nosotras.html')