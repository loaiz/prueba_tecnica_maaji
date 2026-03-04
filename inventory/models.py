from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import m2m_changed
from django.dispatch import receiver
import random
import string

# =========================
# CARPETA
# =========================
class Carpeta(models.Model):
    nombre = models.CharField(max_length=250)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    estado = models.BooleanField(default=True)
    creada_por = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        """
        Retorna la representación en string de la carpeta.

        Returns:
            str: Nombre de la carpeta
        """
        return self.nombre

    class Meta:
        verbose_name = "Carpeta"
        verbose_name_plural = "Carpetas"

# =========================
# COLECCIÓN
# =========================
class Coleccion(models.Model):
    ESTADO_CHOICES = [
        ('ACTIVA', 'Activa'),
        ('INACTIVA', 'Inactiva'),
    ]

    nombre = models.CharField(max_length=250)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=10, choices=ESTADO_CHOICES, default='ACTIVA')
    carpeta = models.ForeignKey(Carpeta, on_delete=models.CASCADE, related_name='colecciones')
    creada_por = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        """
        Retorna la representación en string de la colección.

        Returns:
            str: Nombre de la colección y su carpeta contenedora
        """
        return f"{self.nombre} - {self.carpeta.nombre}"

    class Meta:
        verbose_name = "Colección"
        verbose_name_plural = "Colecciones"

# =========================
# MATERIAL
# =========================
class Material(models.Model):
    TIPO_CHOICES = [
        ('Insumos', 'Insumos'),
        ('Consumibles', 'Consumibles'),
        ('Telas', 'Telas'),
        ('Hilos', 'Hilos'),
        ('Marquillas', 'Marquillas'),
    ]

    UNIDAD_CHOICES = [
        ('UND', 'Unidades'),
        ('m', 'Metros'),
        ('kg', 'Kilogramos'),
    ]

    codigo_material = models.CharField(max_length=20, unique=True, editable=False)
    nombre = models.CharField(max_length=100)
    descripcion = models.CharField(max_length=250)
    valor_material = models.FloatField(default=0.0)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_modificacion = models.DateTimeField(auto_now=True)
    disponible = models.BooleanField(default=True)
    cantidad = models.IntegerField(default=0)
    creada_por = models.ForeignKey(User, on_delete=models.CASCADE)
    tipo_material = models.CharField(max_length=20, choices=TIPO_CHOICES)
    unidad_medida = models.CharField(max_length=5, choices=UNIDAD_CHOICES)

    def save(self, *args, **kwargs):
        """
        Guarda el material en la base de datos con lógica personalizada.

        Genera automáticamente el código MT, valores aleatorios iniciales,
        actualiza la disponibilidad según la cantidad, y dispara tarea asíncrona
        de recálculo de costos si el precio del material cambia.

        Argumentos:
            *args: Argumentos posicionales para el método save de Django
            **kwargs: Argumentos con nombre para el método save de Django

        Returns:
            None
        """
        # Generar código y valores aleatorios si es nuevo
        if not self.codigo_material:
            self.codigo_material = self._generar_codigo()
            self.valor_material = round(random.uniform(500, 5000), 2)
            self.cantidad = random.randint(0, 100)

        # Actualizar disponibilidad
        self.disponible = self.cantidad > 0

        # Detectar cambio de valor
        precio_cambio = False
        if self.pk:
            material_anterior = Material.objects.get(pk=self.pk)
            if material_anterior.valor_material != self.valor_material:
                precio_cambio = True

        super().save(*args, **kwargs)

        # Disparar tarea asíncrona si cambió el precio
        if precio_cambio:
            from .tasks import recalcular_costos_productos
            recalcular_costos_productos.delay(self.id)

    def _generar_codigo(self):
        """
        Genera un código único para el material.

        Genera códigos de formato MT + 18 caracteres alfanuméricos aleatorios
        y verifica su unicidad en la base de datos.

        Returns:
            str: Código único de material (20 caracteres, ej: MTABC123XYZ456...)
        """
        while True:
            codigo = 'MT' + ''.join(random.choices(string.ascii_uppercase + string.digits, k=18))
            if not Material.objects.filter(codigo_material=codigo).exists():
                return codigo

    def __str__(self):
        """
        Retorna la representación en string del material.

        Returns:
            str: Código del material y su nombre
        """
        return f"{self.codigo_material} - {self.nombre}"

    class Meta:
        verbose_name = "Material"
        verbose_name_plural = "Materiales"

