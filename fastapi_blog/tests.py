import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db

# Test database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to FastAPI Blog"}

def test_home_page():
    response = client.get("/blog/home")
    assert response.status_code == 200
    assert "Blog Post 1" in response.text

def test_about_page():
    response = client.get("/blog/about")
    assert response.status_code == 200
    assert "About" in response.text

def test_register_page():
    response = client.get("/auth/register")
    assert response.status_code == 200
    assert "Sign Up" in response.text

def test_login_page():
    response = client.get("/auth/login")
    assert response.status_code == 200
    assert "Log In" in response.text

def test_registration():
    response = client.post("/auth/register", data={
        "username": "fastapi_user",
        "email": "fastapi@test.com",
        "password": "password123"
    }, follow_redirects=True)
    assert response.status_code == 200
    assert "Log In" in response.text  # Check we're on login page

def test_login_success():
    # Register first
    client.post("/auth/register", data={
        "username": "testuser",
        "email": "test@test.com",
        "password": "password123"
    })
    
    response = client.post("/auth/login", data={
        "email": "test@test.com",
        "password": "password123"
    }, follow_redirects=True)
    assert response.status_code == 200
    assert "Login successful!" in response.text

def test_login_failure():
    response = client.post("/auth/login", data={
        "email": "wrong@test.com",
        "password": "wrong"
    }, follow_redirects=True)
    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid email or password"
