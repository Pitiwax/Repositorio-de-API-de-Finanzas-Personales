from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Transaccion

@receiver(post_save, sender=Transaccion)
def actualizar_saldo_al_crear(sender, instance, created, **kwargs):
    """
    Se ejecuta automáticamente CUANDO SE CREA o edita una transacción.
    Suma o resta el dinero directamente de la cuenta afectada.
    """
    if created:
        cuenta = instance.cuenta
        if instance.tipo == 'INGRESO':
            cuenta.saldo_actual += instance.monto
        elif instance.tipo == 'GASTO':
            cuenta.saldo_actual -= instance.monto
        cuenta.save()

@receiver(post_delete, sender=Transaccion)
def actualizar_saldo_al_eliminar(sender, instance, **kwargs):
    """
    Se ejecuta automáticamente CUANDO SE ELIMINA una transacción.
    Revierte el impacto que tenía en el saldo de la cuenta.
    """
    cuenta = instance.cuenta
    if instance.tipo == 'INGRESO':
        cuenta.saldo_actual -= instance.monto
    elif instance.tipo == 'GASTO':
        cuenta.saldo_actual += instance.monto
    cuenta.save()
