from django.urls import path, include
from rest_framework import routers
from finanzas_personales import views

enrutador = routers.DefaultRouter()

enrutador.register(r'api/tipos_cuenta', views.TipoCuentaViewSet)
enrutador.register(r'api/cuentas', views.CuentaViewSet)
enrutador.register(r'api/categorias', views.CategoriaViewSet)
enrutador.register(r'api/transacciones', views.TransaccionViewSet)
enrutador.register(r'api/presupuestos', views.PresupuestoViewSet)

urlpatterns = [
    path('', include(enrutador.urls)),

    # Rutas TipoCuenta
    path('tipos_cuenta/listado', views.ListadoTiposCuenta.as_view(), name='listado_tipos_cuenta'),
    path('tipos_cuenta/crear', views.CrearTipoCuenta.as_view(), name='crear_tipo_cuenta'),
    path('tipos_cuenta/<int:pk>/editar', views.ActualizarTipoCuenta.as_view(), name='editar_tipo_cuenta'),
    path('tipos_cuenta/<int:pk>/detalle', views.DetalleTipoCuenta.as_view(), name='detalle_tipo_cuenta'),
    path('tipos_cuenta/<int:pk>/eliminar', views.EliminarTipoCuenta.as_view(), name='eliminar_tipo_cuenta'),
    path('tipos_cuenta/<int:pk>/deshabilitar', views.CambiarEstadoTipoCuenta.as_view(), name='deshabilitar_tipo_cuenta'),

    # Rutas Cuenta
    path('cuentas/listado', views.ListadoCuentas.as_view(), name='listado_cuentas'),
    path('cuentas/crear', views.CrearCuenta.as_view(), name='crear_cuenta'),
    path('cuentas/<int:pk>/editar', views.ActualizarCuenta.as_view(), name='editar_cuenta'),
    path('cuentas/<int:pk>/detalle', views.DetalleCuenta.as_view(), name='detalle_cuenta'),
    path('cuentas/<int:pk>/eliminar', views.EliminarCuenta.as_view(), name='eliminar_cuenta'),
    path('cuentas/<int:pk>/deshabilitar', views.CambiarEstadoCuenta.as_view(), name='deshabilitar_cuenta'),

    # Rutas Categoria
    path('categorias/listado', views.ListadoCategorias.as_view(), name='listado_categorias'),
    path('categorias/crear', views.CrearCategoria.as_view(), name='crear_categoria'),
    path('categorias/<int:pk>/editar', views.ActualizarCategoria.as_view(), name='editar_categoria'),
    path('categorias/<int:pk>/detalle', views.DetalleCategoria.as_view(), name='detalle_categoria'),
    path('categorias/<int:pk>/eliminar', views.EliminarCategoria.as_view(), name='eliminar_categoria'),
    path('categorias/<int:pk>/deshabilitar', views.CambiarEstadoCategoria.as_view(), name='deshabilitar_categoria'),

    # Rutas Transaccion
    path('transacciones/listado', views.ListadoTransacciones.as_view(), name='listado_transacciones'),
    path('transacciones/crear', views.CrearTransaccion.as_view(), name='crear_transaccion'),
    path('transacciones/<int:pk>/editar', views.ActualizarTransaccion.as_view(), name='editar_transaccion'),
    path('transacciones/<int:pk>/detalle', views.DetalleTransaccion.as_view(), name='detalle_transaccion'),
    path('transacciones/<int:pk>/eliminar', views.EliminarTransaccion.as_view(), name='eliminar_transaccion'),
    path('transacciones/<int:pk>/deshabilitar', views.CambiarEstadoTransaccion.as_view(), name='deshabilitar_transaccion'),

    # Rutas Presupuesto
    path('presupuestos/listado', views.ListadoPresupuestos.as_view(), name='listado_presupuestos'),
    path('presupuestos/crear', views.CrearPresupuesto.as_view(), name='crear_presupuesto'),
    path('presupuestos/<int:pk>/editar', views.ActualizarPresupuesto.as_view(), name='editar_presupuesto'),
    path('presupuestos/<int:pk>/detalle', views.DetallePresupuesto.as_view(), name='detalle_presupuesto'),
    path('presupuestos/<int:pk>/eliminar', views.EliminarPresupuesto.as_view(), name='eliminar_presupuesto'),
    path('presupuestos/<int:pk>/deshabilitar', views.CambiarEstadoPresupuesto.as_view(), name='deshabilitar_presupuesto'),
]
