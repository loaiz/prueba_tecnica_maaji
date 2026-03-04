# Sistema de Gestión de Materiales y Productos - Maaji

Sistema web para gestionar productos y materiales con procesamiento asíncrono de tareas y actualización de costos en tiempo real.

## Descripción

Aplicación desarrollada con Django y Django REST Framework para gestionar la jerarquía:
**Carpetas** → **Colecciones** → **Productos** → **Materiales**

Características:

- Generación automática de códigos únicos (PT para productos, MT para materiales)
- Cálculo automático del costo de producción
- Procesamiento asíncrono con Celery
- API RESTful con autenticación JWT
- Actualización automática de disponibilidad de materiales

## Tecnologías

- Python 3.11
- Django
- Django REST Framework
- PostgreSQL 15
- Redis 7
- Celery
- Docker & Docker Compose

## Modelos

- Carpeta
- Colección
- Material
- Producto

## Cómo Ejecutar

1. Clonar repositorio

```bash
git clone <repository-url>
cd pruebamaaji
```

2. Configurar variables de entorno

```bash
cp .env.example .env
# Editar .env con las credenciales necesarias
```

3. Levantar servicios

```bash
docker-compose up --build
```

4. Ejecutar migraciones (en otra terminal)

```bash
docker-compose exec app python manage.py migrate
```

5. Crear superusuario

```bash
docker-compose exec app python manage.py createsuperuser
```

6. Acceder a la aplicación

- API: http://localhost:8000/api/
- Admin: http://localhost:8000/admin/
- Monitor de Tareas: http://localhost:8000/monitor/
