from django.urls import path, include
from rest_framework import routers
from finanzas_personales import views

enrutador = routers.DefaultRouter()

enrutador.register(r'tipos-cuenta', views.TipoCuentaViewSet)
enrutador.register(r'cuentas', views.CuentaViewSet)
enrutador.register(r'categorias', views.CategoriaViewSet)
enrutador.register(r'transacciones', views.TransaccionViewSet)
enrutador.register(r'presupuestos', views.PresupuestoViewSet)

urlpatterns = [
    path('', include(enrutador.urls))
]
