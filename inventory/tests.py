from django.test import TestCase
from django.contrib.auth.models import User
from .models import Carpeta, Coleccion, Material, Producto


class CarpetaModelTest(TestCase):
    """Tests para el modelo Carpeta."""

    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='12345')

    def test_crear_carpeta(self):
        """Test de creación de carpeta."""
        carpeta = Carpeta.objects.create(
            nombre='NIÑOS',
            estado=True,
            creada_por=self.user
        )
        self.assertEqual(carpeta.nombre, 'NIÑOS')
        self.assertTrue(carpeta.estado)
        self.assertIsNotNone(carpeta.fecha_creacion)

    def test_carpeta_str(self):
        """Test del método __str__ de Carpeta."""
        carpeta = Carpeta.objects.create(nombre='MUJERES', creada_por=self.user)
        self.assertEqual(str(carpeta), 'MUJERES')


class MaterialModelTest(TestCase):
    """Tests para el modelo Material."""

    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='12345')

    def test_generar_codigo_material(self):
        """Test de generación automática de código MT."""
        material = Material.objects.create(
            nombre='Tela Azul',
            descripcion='Tela de algodón',
            tipo_material='Telas',
            unidad_medida='m',
            creada_por=self.user
        )
        self.assertTrue(material.codigo_material.startswith('MT'))
        self.assertEqual(len(material.codigo_material), 20)

    def test_valores_aleatorios_iniciales(self):
        """Test de valores aleatorios al crear material."""
        material = Material.objects.create(
            nombre='Hilo Rojo',
            descripcion='Hilo de coser',
            tipo_material='Hilos',
            unidad_medida='m',
            creada_por=self.user
        )
        self.assertGreaterEqual(material.valor_material, 500)
        self.assertLessEqual(material.valor_material, 5000)
        self.assertGreaterEqual(material.cantidad, 0)
        self.assertLessEqual(material.cantidad, 100)

    def test_disponibilidad_automatica(self):
        """Test de actualización automática de disponibilidad."""
        material = Material.objects.create(
            nombre='Marquilla',
            descripcion='Etiqueta',
            tipo_material='Marquillas',
            unidad_medida='UND',
            creada_por=self.user
        )
        # Si cantidad > 0, debe estar disponible
        if material.cantidad > 0:
            self.assertTrue(material.disponible)
        else:
            self.assertFalse(material.disponible)


class ProductoModelTest(TestCase):
    """Tests para el modelo Producto."""

    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.carpeta = Carpeta.objects.create(nombre='NIÑOS', creada_por=self.user)
        self.coleccion = Coleccion.objects.create(
            nombre='NIÑOS 2025',
            carpeta=self.carpeta,
            creada_por=self.user
        )

    def test_generar_codigo_producto(self):
        """Test de generación automática de código PT."""
        producto = Producto.objects.create(
            nombre='Camisa Azul',
            descripcion='Camisa de niño',
            tipo_producto='Camisas',
            coleccion=self.coleccion,
            creada_por=self.user
        )
        self.assertTrue(producto.codigo_producto.startswith('PT'))
        self.assertEqual(len(producto.codigo_producto), 20)

    def test_stock_aleatorio_inicial(self):
        """Test de stock aleatorio al crear producto."""
        producto = Producto.objects.create(
            nombre='Pantaloneta',
            descripcion='Pantaloneta deportiva',
            tipo_producto='Pantalonetas',
            coleccion=self.coleccion,
            creada_por=self.user
        )
        self.assertGreaterEqual(producto.stock, 1)
        self.assertLessEqual(producto.stock, 100)

    def test_calcular_costo_producto(self):
        """Test de cálculo de costo de producción."""
        producto = Producto.objects.create(
            nombre='Sombrero',
            descripcion='Sombrero de playa',
            tipo_producto='Sombreros',
            coleccion=self.coleccion,
            creada_por=self.user
        )

        material1 = Material.objects.create(
            nombre='Tela',
            descripcion='Tela principal',
            tipo_material='Telas',
            unidad_medida='m',
            creada_por=self.user
        )
        material1.valor_material = 1000
        material1.save()

        material2 = Material.objects.create(
            nombre='Hilo',
            descripcion='Hilo de coser',
            tipo_material='Hilos',
            unidad_medida='m',
            creada_por=self.user
        )
        material2.valor_material = 500
        material2.save()

        producto.materiales.add(material1, material2)
        costo = producto.calcular_costo()

        self.assertEqual(costo, 1500)
        self.assertEqual(producto.costo_produccion, 1500)


class ColeccionModelTest(TestCase):
    """Tests para el modelo Colección."""

    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.carpeta = Carpeta.objects.create(nombre='HOMBRES', creada_por=self.user)

    def test_crear_coleccion(self):
        """Test de creación de colección."""
        coleccion = Coleccion.objects.create(
            nombre='HOMBRES 2025',
            carpeta=self.carpeta,
            estado='ACTIVA',
            creada_por=self.user
        )
        self.assertEqual(coleccion.nombre, 'HOMBRES 2025')
        self.assertEqual(coleccion.estado, 'ACTIVA')
        self.assertEqual(coleccion.carpeta, self.carpeta)
