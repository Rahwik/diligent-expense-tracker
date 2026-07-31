import pytest
from fastapi.testclient import TestClient
from src.main import app
from src.database import db

@pytest.fixture(autouse=True)
def reset_db():
    """
    Reset the database before each test to ensure a clean state.
    """
    # Use a test data file for tests instead of the main one
    db.file_path = "test_data.json"
    db.clear_all()
    yield
    db.clear_all() # Clean up after as well

@pytest.fixture
def client():
    return TestClient(app)
