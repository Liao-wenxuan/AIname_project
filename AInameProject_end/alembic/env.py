from logging.config import fileConfig

from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import AsyncEngine
from alembic import context

import settings
from core import Base
from models import Book, User

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

database_url = settings.DB_URI
if database_url is None:
    raise ValueError("DB_URI没有设置！")
config.set_main_option("sqlalchemy.url", database_url)

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection):
    context.configure(
        connection=connection,
        target_metadata=target_metadata
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_migrations_online_async():
    connectable = AsyncEngine(create_engine(database_url, future=True))

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()


def run_migrations_online() -> None:
    if database_url.startswith("mysql+aiomysql"):
        import asyncio
        asyncio.run(run_migrations_online_async())
    else:
        connectable = create_engine(database_url)

        with connectable.connect() as connection:
            context.configure(
                connection=connection, target_metadata=target_metadata
            )

            with context.begin_transaction():
                context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
