from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .models import Carpeta, Coleccion, Material, Producto
from .serializers import (
    CarpetaSerializer,
    ColeccionSerializer,
    MaterialSerializer,
    ProductoSerializer
)


class CarpetaViewSet(ModelViewSet):
    """
    ViewSet para operaciones CRUD de Carpetas.

    Provee endpoints para listar, crear, actualizar y eliminar carpetas.
    Requiere autenticación JWT.
    """
    queryset = Carpeta.objects.all()
    serializer_class = CarpetaSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        """
        Crea una nueva carpeta asociándola al usuario autenticado.

        Argumentos:
            serializer (CarpetaSerializer): Serializador con los datos validados

        Returns:
            None
        """
        serializer.save(creada_por=self.request.user)


class ColeccionViewSet(ModelViewSet):
    """
    ViewSet para operaciones CRUD de Colecciones.

    Provee endpoints para listar, crear, actualizar y eliminar colecciones.
    Requiere autenticación JWT.
    """
    queryset = Coleccion.objects.all()
    serializer_class = ColeccionSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        """
        Crea una nueva colección asociándola al usuario autenticado.

        Argumentos:
            serializer (ColeccionSerializer): Serializador con los datos validados

        Returns:
            None
        """
        serializer.save(creada_por=self.request.user)


class MaterialViewSet(ModelViewSet):
    """
    ViewSet para operaciones CRUD de Materiales.

    Provee endpoints para listar, crear, actualizar y eliminar materiales.
    Requiere autenticación JWT.
    """
    queryset = Material.objects.all()
    serializer_class = MaterialSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        """
        Crea un nuevo material asociándolo al usuario autenticado.

        Argumentos:
            serializer (MaterialSerializer): Serializador con los datos validados

        Returns:
            None
        """
        serializer.save(creada_por=self.request.user)


class ProductoViewSet(ModelViewSet):
    """
    ViewSet para operaciones CRUD de Productos.

    Provee endpoints para listar, crear, actualizar y eliminar productos.
    Requiere autenticación JWT.
    """
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        """
        Crea un nuevo producto asociándolo al usuario autenticado.

        Argumentos:
            serializer (ProductoSerializer): Serializador con los datos validados

        Returns:
            None
        """
        serializer.save(creada_por=self.request.user)