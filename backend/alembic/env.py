from logging.config import fileConfig

from sqlalchemy import create_engine, pool

from alembic import context
from app.core.config import settings
from app.db.session import Base
from app.models import request  # noqa: F401


config = context.config

# Загружаем конфигурацию из файла (если есть)
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# ВСЕГДА переопределяем URL из переменных окружения (после загрузки файла)
# Это гарантирует, что используется DATABASE_URL, а не значение из alembic.ini
config.set_main_option("sqlalchemy.url", settings.database_url)

# Отладочный вывод (скрываем пароль)
db_url_display = settings.database_url
if '@' in db_url_display:
    parts = db_url_display.split('@')
    if len(parts) == 2:
        user_pass = parts[0].split('://')[-1]
        if ':' in user_pass:
            user = user_pass.split(':')[0]
            db_url_display = db_url_display.replace(user_pass, f"{user}:***")
print(f"[Alembic] Using database URL: {db_url_display}")

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    # Используем URL из settings напрямую, игнорируя config
    url = settings.database_url
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    # Используем URL из settings вместо alembic.ini для поддержки переменных окружения
    connectable = create_engine(
        settings.database_url,
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()

