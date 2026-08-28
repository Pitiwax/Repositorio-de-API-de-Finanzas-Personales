from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls), 
    path('', include('finanzas_personales.urls')), # Enlaza todas las rutas de la app
]

# Manejadores globales para los errores visuales personalizados
handler404 = 'django.views.defaults.page_not_found'
handler500 = 'django.views.defaults.server_error'
