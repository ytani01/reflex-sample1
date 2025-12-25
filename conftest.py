import pytest
from app2.app2.app2 import State

@pytest.fixture(scope="session")
def app_state_instance():
    return State()
