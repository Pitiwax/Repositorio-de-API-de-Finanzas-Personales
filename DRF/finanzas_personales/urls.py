from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoriaViewSet, CuentaViewSet, TransaccionViewSet, bienvenida

# El router genera automáticamente las rutas de la API de forma organizada
router = DefaultRouter()
router.register(r'categorias', CategoriaViewSet)
router.register(r'cuentas', CuentaViewSet)
router.register(r'transacciones', TransaccionViewSet)

urlpatterns = [
    # Carga tu HTML de bienvenida exactamente en http://127.0.0
    path('', bienvenida, name='bienvenida'),
    
    # Agrupa tus endpoints de datos JSON bajo http://127.0.0api/
    path('api/', include(router.urls)),
]
