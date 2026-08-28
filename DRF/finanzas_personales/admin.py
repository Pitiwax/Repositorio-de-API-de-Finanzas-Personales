from django.contrib import admin
from .models import Categoria, Cuenta, Transaccion

# Registramos los modelos para que aparezcan visualmente en el admin del backend
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'descripcion')
    search_fields = ('nombre',)

@admin.register(Cuenta)
class CuentaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'saldo_actual')
    search_fields = ('nombre',)

@admin.register(Transaccion)
class TransaccionAdmin(admin.ModelAdmin):
    list_display = ('id', 'tipo', 'descripcion', 'monto', 'fecha', 'cuenta', 'categoria')
    list_filter = ('tipo', 'categoria', 'cuenta', 'fecha')
    search_fields = ('descripcion',)
