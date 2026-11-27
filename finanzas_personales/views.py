from django.shortcuts import render, redirect
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from django.urls import reverse_lazy
from rest_framework import viewsets

from . import models as mod
from . import serializer as ser
from . import forms as fo

def bienvenida(request):
    return render(request, 'finanzas_personales/bienvenida.html')

# --- API REST VIEWSETS (EVALUACIÓN 2 ACUMULATIVA) ---
class TipoCuentaViewSet(viewsets.ModelViewSet):
    queryset = mod.TipoCuenta.objects.all()
    serializer_class = ser.TipoCuentaSerializer

class CuentaViewSet(viewsets.ModelViewSet):
    queryset = mod.Cuenta.objects.all()
    serializer_class = ser.CuentaSerializer

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = mod.Categoria.objects.all()
    serializer_class = ser.CategoriaSerializer

class TransaccionViewSet(viewsets.ModelViewSet):
    queryset = mod.Transaccion.objects.all()
    serializer_class = ser.TransaccionSerializer

class PresupuestoViewSet(viewsets.ModelViewSet):
    queryset = mod.Presupuesto.objects.all()
    serializer_class = ser.PresupuestoSerializer


# --- CRUD CBV: TIPO CUENTA ---
class ListadoTiposCuenta(ListView):
    model = mod.TipoCuenta
    template_name = 'finanzas_personales/tipos_cuenta/lista_tipos_cuenta.html'

class CrearTipoCuenta(CreateView):
    form_class = fo.FormularioTipoCuenta
    model = mod.TipoCuenta
    success_url = reverse_lazy('listado_tipos_cuenta')
    template_name = 'finanzas_personales/tipos_cuenta/formulario_tipo_cuenta.html'

class ActualizarTipoCuenta(UpdateView):
    form_class = fo.FormularioTipoCuenta
    model = mod.TipoCuenta
    success_url = reverse_lazy('listado_tipos_cuenta')
    template_name = 'finanzas_personales/tipos_cuenta/formulario_tipo_cuenta.html'

class DetalleTipoCuenta(DetailView):
    model = mod.TipoCuenta
    template_name = 'finanzas_personales/tipos_cuenta/detalle_tipo_cuenta.html'

class EliminarTipoCuenta(DeleteView):
    model = mod.TipoCuenta
    success_url = reverse_lazy('listado_tipos_cuenta')
    template_name = 'finanzas_personales/tipos_cuenta/eliminar_tipo_cuenta.html'

class CambiarEstadoTipoCuenta(UpdateView):
    form_class = fo.FormularioCambiarEstadoTipoCuenta
    model = mod.TipoCuenta
    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.request.META.get('HTTP_REFERER', '/'))
    def form_invalid(self, form):
        return redirect(self.request.META.get('HTTP_REFERER', '/'))


# --- CRUD CBV: CUENTA ---
class ListadoCuentas(ListView):
    model = mod.Cuenta
    template_name = 'finanzas_personales/cuentas/lista_cuentas.html'

class CrearCuenta(CreateView):
    form_class = fo.FormularioCuenta
    model = mod.Cuenta
    success_url = reverse_lazy('listado_cuentas')
    template_name = 'finanzas_personales/cuentas/formulario_cuenta.html'

class ActualizarCuenta(UpdateView):
    form_class = fo.FormularioCuenta
    model = mod.Cuenta
    success_url = reverse_lazy('listado_cuentas')
    template_name = 'finanzas_personales/cuentas/formulario_cuenta.html'

class DetalleCuenta(DetailView):
    model = mod.Cuenta
    template_name = 'finanzas_personales/cuentas/detalle_cuenta.html'

class EliminarCuenta(DeleteView):
    model = mod.Cuenta
    success_url = reverse_lazy('listado_cuentas')
    template_name = 'finanzas_personales/cuentas/eliminar_cuenta.html'

class CambiarEstadoCuenta(UpdateView):
    form_class = fo.FormularioCambiarEstadoCuenta
    model = mod.Cuenta
    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.request.META.get('HTTP_REFERER', '/'))
    def form_invalid(self, form):
        return redirect(self.request.META.get('HTTP_REFERER', '/'))


