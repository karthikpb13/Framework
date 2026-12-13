import os
import pytest

from dotenv import load_dotenv
from sqlalchemy.engine import URL

load_dotenv()


# Databricks Source Configuration
def get_source_config():

    required_variables = [
        "SOURCE_ACCESS_TOKEN",
        "SOURCE_SERVER_HOSTNAME",
        "SOURCE_HTTP_PATH"
    ]

    missing_variables = [
        variable for variable in required_variables
        if not os.getenv(variable)
    ]

    if missing_variables:
        pytest.fail(
            f"Missing Source environment variables: {missing_variables}"
        )

    connection_url = URL.create(
        "databricks",
        username="token",
        password=os.getenv("SOURCE_ACCESS_TOKEN"),
        host=os.getenv("SOURCE_SERVER_HOSTNAME"),
        query={
            "http_path": os.getenv("SOURCE_HTTP_PATH")
        }
    )

    return connection_url


# Databricks Target Configuration
def get_target_config():

    required_variables = [
        "TARGET_ACCESS_TOKEN",
        "TARGET_SERVER_HOSTNAME",
        "TARGET_HTTP_PATH"
    ]

    missing_variables = [
        variable for variable in required_variables
        if not os.getenv(variable)
    ]

    if missing_variables:
        pytest.fail(
            f"Missing Target environment variables: {missing_variables}"
        )

    connection_url = URL.create(
        "databricks",
        username="token",
        password=os.getenv("TARGET_ACCESS_TOKEN"),
        host=os.getenv("TARGET_SERVER_HOSTNAME"),
        query={
            "http_path": os.getenv("TARGET_HTTP_PATH")
        }
    )

    return connection_url