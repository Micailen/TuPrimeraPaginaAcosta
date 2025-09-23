from django.shortcuts import render
from .forms import ClienteForm, ServicioForm, TurnoForm, ClienteBusquedaForm
from .models import Cliente, Servicio, Turno

def index(request):
    return render(request, 'nails_app/index.html')

def turnos(request):
    turnos = Turno.objects.select_related('cliente', 'servicio').all()
    return render(request, 'nails_app/turnos.html', {'turnos': turnos})

def clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'nails_app/clientes.html', {'clientes': clientes})

def servicios(request):
    servicios = Servicio.objects.all()
    return render(request, 'nails_app/servicios.html', {'servicios': servicios})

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