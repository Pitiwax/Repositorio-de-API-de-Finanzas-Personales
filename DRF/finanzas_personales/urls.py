from django.urls import path
from . import views

urlpatterns = [
    # El sitio vacío '' significa que será la página de inicio
    path('', views.pagina_bienvenida, name='bienvenida'),
]
