from django.contrib import admin
from .models import TipoCuenta, Cuenta, Categoria, Transaccion, Presupuesto

@admin.register(TipoCuenta)
class TipoCuentaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'descripcion', 'habilitado')

@admin.register(Cuenta)
class CuentaAdmin(admin.ModelAdmin):
    # Quitamos 'saldo_actual' porque no está en el modelo
    list_display = ('id', 'nombre', 'tipo_cuenta', 'balance_inicial', 'habilitado')
    list_filter = ('tipo_cuenta', 'habilitado')

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'tipo', 'descripcion', 'habilitado')
    list_filter = ('tipo', 'habilitado')

@admin.register(Transaccion)
class TransaccionAdmin(admin.ModelAdmin):
    # Cambiamos 'tipo' por 'categoria' para que muestre la relación correcta
    list_display = ('id', 'cuenta', 'categoria', 'monto', 'fecha', 'habilitado')
    list_filter = ('cuenta', 'categoria', 'habilitado')

@admin.register(Presupuesto)
class PresupuestoAdmin(admin.ModelAdmin):
    list_display = ('id', 'categoria', 'monto_limite', 'fecha_inicio', 'fecha_fin', 'habilitado')
    list_filter = ('categoria', 'habilitado')
