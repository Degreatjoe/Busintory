from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context
import sys
import os
import importlib
# -----------------------------
# SETUP PATHS AND IMPORTS
# -----------------------------
# Ensure the project root is in sys.path for model imports
# project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..

# sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


# Add project root to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

# Import your Base
from mvp.models.basemodel import Base
# Automatically import all model files in mvp/models
models_path = os.path.join(os.path.dirname(__file__), "..", "models")
for filename in os.listdir(models_path):
    if filename.endswith(".py") and filename != "basemodel.py" and filename != "__init__.py":
        module_name = f"mvp.models.{filename[:-3]}"
        importlib.import_module(module_name)
# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
fileConfig(config.config_file_name)

# target_metadata for 'autogenerate'
target_metadata = Base.metadata

# -----------------------------
# DATABASE CONNECTION
# -----------------------------
from sqlalchemy import create_engine
import os
import dotenv
dotenv.load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME")

DATABASE_URL = (
    f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)
config.set_main_option("sqlalchemy.url", DATABASE_URL)


def run_migrations_offline():
    """
    Run migrations in 'offline' mode (generates SQL script only).
    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """
    Run migrations in 'online' mode (executes directly on the database).
    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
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
