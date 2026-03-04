from celery import shared_task
from .models import Material, Producto
import logging
import time

logger = logging.getLogger(__name__)

@shared_task(bind=True)
def recalcular_costos_productos(self, material_id):
    """
    Recalcula el costo de todos los productos que usan un material específico.

    Esta tarea se ejecuta de forma asíncrona con Celery cuando el precio de un
    material cambia. Actualiza el costo de producción de todos los productos
    asociados y reporta el progreso cada 100 productos procesados.

    Argumentos:
        self: Instancia de la tarea Celery (bind=True)
        material_id (int): ID del material cuyo precio cambió

    Returns:
        dict: Diccionario con total_productos procesados, tiempo_segundos empleado
              y codigo del material. En caso de error, retorna dict con clave 'error'
    """
    start_time = time.time()

    logger.info(f"Iniciando recálculo de costos para material ID: {material_id}")

    try:
        material = Material.objects.get(id=material_id)
        productos = Producto.objects.prefetch_related('materiales').filter(materiales=material)
        total = productos.count()

        logger.info(f"Material {material.codigo_material} encontrado. Total de productos a actualizar: {total}")

        for i, producto in enumerate(productos, 1):
            try:
                producto.calcular_costo()
                # Actualizar progreso cada 100 productos
                if i % 100 == 0:
                    self.update_state(
                        state='PROGRESS',
                        meta={'current': i, 'total': total}
                    )
                    logger.info(f"Progreso: {i}/{total} productos procesados")
            except Exception as e:
                logger.error(f"Error al calcular costo del producto {producto.codigo_producto}: {str(e)}")
                continue

        elapsed = time.time() - start_time
        resultado = {
            'total_productos': total,
            'tiempo_segundos': round(elapsed, 2),
            'material': material.codigo_material
        }

        logger.info(f"Recálculo completado: {resultado}")
        return resultado

    except Material.DoesNotExist:
        error_msg = f'Material con ID {material_id} no existe'
        logger.error(error_msg)
        return {'error': error_msg}
    except Exception as e:
        error_msg = f'Error inesperado al recalcular costos: {str(e)}'
        logger.error(error_msg, exc_info=True)
        return {'error': error_msg}