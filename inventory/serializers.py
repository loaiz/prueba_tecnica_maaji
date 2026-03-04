from rest_framework import serializers
from .models import Carpeta, Coleccion, Material, Producto


# =========================
# CARPETA
# =========================

class CarpetaSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo Carpeta.
    """
    class Meta:
        model = Carpeta
        fields = '__all__'
        read_only_fields = (
            'fecha_creacion',
            'creada_por',
        )

    def validate_nombre(self, value):
        """
        Valida que el nombre de la carpeta no esté vacío y tenga longitud válida.

        Argumentos:
            value (str): Nombre de la carpeta

        Returns:
            str: Nombre validado

        Raises:
            ValidationError: Si el nombre está vacío o excede 250 caracteres
        """
        if not value or not value.strip():
            raise serializers.ValidationError("El nombre de la carpeta no puede estar vacío.")
        if len(value) > 250:
            raise serializers.ValidationError("El nombre no debe exceder 250 caracteres.")
        return value.strip()


# =========================
# COLECCION
# =========================

class ColeccionSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo Colección.
    """
    class Meta:
        model = Coleccion
        fields = '__all__'
        read_only_fields = (
            'fecha_creacion',
            'creada_por',
        )

    def validate_nombre(self, value):
        """
        Valida que el nombre de la colección no esté vacío y tenga longitud válida.

        Argumentos:
            value (str): Nombre de la colección

        Returns:
            str: Nombre validado

        Raises:
            ValidationError: Si el nombre está vacío o excede 250 caracteres
        """
        if not value or not value.strip():
            raise serializers.ValidationError("El nombre de la colección no puede estar vacío.")
        if len(value) > 250:
            raise serializers.ValidationError("El nombre no debe exceder 250 caracteres.")
        return value.strip()

    def validate(self, data):
        """
        Valida que la carpeta asociada esté activa.

        Argumentos:
            data (dict): Datos de la colección

        Returns:
            dict: Datos validados

        Raises:
            ValidationError: Si la carpeta está inactiva
        """
        carpeta = data.get('carpeta')
        if carpeta and not carpeta.estado:
            raise serializers.ValidationError({
                'carpeta': 'No se puede crear una colección en una carpeta inactiva.'
            })
        return data


# =========================
# MATERIAL
# =========================

class MaterialSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo Material.
    """
    class Meta:
        model = Material
        fields = '__all__'
        read_only_fields = (
            'codigo_material',
            'fecha_creacion',
            'fecha_modificacion',
            'disponible',
            'creada_por',
        )

    def validate_nombre(self, value):
        """
        Valida el nombre del material.

        Argumentos:
            value (str): Nombre del material

        Returns:
            str: Nombre validado

        Raises:
            ValidationError: Si el nombre está vacío o excede 100 caracteres
        """
        if not value or not value.strip():
            raise serializers.ValidationError("El nombre del material no puede estar vacío.")
        if len(value) > 100:
            raise serializers.ValidationError("El nombre no debe exceder 100 caracteres.")
        return value.strip()

    def validate_descripcion(self, value):
        """
        Valida la descripción del material.

        Argumentos:
            value (str): Descripción del material

        Returns:
            str: Descripción validada

        Raises:
            ValidationError: Si la descripción excede 250 caracteres
        """
        if value and len(value) > 250:
            raise serializers.ValidationError("La descripción no debe exceder 250 caracteres.")
        return value.strip() if value else value

    def validate_cantidad(self, value):
        """
        Valida que la cantidad sea no negativa.

        Argumentos:
            value (int): Cantidad del material

        Returns:
            int: Cantidad validada

        Raises:
            ValidationError: Si la cantidad es negativa
        """
        if value < 0:
            raise serializers.ValidationError("La cantidad no puede ser negativa.")
        return value


# =========================
# PRODUCTO
# =========================

class ProductoSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo Producto.
    """
    class Meta:
        model = Producto
        fields = '__all__'
        read_only_fields = (
            'codigo_producto',
            'costo_produccion',
            'fecha_creacion',
            'fecha_modificacion',
            'creada_por',
        )

    def validate_nombre(self, value):
        """
        Valida el nombre del producto.

        Argumentos:
            value (str): Nombre del producto

        Returns:
            str: Nombre validado

        Raises:
            ValidationError: Si el nombre está vacío o excede 100 caracteres
        """
        if not value or not value.strip():
            raise serializers.ValidationError("El nombre del producto no puede estar vacío.")
        if len(value) > 100:
            raise serializers.ValidationError("El nombre no debe exceder 100 caracteres.")
        return value.strip()

    def validate_descripcion(self, value):
        """
        Valida la descripción del producto.

        Argumentos:
            value (str): Descripción del producto

        Returns:
            str: Descripción validada

        Raises:
            ValidationError: Si la descripción excede 250 caracteres
        """
        if value and len(value) > 250:
            raise serializers.ValidationError("La descripción no debe exceder 250 caracteres.")
        return value.strip() if value else value

    def validate_stock(self, value):
        """
        Valida que el stock sea no negativo.

        Argumentos:
            value (int): Stock del producto

        Returns:
            int: Stock validado

        Raises:
            ValidationError: Si el stock es negativo
        """
        if value < 0:
            raise serializers.ValidationError("El stock no puede ser negativo.")
        return value