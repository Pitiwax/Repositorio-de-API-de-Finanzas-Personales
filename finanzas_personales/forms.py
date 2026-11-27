from django import forms
from . import models as mo

str_opcion = '-- Selecciona una opción --'

# --- TIPO CUENTA ---
class FormularioTipoCuenta(forms.ModelForm):
    class Meta:
        model = mo.TipoCuenta
        fields = ['nombre', 'descripcion']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'type': 'text',
                'class': 'form-control',
                'placeholder': 'Nombre Tipo de Cuenta...'
            }),
            'descripcion': forms.Textarea(attrs={
                'type': 'text',
                'class': 'form-control',
                'placeholder': 'Descripción del tipo de cuenta...',
                'rows': 4
            })
        }

class FormularioCambiarEstadoTipoCuenta(forms.ModelForm):
    class Meta:
        model = mo.TipoCuenta
        fields = ['habilitado']


# --- CUENTA ---
class FormularioCuenta(forms.ModelForm):
    class Meta:
        model = mo.Cuenta
        fields = ['nombre', 'tipo_cuenta', 'balance_inicial']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'type': 'text',
                'class': 'form-control',
                'placeholder': 'Nombre de la Cuenta...'
            }),
            'tipo_cuenta': forms.Select(attrs={
                'class': 'form-select'
            }),
            'balance_inicial': forms.NumberInput(attrs={
                'type': 'number',
                'class': 'form-control',
                'step': '0.01',
                'placeholder': '0.00'
            })
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['tipo_cuenta'].empty_label = str_opcion

class FormularioCambiarEstadoCuenta(forms.ModelForm):
    class Meta:
        model = mo.Cuenta
        fields = ['habilitado']


# --- CATEGORIA ---
class FormularioCategoria(forms.ModelForm):
    class Meta:
        model = mo.Categoria
        fields = ['nombre', 'tipo', 'descripcion']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'type': 'text',
                'class': 'form-control',
                'placeholder': 'Nombre de la Categoría...'
            }),
            'tipo': forms.Select(attrs={
                'class': 'form-select'
            }),
            'descripcion': forms.Textarea(attrs={
                'type': 'text',
                'class': 'form-control',
                'placeholder': 'Descripción de la categoría...',
                'rows': 4
            })
        }

class FormularioCambiarEstadoCategoria(forms.ModelForm):
    class Meta:
        model = mo.Categoria
        fields = ['habilitado']


# --- TRANSACCION ---
class FormularioTransaccion(forms.ModelForm):
    class Meta:
        model = mo.Transaccion
        fields = ['cuenta', 'categoria', 'monto', 'fecha', 'descripcion']
        widgets = {
            'cuenta': forms.Select(attrs={
                'class': 'form-select'
            }),
            'categoria': forms.Select(attrs={
                'class': 'form-select'
            }),
            'monto': forms.NumberInput(attrs={
                'type': 'number',
                'class': 'form-control',
                'step': '0.01',
                'placeholder': '0.00'
            }),
            'fecha': forms.DateInput(
                format="%Y-%m-%d",
                attrs={
                    'type': 'date',
                    'class': 'form-control'
                }
            ),
            'descripcion': forms.Textarea(attrs={
                'type': 'text',
                'class': 'form-control',
                'placeholder': 'Detalle de la transacción...',
                'rows': 4
            })
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['cuenta'].empty_label = str_opcion
        self.fields['categoria'].empty_label = str_opcion

class FormularioCambiarEstadoTransaccion(forms.ModelForm):
    class Meta:
        model = mo.Transaccion
        fields = ['habilitado']


# --- PRESUPUESTO ---
class FormularioPresupuesto(forms.ModelForm):
    class Meta:
        model = mo.Presupuesto
        fields = ['categoria', 'monto_limite', 'fecha_inicio', 'fecha_fin']
        widgets = {
            'categoria': forms.Select(attrs={
                'class': 'form-select'
            }),
            'monto_limite': forms.NumberInput(attrs={
                'type': 'number',
                'class': 'form-control',
                'step': '0.01',
                'placeholder': '0.00'
            }),
            'fecha_inicio': forms.DateInput(
                format="%Y-%m-%d",
                attrs={
                    'type': 'date',
                    'class': 'form-control'
                }
            ),
            'fecha_fin': forms.DateInput(
                format="%Y-%m-%d",
                attrs={
                    'type': 'date',
                    'class': 'form-control'
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['categoria'].empty_label = str_opcion

class FormularioCambiarEstadoPresupuesto(forms.ModelForm):
    class Meta:
        model = mo.Presupuesto
        fields = ['habilitado']
