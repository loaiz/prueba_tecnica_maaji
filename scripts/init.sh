#!/bin/bash
# Script de inicialización para el proyecto Maaji

set -e

echo "🚀 Iniciando configuración..."

# Esperar PostgreSQL
echo "⏳ Esperando PostgreSQL..."
while ! pg_isready -h postgres_db -U postgres > /dev/null 2>&1; do
  sleep 1
done
echo "✅ PostgreSQL listo"

# Ejecutar migraciones
echo "📦 Ejecutando migraciones..."
python manage.py makemigrations
python manage.py migrate
echo "✅ Migraciones completadas"

# Crear superusuario
echo "👤 Creando superusuario..."
python manage.py shell << EOF
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@maaji.com', 'admin123')
    print('✅ Superusuario: admin / admin123')
else:
    print('ℹ️  Superusuario ya existe')
EOF

echo "✅ Configuración completada"
echo "🌐 Admin: http://localhost:8000/admin/"
echo "🌐 API: http://localhost:8000/api/"

# Iniciar servidor
exec python manage.py runserver 0.0.0.0:8000
