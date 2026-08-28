from rest_framework import serializers
from .models import Categoria, Cuenta, Transaccion

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'  # Traduce todos los campos de la tabla Categoria a JSON


class CuentaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cuenta
        fields = '__all__'  # Traduce todos los campos de la tabla Cuenta a JSON


class TransaccionSerializer(serializers.ModelSerializer):
    # Estos campos opcionales permiten ver el nombre de la categoría y cuenta en texto, no solo el ID numérico
    categoria_nombre = serializers.ReadOnlyField(source='categoria.nombre')
    cuenta_nombre = serializers.ReadOnlyField(source='cuenta.nombre')

    class Meta:
        model = Transaccion
        fields = [
            'id', 
            'monto', 
            'descripcion', 
            'fecha', 
            'tipo', 
            'categoria', 
            'categoria_nombre', 
            'cuenta', 
            'cuenta_nombre'
        ]
