from django.contrib import admin
from .models import Carpeta, Coleccion, Material, Producto


@admin.register(Carpeta)
class CarpetaAdmin(admin.ModelAdmin):
    """
    Configuración del admin para el modelo Carpeta.
    """
    list_display = ('nombre', 'estado', 'creada_por', 'fecha_creacion')
    list_filter = ('estado', 'fecha_creacion')
    search_fields = ('nombre', 'creada_por__username')
    readonly_fields = ('fecha_creacion',)
    ordering = ('-fecha_creacion',)


@admin.register(Coleccion)
class ColeccionAdmin(admin.ModelAdmin):
    """
    Configuración del admin para el modelo Colección.
    """
    list_display = ('nombre', 'carpeta', 'estado', 'creada_por', 'fecha_creacion')
    list_filter = ('estado', 'carpeta', 'fecha_creacion')
    search_fields = ('nombre', 'carpeta__nombre', 'creada_por__username')
    readonly_fields = ('fecha_creacion',)
    ordering = ('-fecha_creacion',)


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    """
    Configuración del admin para el modelo Material.
    """
    list_display = ('codigo_material', 'nombre', 'tipo_material', 'valor_material',
                    'cantidad', 'disponible', 'unidad_medida', 'creada_por')
    list_filter = ('disponible', 'tipo_material', 'unidad_medida', 'fecha_creacion')
    search_fields = ('codigo_material', 'nombre', 'descripcion', 'creada_por__username')
    readonly_fields = ('codigo_material', 'disponible', 'fecha_creacion', 'fecha_modificacion')
    ordering = ('-fecha_creacion',)

    fieldsets = (
        ('Información Básica', {
            'fields': ('codigo_material', 'nombre', 'descripcion')
        }),
        ('Detalles del Material', {
            'fields': ('tipo_material', 'unidad_medida', 'valor_material', 'cantidad', 'disponible')
        }),
        ('Metadatos', {
            'fields': ('creada_por', 'fecha_creacion', 'fecha_modificacion')
        }),
    )


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    """
    Configuración del admin para el modelo Producto.
    """
    list_display = ('codigo_producto', 'nombre', 'tipo_producto', 'costo_produccion',
                    'stock', 'estado', 'coleccion', 'creada_por')
    list_filter = ('estado', 'tipo_producto', 'coleccion__carpeta', 'fecha_creacion')
    search_fields = ('codigo_producto', 'nombre', 'descripcion', 'creada_por__username')
    readonly_fields = ('codigo_producto', 'costo_produccion', 'fecha_creacion', 'fecha_modificacion')
    filter_horizontal = ('materiales',)
    ordering = ('-fecha_creacion',)

    fieldsets = (
        ('Información Básica', {
            'fields': ('codigo_producto', 'nombre', 'descripcion', 'tipo_producto')
        }),
        ('Organización', {
            'fields': ('coleccion', 'estado')
        }),
        ('Producción', {
            'fields': ('materiales', 'costo_produccion', 'stock')
        }),
        ('Metadatos', {
            'fields': ('creada_por', 'fecha_creacion', 'fecha_modificacion')
        }),
    )
