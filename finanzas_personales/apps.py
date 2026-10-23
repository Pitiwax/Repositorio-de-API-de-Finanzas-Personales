from django.apps import AppConfig

class FinanzasPersonalesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'finanzas_personales'

    def ready(self):
        # Importamos las señales exactamente aquí para que comiencen a escuchar
        import finanzas_personales.signals