# =========================
# PRODUCTO
# =========================
class Producto(models.Model):
    ESTADO_CHOICES = [
        ('ACTIVOS', 'Activos'),
        ('INACTIVOS', 'Inactivos'),
        ('DISEÑO', 'Diseño'),
    ]

    TIPO_CHOICES = [
        ('Pantalonetas', 'Pantalonetas'),
        ('Camisas', 'Camisas'),
        ('Sombreros', 'Sombreros'),
        ('Zapatos', 'Zapatos'),
    ]

    codigo_producto = models.CharField(max_length=20, unique=True, editable=False)
    costo_produccion = models.FloatField(default=0.0)
    nombre = models.CharField(max_length=100)
    descripcion = models.CharField(max_length=250)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_modificacion = models.DateTimeField(auto_now=True)
    estado = models.CharField(max_length=10, choices=ESTADO_CHOICES, default='DISEÑO')
    coleccion = models.ForeignKey(Coleccion, on_delete=models.CASCADE, related_name='productos')
    materiales = models.ManyToManyField(Material, related_name='productos')
    stock = models.IntegerField(default=0)
    creada_por = models.ForeignKey(User, on_delete=models.CASCADE)
    tipo_producto = models.CharField(max_length=20, choices=TIPO_CHOICES)

    def save(self, *args, **kwargs):
        """
        Guarda el producto en la base de datos con lógica personalizada.

        Genera automáticamente el código PT y stock aleatorio inicial
        para productos nuevos.

        Argumentos:
            *args: Argumentos posicionales para el método save de Django
            **kwargs: Argumentos con nombre para el método save de Django

        Returns:
            None
        """
        if not self.codigo_producto:
            self.codigo_producto = self._generar_codigo()
            self.stock = random.randint(1, 100)
        super().save(*args, **kwargs)

    def _generar_codigo(self):
        """
        Genera un código único para el producto.

        Genera códigos de formato PT + 18 caracteres alfanuméricos aleatorios
        y verifica su unicidad en la base de datos.

        Returns:
            str: Código único de producto (20 caracteres, ej: PTABC123XYZ456...)
        """
        while True:
            codigo = 'PT' + ''.join(random.choices(string.ascii_uppercase + string.digits, k=18))
            if not Producto.objects.filter(codigo_producto=codigo).exists():
                return codigo

    def calcular_costo(self):
        """
        Calcula el costo de producción del producto.

        Suma los valores de todos los materiales asociados al producto
        y actualiza el campo costo_produccion de forma persistente en la BD.

        Returns:
            float: Costo total de producción del producto
        """
        costo = sum(material.valor_material for material in self.materiales.all())
        self.costo_produccion = costo
        self.save(update_fields=['costo_produccion', 'fecha_modificacion'])
        return costo

    def __str__(self):
        """
        Retorna la representación en string del producto.

        Returns:
            str: Código del producto y su nombre
        """
        return f"{self.codigo_producto} - {self.nombre}"

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"

# =========================
# SIGNAL: Recalcular costo al cambiar materiales de un producto
# =========================
@receiver(m2m_changed, sender=Producto.materiales.through)
def actualizar_costo_producto(sender, instance, action, **kwargs):
    """
    Signal que recalcula el costo del producto cuando cambian sus materiales.

    Se ejecuta automáticamente después de agregar, remover o limpiar
    materiales de un producto.

    Argumentos:
        sender: Clase del modelo intermedio de la relación many-to-many
        instance (Producto): Instancia del producto afectado
        action (str): Tipo de acción ejecutada (post_add, post_remove, post_clear)
        **kwargs: Argumentos adicionales del signal

    Returns:
        None
    """
    if action in ['post_add', 'post_remove', 'post_clear']:
        instance.calcular_costo()