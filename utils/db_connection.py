
from sqlalchemy import create_engine

from config.db_config import (
    get_source_config,
    get_target_config
)


# Databricks Source Connection
def get_source_engine():

    connection_url = get_source_config()

    return create_engine(connection_url)


# Databricks Target Connection
def get_target_engine():

    connection_url = get_target_config()

    return create_engine(connection_url)
