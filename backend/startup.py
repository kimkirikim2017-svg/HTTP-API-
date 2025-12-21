#!/usr/bin/env python3
"""Скрипт запуска приложения с ожиданием готовности БД."""
import os
import sys
import time
import subprocess
from sqlalchemy import create_engine, text
from app.core.config import settings

def wait_for_database(max_attempts=30, delay=2):
    """Ждет готовности базы данных."""
    print("Waiting for database to be ready...", flush=True)
    db_url_display = settings.database_url
    if '@' in db_url_display:
        parts = db_url_display.split('@')
        if len(parts) == 2:
            user_pass = parts[0].split('://')[-1]
            if ':' in user_pass:
                user = user_pass.split(':')[0]
                db_url_display = db_url_display.replace(user_pass, f"{user}:***")
    print(f"Database URL: {db_url_display}", flush=True)
    
    for attempt in range(1, max_attempts + 1):
        try:
            engine = create_engine(
                settings.database_url,
                connect_args={'connect_timeout': 5}
            )
            with engine.connect() as conn:
                conn.execute(text('SELECT 1'))
            print("✓ Database is ready!", flush=True)
            return True
        except Exception as e:
            if attempt == max_attempts:
                print(f"✗ Failed to connect to database after {max_attempts} attempts: {e}", flush=True)
                return False
            print(f"Attempt {attempt}/{max_attempts}: Database not ready yet, retrying in {delay}s...", flush=True)
            time.sleep(delay)
    
    return False

def run_migrations():
    """Запускает миграции Alembic."""
    print("Running database migrations...", flush=True)
    result = subprocess.run(['alembic', 'upgrade', 'head'], check=False)
    if result.returncode != 0:
        print("✗ Failed to run migrations", flush=True)
        sys.exit(1)
    print("✓ Migrations completed", flush=True)

def start_server():
    """Запускает uvicorn сервер."""
    port = os.environ.get('PORT', '8000')
    print(f"Starting uvicorn server on port {port}...", flush=True)
    print(f"Application will be available at: http://0.0.0.0:{port}", flush=True)
    print(f"API endpoint: http://0.0.0.0:{port}/api/v1/requests", flush=True)
    print(f"Docs: http://0.0.0.0:{port}/docs", flush=True)
    print(f"OpenAPI: http://0.0.0.0:{port}/openapi.json", flush=True)
    os.execvp('uvicorn', [
        'uvicorn',
        'app.main:app',
        '--host', '0.0.0.0',
        '--port', port,
        '--log-level', 'info'
    ])

if __name__ == '__main__':
    # Проверяем, что DATABASE_URL установлена
    db_url_env = os.environ.get('DATABASE_URL')
    if not db_url_env:
        print("❌ ERROR: DATABASE_URL environment variable is not set!")
        print("")
        print("Please set DATABASE_URL in your hosting platform:")
        print("1. Open your PostgreSQL database service")
        print("2. Go to Variables/Connections tab")
        print("3. Copy DATABASE_URL or Internal Database URL value")
        print("4. Open your backend service")
        print("5. Go to Environment Variables tab")
        print("6. Add new variable: DATABASE_URL = <copied value>")
        print("   (Make sure to use postgresql+psycopg2:// format if needed)")
        print("")
        print("Current database URL from config:", settings.database_url)
        sys.exit(1)
    
    # Проверяем, что URL не содержит локальный хост "db"
    if '@db:' in db_url_env or '@db/' in db_url_env or '://' not in db_url_env:
        print("❌ ERROR: DATABASE_URL appears to be using localhost 'db' host!")
        print("")
        print("This usually means DATABASE_URL is not properly set in your hosting platform.")
        print("Please check that DATABASE_URL points to your PostgreSQL database host.")
        print("")
        print("Current DATABASE_URL:", db_url_env[:50] + "..." if len(db_url_env) > 50 else db_url_env)
        sys.exit(1)
    
    print(f"✓ DATABASE_URL is set (length: {len(db_url_env)} chars)", flush=True)
    
    if not wait_for_database():
        print("\n❌ Failed to connect to database. Please check:")
        print("1. PostgreSQL database is created and running")
        print("2. DATABASE_URL variable is correctly set in your service environment variables")
        print("3. DATABASE_URL format is correct (postgresql://... or postgresql+psycopg2://...)")
        print("4. Database host is accessible from your service")
        print("5. You're using Internal Database URL (not External) if on Render")
        sys.exit(1)
    
    run_migrations()
    start_server()

