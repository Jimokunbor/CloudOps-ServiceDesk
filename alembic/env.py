from logging.config import fileConfig

from sqlalchemy import create_engine
from sqlalchemy import pool

from alembic import context

import os
import sys

sys.path.append(os.getcwd())

from app.db.base import Base
from app.db.database import engine

from app.models.user import User
from app.models.ticket import Ticket


# Retrieve the Alembic configuration object.
config = context.config


# Configure Alembic logging.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)


# Register application database model metadata.
target_metadata = Base.metadata


# Retrieve the database URL from the existing
# application database configuration.
database_url = engine.url


def run_migrations_offline() -> None:
    """Execute migrations in offline mode."""

    context.configure(
        url=database_url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def execute_migrations(connection) -> None:
    '''Execute migrations through the supplied database connection.'''

    context.configure(
        connection=connection,
        target_metadata=target_metadata,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    '''Execute migrations using an explicit or configured connection.'''

    supplied_connection = config.attributes.get("connection")

    if supplied_connection is not None:
        execute_migrations(supplied_connection)
        return

    connectable = create_engine(
        database_url,
        poolclass=pool.NullPool,
    )

    try:
        with connectable.connect() as connection:
            execute_migrations(connection)

    finally:
        connectable.dispose()


# Select the appropriate migration execution mode.
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()