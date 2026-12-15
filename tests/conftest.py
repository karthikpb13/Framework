
import pytest

from utils.db_connection import (
    get_source_engine,
    get_target_engine
)


# Source Database Setup and Teardown

@pytest.fixture(scope="session")
def source_engine():

    engine = get_source_engine()

    yield engine

    engine.dispose()


# Target Database Setup and Teardown

@pytest.fixture(scope="session")
def target_engine():

    engine = get_target_engine()

    yield engine

    engine.dispose()
