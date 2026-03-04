#!/bin/bash
set -e

echo "Waiting for PostgreSQL..."

# Esperar a que PostgreSQL esté disponible usando Python
python << END
import sys
import time
import psycopg2

max_retries = 30
retry = 0

while retry < max_retries:
    try:
        conn = psycopg2.connect(
            dbname="maaji",
            user="postgres",
            password="postgres",
            host="db",
            port="5432"
        )
        conn.close()
        print("PostgreSQL is ready!")
        sys.exit(0)
    except psycopg2.OperationalError:
        retry += 1
        print(f"PostgreSQL not ready yet... ({retry}/{max_retries})")
        time.sleep(2)

print("Could not connect to PostgreSQL")
sys.exit(1)
END

echo "Running migrations..."
python manage.py migrate

echo "Starting Django server..."
exec python manage.py runserver 0.0.0.0:8000