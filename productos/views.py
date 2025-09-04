from django.shortcuts import render

# Create your views here.

def inicio(request):
    return render(request, 'inicio.html')

def elect(request):
    datos = {
        'titulo': 'Electrónica',
        'producto1': 'Notebook Mac',
        'producto2': 'Celular Iphone 12',
        'producto3': 'Consola Nintendo Switch 2'
    }
    return render(request, 'productos.html', datos)

def jug(request):
    datos = {
        'titulo': 'Juguetería',
        'producto1': 'Pelota de fútbol',
        'producto2': 'Bobba Fett',
        'producto3': 'Lego Star Wars'
    }
    return render(request, 'productos.html', datos)

def rop(request):
    datos = {
        'titulo': 'Ropa',
        'producto1': 'Pantalones',
        'producto2': 'Chaqueta',
        'producto3': 'Camisa'
    }
    return render(request, 'productos.html', datos)