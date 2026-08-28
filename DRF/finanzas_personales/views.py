from django.shortcuts import render
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend  # <-- ESTA ES LA IMPORTACIÓN OBLIGATORIA

from .models import Categoria, Cuenta, Transaccion
from .serializers import CategoriaSerializer, CuentaSerializer, TransaccionSerializer

# --- VISTA PARA LA PÁGINA DE BIENVENIDA HTML ---
def bienvenida(request):
    """
    Renderiza el archivo HTML de bienvenida en la raíz del sitio.
    """
    return render(request, 'finanzas_personales/bienvenida.html')


# --- VISTAS PARA LA API REST (JSON) ---
class CategoriaViewSet(viewsets.ModelViewSet):
    """
    Controla automáticamente las peticiones HTTP para Categorías:
    GET (listar), POST (crear), PUT (editar), DELETE (borrar).
    """
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class CuentaViewSet(viewsets.ModelViewSet):
    """
    Controla automáticamente las peticiones HTTP para las Cuentas de dinero.
    """
    queryset = Cuenta.objects.all()
    serializer_class = CuentaSerializer


class TransaccionViewSet(viewsets.ModelViewSet):
    """
    Controla automáticamente las peticiones HTTP para los Ingresos y Gastos.
    Permite filtrar los resultados por tipo de movimiento, cuenta o categoría.
    """
    queryset = Transaccion.objects.all()
    serializer_class = TransaccionSerializer
    
    # Motor de filtros activado correctamente con su importación
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['tipo', 'categoria', 'cuenta']
