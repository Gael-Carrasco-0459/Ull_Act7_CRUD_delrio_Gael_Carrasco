from django.shortcuts import render, redirect, get_object_or_404
from .models import Proveedores

# Listar proveedores
def index(request):
    proveedores = Proveedores.objects.all()
    return render(request, 'listar_proveedores.html', {'proveedores': proveedores})

# Ver proveedores (opcional, puedes usarlo si quieres detalle)
def ver_proveedores(request, id):
    proveedores = get_object_or_404(Proveedores, id=id)
    return render(request, 'ver_proveedores.html', {'proveedores': proveedores})

# Agregar proveedores
def agregar_proveedores(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        contacto = request.POST['contacto']
        telefono = request.POST['telefono']
        email = request.POST['email']
        direccion = request.POST['direccion']
        Proveedores.objects.create(nombre=nombre, contacto=contacto ,telefono=telefono, email=email, direccion=direccion)
        return redirect('index')
    return render(request, 'agregar_proveedores.html')

# Editar proveedores
def editar_proveedores(request, id):
    proveedores = get_object_or_404(Proveedores, id=id)
    if request.method == 'POST':
        proveedores.nombre = request.POST['nombre']
        proveedores.contacto = request.POST['contacto']
        proveedores.telefono = request.POST['telefono']
        proveedores.email = request.POST['email']
        proveedores.direccion = request.POST['direccion']
        proveedores.save()
        return redirect('index')
    return render(request, 'editar_proveedores.html', {'proveedores': proveedores})

# Borrar proveedores
def borrar_proveedores(request, id):
    proveedores = get_object_or_404(Proveedores, id=id)
    if request.method == 'POST':
        proveedores.delete()
        return redirect('index')
    return render(request, 'borrar_proveedores.html', {'proveedores': proveedores})
