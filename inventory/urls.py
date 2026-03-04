from rest_framework.routers import DefaultRouter
from .views import (
    CarpetaViewSet,
    ColeccionViewSet,
    MaterialViewSet,
    ProductoViewSet
)

router = DefaultRouter()
router.register(r'carpetas', CarpetaViewSet)
router.register(r'colecciones', ColeccionViewSet)
router.register(r'materiales', MaterialViewSet)
router.register(r'productos', ProductoViewSet)

urlpatterns = router.urls