# --- CRUD CBV: CATEGORIA ---
class ListadoCategorias(ListView):
    model = mod.Categoria
    template_name = 'finanzas_personales/categorias/lista_categorias.html'

class CrearCategoria(CreateView):
    form_class = fo.FormularioCategoria
    model = mod.Categoria
    success_url = reverse_lazy('listado_categorias')
    template_name = 'finanzas_personales/categorias/formulario_categoria.html'

class ActualizarCategoria(UpdateView):
    form_class = fo.FormularioCategoria
    model = mod.Categoria
    success_url = reverse_lazy('listado_categorias')
    template_name = 'finanzas_personales/categorias/formulario_categoria.html'

class DetalleCategoria(DetailView):
    model = mod.Categoria
    template_name = 'finanzas_personales/categorias/detalle_categoria.html'

class EliminarCategoria(DeleteView):
    model = mod.Categoria
    success_url = reverse_lazy('listado_categorias')
    template_name = 'finanzas_personales/categorias/eliminar_categoria.html'

class CambiarEstadoCategoria(UpdateView):
    form_class = fo.FormularioCambiarEstadoCategoria
    model = mod.Categoria
    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.request.META.get('HTTP_REFERER', '/'))
    def form_invalid(self, form):
        return redirect(self.request.META.get('HTTP_REFERER', '/'))


# --- CRUD CBV: TRANSACCION ---
class ListadoTransacciones(ListView):
    model = mod.Transaccion
    template_name = 'finanzas_personales/transacciones/lista_transacciones.html'

class CrearTransaccion(CreateView):
    form_class = fo.FormularioTransaccion
    model = mod.Transaccion
    success_url = reverse_lazy('listado_transacciones')
    template_name = 'finanzas_personales/transacciones/formulario_transaccion.html'

class ActualizarTransaccion(UpdateView):
    form_class = fo.FormularioTransaccion
    model = mod.Transaccion
    success_url = reverse_lazy('listado_transacciones')
    template_name = 'finanzas_personales/transacciones/formulario_transaccion.html'

class DetalleTransaccion(DetailView):
    model = mod.Transaccion
    template_name = 'finanzas_personales/transacciones/detalle_transaccion.html'

class EliminarTransaccion(DeleteView):
    model = mod.Transaccion
    success_url = reverse_lazy('listado_transacciones')
    template_name = 'finanzas_personales/transacciones/eliminar_transaccion.html'

class CambiarEstadoTransaccion(UpdateView):
    form_class = fo.FormularioCambiarEstadoTransaccion
    model = mod.Transaccion
    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.request.META.get('HTTP_REFERER', '/'))
    def form_invalid(self, form):
        return redirect(self.request.META.get('HTTP_REFERER', '/'))


# --- CRUD CBV: PRESUPUESTO ---
class ListadoPresupuestos(ListView):
    model = mod.Presupuesto
    template_name = 'finanzas_personales/presupuestos/lista_presupuestos.html'

class CrearPresupuesto(CreateView):
    form_class = fo.FormularioPresupuesto
    model = mod.Presupuesto
    success_url = reverse_lazy('listado_presupuestos')
    template_name = 'finanzas_personales/presupuestos/formulario_presupuesto.html'

class ActualizarPresupuesto(UpdateView):
    form_class = fo.FormularioPresupuesto
    model = mod.Presupuesto
    success_url = reverse_lazy('listado_presupuestos')
    template_name = 'finanzas_personales/presupuestos/formulario_presupuesto.html'

class DetallePresupuesto(DetailView):
    model = mod.Presupuesto
    template_name = 'finanzas_personales/presupuestos/detalle_presupuesto.html'

class EliminarPresupuesto(DeleteView):
    model = mod.Presupuesto
    success_url = reverse_lazy('listado_presupuestos')
    template_name = 'finanzas_personales/presupuestos/eliminar_presupuesto.html'

class CambiarEstadoPresupuesto(UpdateView):
    form_class = fo.FormularioCambiarEstadoPresupuesto
    model = mod.Presupuesto
    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.request.META.get('HTTP_REFERER', '/'))
    def form_invalid(self, form):
        return redirect(self.request.META.get('HTTP_REFERER', '/'))
