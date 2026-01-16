"""
Pytest configuration and shared fixtures for test suite
"""
import os
from dotenv import load_dotenv
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from database import Base, get_db
from main import app

# Load environment variables from .env file
load_dotenv()

# Use DATABASE_URL from environment variables
SQLALCHEMY_TEST_DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(SQLALCHEMY_TEST_DATABASE_URL)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create test database tables once at startup
Base.metadata.create_all(bind=engine)

def override_get_db():
    """Override the database dependency for testing"""
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="function")
def reset_db():
    """Clear database before and after each test"""
    for table in reversed(Base.metadata.sorted_tables):
        with engine.begin() as conn:
            conn.execute(table.delete())
    
    yield
    
    for table in reversed(Base.metadata.sorted_tables):
        with engine.begin() as conn:
            conn.execute(table.delete())

@pytest.fixture
def client():
    """Provide a test client for making requests"""
    return TestClient(app)


@pytest.fixture
def test_user_credentials():
    """Provide test user credentials"""
    return {
        "name": "Super User",
        "email": "superuser@example.com",
        "password": "SuperUser123!",
    }


@pytest.fixture
def test_user_token(client, reset_db, test_user_credentials):
    """Create a test user and return access token"""
    # Reset_db runs FIRST, clearing database
    # Then we create user
    
    # Register user
    signup_resp = client.post(
        "/user/signup",
        json=test_user_credentials
    )
    
    if signup_resp.status_code != 200:
        raise Exception(f"Signup failed during fixture: {signup_resp.json()}")
    
    # Login to get token
    response = client.post(
        "/user/login",
        json=test_user_credentials
    )
    
    if response.status_code != 200:
        raise Exception(f"Login failed during fixture: {response.json()}")
    
    data = response.json()
    if "access_token" not in data:
        raise Exception(f"No access_token in response: {data}")
    
    return data["access_token"]


@pytest.fixture
def auth_headers(test_user_token):
    """Provide authorization headers with valid token"""
    return {"Authorization": f"Bearer {test_user_token}"}


@pytest.fixture
def test_employee_data():
    """Provide sample employee data"""
    return {
        "name": "John Doe",
        "email": "john.doe@example.com",
        "department": "Engineering",
        "role": "Senior Software Engineer"
    }
