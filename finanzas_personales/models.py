from django.db import models
from datetime import datetime

int_habilitado = 1
fecha_creacion = datetime.now()
fecha_actualizacion = datetime.now()
str_codigo = "Código"
str_nombre = "Nombre"
str_descripcion = "Descripción"

# Nuevas variables globales fijas para finanzas
str_monto = "Monto"
str_fecha = "Fecha"


class TipoCuenta(models.Model):
    nombre = models.CharField(str_nombre, max_length=50, null=False)
    descripcion = models.CharField(str_descripcion, max_length=255, null=True)
    habilitado = models.BooleanField(int_habilitado, default=True, null=False)
    created_at = models.DateTimeField(fecha_creacion, auto_now_add=True)
    updated_at = models.DateTimeField(fecha_actualizacion, auto_now=True)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table_comment = "Tipos de cuentas financieras disponibles (Efectivo, Débito, Crédito)."


class Cuenta(models.Model):
    nombre = models.CharField(str_nombre, max_length=100, null=False)
    tipo_cuenta = models.ForeignKey(TipoCuenta, on_delete=models.CASCADE, null=False)
    balance_inicial = models.DecimalField("Balance Inicial", max_digits=12, decimal_places=2, default=0.00)
    habilitado = models.BooleanField(int_habilitado, default=True, null=False)
    created_at = models.DateTimeField(fecha_creacion, auto_now_add=True)
    updated_at = models.DateTimeField(fecha_actualizacion, auto_now=True)

    def __str__(self):
        return f"{self.nombre} (${self.balance_inicial})"

    class Meta:
        db_table_comment = "Cuentas financieras específicas pertenecientes al usuario."


class Categoria(models.Model):
    nombre = models.CharField(str_nombre, max_length=50, null=False)
    tipo = models.CharField("Tipo Categoría", max_length=10, choices=[('INGRESO', 'Ingreso'), ('EGRESO', 'Egreso')], null=False)
    descripcion = models.CharField(str_descripcion, max_length=255, null=True)
    habilitado = models.BooleanField(int_habilitado, default=True, null=False)
    created_at = models.DateTimeField(fecha_creacion, auto_now_add=True)
    updated_at = models.DateTimeField(fecha_actualizacion, auto_now=True)

    def __str__(self):
        return f"{self.nombre} ({self.tipo})"

    class Meta:
        db_table_comment = "Categorías globales para clasificar los movimientos de dinero."


class Transaccion(models.Model):
    cuenta = models.ForeignKey(Cuenta, on_delete=models.CASCADE, null=False)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, null=False)
    monto = models.DecimalField(str_monto, max_digits=12, decimal_places=2, null=False)
    fecha = models.DateField(str_fecha, null=False)
    descripcion = models.CharField(str_descripcion, max_length=255, null=True)
    habilitado = models.BooleanField(int_habilitado, default=True, null=False)
    created_at = models.DateTimeField(fecha_creacion, auto_now_add=True)
    updated_at = models.DateTimeField(fecha_actualizacion, auto_now=True)

    def __str__(self):
        return f"{self.categoria.nombre} - ${self.monto} ({self.fecha})"

    class Meta:
        db_table_comment = "Registro de ingresos y egresos de dinero vinculados a una cuenta y categoría."


class Presupuesto(models.Model):
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, null=False)
    monto_limite = models.DecimalField("Monto Límite", max_digits=12, decimal_places=2, null=False)
    fecha_inicio = models.DateField("Fecha Inicio", null=False)
    fecha_fin = models.DateField("Fecha Fin", null=False)
    habilitado = models.BooleanField(int_habilitado, default=True, null=False)
    created_at = models.DateTimeField(fecha_creacion, auto_now_add=True)
    updated_at = models.DateTimeField(fecha_actualizacion, auto_now=True)

    def __str__(self):
        return f"{self.categoria.nombre} - Límite: ${self.monto_limite}"

    class Meta:
        db_table_comment = "Límites de gastos mensuales asignados por categoría."
