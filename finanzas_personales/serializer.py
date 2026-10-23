from rest_framework import serializers
from .models import TipoCuenta, Cuenta, Categoria, Transaccion, Presupuesto

class TipoCuentaSerializer(serializers.ModelSerializer):
    class Meta:
        model = TipoCuenta
        fields = ('id', 'nombre', 'descripcion', 'habilitado')

class CuentaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cuenta
        fields = ('id', 'nombre', 'tipo_cuenta', 'balance_inicial', 'habilitado')

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ('id', 'nombre', 'tipo', 'descripcion', 'habilitado')

class TransaccionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaccion
        fields = ('id', 'cuenta', 'categoria', 'monto', 'fecha', 'descripcion', 'habilitado')

class PresupuestoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Presupuesto
        fields = ('id', 'categoria', 'monto_limite', 'fecha_inicio', 'fecha_fin', 'habilitado')
