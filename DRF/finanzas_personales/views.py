from django.shortcuts import render

def pagina_bienvenida(request):
    # Buscamos el template que creamos en el paso anterior
    return render(request, 'finanzas_personales/bienvenida.html')
