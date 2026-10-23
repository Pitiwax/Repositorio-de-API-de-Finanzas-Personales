from django.shortcuts import render
from rest_framework import viewsets

from .models import TipoCuenta, Cuenta, Categoria, Transaccion, Presupuesto
from .serializer import (
    TipoCuentaSerializer,
    CuentaSerializer,
    CategoriaSerializer,
    TransaccionSerializer,
    PresupuestoSerializer
)

def bienvenida(request):
    return render(request, 'finanzas_personales/bienvenida.html')

class TipoCuentaViewSet(viewsets.ModelViewSet):
    queryset = TipoCuenta.objects.all()
    serializer_class = TipoCuentaSerializer

class CuentaViewSet(viewsets.ModelViewSet):
    queryset = Cuenta.objects.all()
    serializer_class = CuentaSerializer

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer

class TransaccionViewSet(viewsets.ModelViewSet):
    queryset = Transaccion.objects.all()
    serializer_class = TransaccionSerializer

class PresupuestoViewSet(viewsets.ModelViewSet):
    queryset = Presupuesto.objects.all()
    serializer_class = PresupuestoSerializer
