# backend/tests/test_api.py
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool          # ← КЛЮЧЕВОЙ ИМПОРТ
from app.main import app
from app.database import Base, get_db
from app.models import Vehicle, Client, Sale    # ← ИМПОРТ МОДЕЛЕЙ ОБЯЗАТЕЛЕН

# In-memory база с StaticPool — все соединения видят ОДНУ и ту же базу
test_engine = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


def override_get_db():
    db = TestSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def setup_test_db():
    Base.metadata.create_all(bind=test_engine)
    yield
    Base.metadata.drop_all(bind=test_engine)


client = TestClient(app)


class TestVehiclesAPI:
    """Тесты API эндпоинтов для автомобилей"""

    def test_create_vehicle(self):
        """Создание нового автомобиля"""
        vehicle_data = {
            "vin": "WBA3A5C55CF256001",
            "brand": "BMW",
            "model": "3 Series",
            "year": 2022,
            "price": 45000.0,
            "color": "White",
            "type": "sedan"
        }
        response = client.post("/api/vehicles/", json=vehicle_data)
        assert response.status_code == 201
        data = response.json()
        assert data["vin"] == "WBA3A5C55CF256001"
        assert data["brand"] == "BMW"

    def test_create_vehicle_invalid_vin(self):
        """Попытка создать авто с невалидным VIN"""
        vehicle_data = {
            "vin": "INVALID",
            "brand": "BMW",
            "model": "3 Series",
            "year": 2022,
            "price": 45000.0,
            "color": "White",
            "type": "sedan"
        }
        response = client.post("/api/vehicles/", json=vehicle_data)
        # Pydantic v2 возвращает 422 при валидации полей
        assert response.status_code in (400, 422)

    def test_create_duplicate_vin(self):
        """Попытка создать авто с существующим VIN"""
        vehicle_data = {
            "vin": "WBA3A5C55CF256002",
            "brand": "BMW",
            "model": "3 Series",
            "year": 2022,
            "price": 45000.0,
            "color": "White",
            "type": "sedan"
        }
        client.post("/api/vehicles/", json=vehicle_data)
        response = client.post("/api/vehicles/", json=vehicle_data)
        assert response.status_code == 400

    def test_get_vehicles(self):
        """Получение списка автомобилей"""
        vehicle_data = {
            "vin": "WBA3A5C55CF256003",
            "brand": "BMW",
            "model": "3 Series",
            "year": 2022,
            "price": 45000.0,
            "color": "White",
            "type": "sedan"
        }
        client.post("/api/vehicles/", json=vehicle_data)

        response = client.get("/api/vehicles/")
        assert response.status_code == 200
        data = response.json()
        assert len(data) >= 1

    def test_get_vehicle_by_id(self):
        """Получение автомобиля по ID"""
        vehicle_data = {
            "vin": "WBA3A5C55CF256004",
            "brand": "BMW",
            "model": "3 Series",
            "year": 2022,
            "price": 45000.0,
            "color": "White",
            "type": "sedan"
        }
        create_response = client.post("/api/vehicles/", json=vehicle_data)
        vehicle_id = create_response.json()["id"]

        response = client.get(f"/api/vehicles/{vehicle_id}")
        assert response.status_code == 200
        assert response.json()["vin"] == "WBA3A5C55CF256004"

    def test_delete_vehicle(self):
        """Удаление автомобиля"""
        vehicle_data = {
            "vin": "WBA3A5C55CF256005",
            "brand": "BMW",
            "model": "3 Series",
            "year": 2022,
            "price": 45000.0,
            "color": "White",
            "type": "sedan"
        }
        create_response = client.post("/api/vehicles/", json=vehicle_data)
        vehicle_id = create_response.json()["id"]

        response = client.delete(f"/api/vehicles/{vehicle_id}")
        assert response.status_code == 204


class TestHealthCheck:
    """Тесты health check эндпоинтов"""

    def test_root_endpoint(self):
        """Корневой эндпоинт"""
        response = client.get("/")
        assert response.status_code == 200
        assert response.json() == {"message": "Car Catalog API is running"}

    def test_health_endpoint(self):
        """Эндпоинт проверки здоровья"""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy"}