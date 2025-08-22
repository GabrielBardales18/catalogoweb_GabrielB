from logging.config import fileConfig
from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context
import os
import sys

# Agregar path para importar app e infrastructure
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from app.config import Config
from infrastructure.db.base import Base  # Base declarativa de tus modelos

# Configurar logging
fileConfig(context.config.config_file_name)

# Metadata para autogenerar migraciones
target_metadata = Base.metadata

# Conexión a DB
def run_migrations_offline():
    url = Config.SQLALCHEMY_DATABASE_URI
    context.configure(url=url, target_metadata=target_metadata, literal_binds=True)

    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    connectable = engine_from_config(
        config = {
            "sqlalchemy.url": Config.SQLALCHEMY_DATABASE_URI
        },
        prefix='sqlalchemy.',
        poolclass=pool.NullPool
    )

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)

        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
