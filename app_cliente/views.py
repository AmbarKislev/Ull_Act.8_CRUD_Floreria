from django.shortcuts import render, redirect, get_object_or_404
from .models import Cliente # Importa el modelo Cliente

# Listar clientes
def index(request):
    clientes = Cliente.objects.all()
    return render(request, 'listar_clientes.html', {'clientes': clientes}) # Cambiado nombre de template y contexto

# Ver cliente
def ver_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)
    return render(request, 'ver_cliente.html', {'cliente': cliente}) # Cambiado nombre de template y contexto

# Agregar cliente
def agregar_cliente(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        apellido = request.POST['apellido'] # Nuevo campo
        telefono = request.POST['telefono']
        email = request.POST['email'] # Nuevo campo
        direccion = request.POST['direccion'] # Nuevo campo
        Cliente.objects.create(nombre=nombre, apellido=apellido, telefono=telefono, email=email, direccion=direccion)
        return redirect('inicio') # Asegúrate que 'inicio' en tus urls apunte a la lista de clientes
    return render(request, 'agregar_cliente.html') # Cambiado nombre de template

# Editar cliente
def editar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)
    if request.method == 'POST':
        cliente.nombre = request.POST['nombre']
        cliente.apellido = request.POST['apellido'] # Nuevo campo
        cliente.telefono = request.POST['telefono']
        cliente.email = request.POST['email'] # Nuevo campo
        cliente.direccion = request.POST['direccion'] # Nuevo campo
        cliente.save()
        return redirect('inicio') # Asegúrate que 'inicio' en tus urls apunte a la lista de clientes
    return render(request, 'editar_cliente.html', {'cliente': cliente}) # Cambiado nombre de template y contexto

# Borrar cliente
def borrar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)
    if request.method == 'POST':
        cliente.delete()
        return redirect('inicio') # Asegúrate que 'inicio' en tus urls apunte a la lista de clientes
    return render(request, 'borrar_cliente.html', {'cliente': cliente}) # Cambiado nombre de template y contexto